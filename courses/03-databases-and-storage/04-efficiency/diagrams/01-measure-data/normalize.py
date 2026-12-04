"""§2: how pg_stat_statements groups ("normalizes") statements, and where the grouping surprises you.

Each case resets the view, runs a few statements, and prints the entries that appeared.
    literals        the same query with different constants, sent as plain SQL text
    whitespace      the same query with different spacing, case and a comment
    in-lists        IN lists of 2, 3 and 10 constants (PostgreSQL 18 squashes constant lists into one entry)
    any-array       = ANY(%s) with arrays of 2 and 10 elements
    psycopg ints    the same parameterized query with Python ints 7, 40,000 and 3,000,000,000: psycopg 3 sends them
                    as int2, int4 and int8, and the parameter type is part of the query identity
    ::bigint        the same, with an explicit cast in the SQL (does not help)
    Int8            the same, with each value wrapped in psycopg's Int8 (helps)
    columns         two different column lists (two queries, correctly)
Output: normalize-out.txt.  Run: python normalize.py
"""
import os

import common
from psycopg.types.numeric import Int8

HERE = os.path.dirname(os.path.abspath(__file__))


def show(c, title, f):
    rows = c.execute("""SELECT calls, left(regexp_replace(query, '\\s+', ' ', 'g'), 110) FROM pg_stat_statements
                        WHERE query ~* 'from users|from orders' AND query !~* 'pg_stat_statements'
                        ORDER BY query""").fetchall()
    f.write(f"== {title}: {len(rows)} entr{'y' if len(rows) == 1 else 'ies'}\n")
    for calls, q in rows:
        f.write(f"   calls={calls:<3} {q}\n")
    f.write("\n")


def main():
    common.start()
    with common.connect() as c, open(os.path.join(HERE, "normalize-out.txt"), "w") as f:
        def case(title, stmts):
            c.execute("SELECT pg_stat_statements_reset()")
            for s, p in stmts:
                c.execute(s, p).fetchall()
            show(c, title, f)

        case("literals", [(f"SELECT name FROM users WHERE user_id = {i}", None) for i in (5, 6, 70000)])
        case("whitespace, case, comments", [
            ("SELECT name FROM users WHERE user_id = 5", None),
            ("select  name\n  from USERS where user_id=6", None),
            ("/* request 42 */ SELECT name FROM users WHERE user_id = 7", None)])
        case("in-lists", [(f"SELECT name FROM users WHERE user_id IN ({', '.join(str(i) for i in range(1, n + 1))})",
                           None) for n in (2, 3, 10)])
        case("any-array", [("SELECT name FROM users WHERE user_id = ANY(%s)", (list(range(1, n + 1)),))
                           for n in (2, 10)])
        case("psycopg ints (int2, int4, int8)", [("SELECT count(*) FROM orders WHERE user_id = %s", (v,))
                                                 for v in (7, 40_000, 3_000_000_000)])
        case("psycopg ints, all sent as bigint with ::bigint in the SQL",
             [("SELECT count(*) FROM orders WHERE user_id = %s::bigint", (v,)) for v in (7, 40_000, 3_000_000_000)])
        case("psycopg ints wrapped in Int8, so every one is sent as int8",
             [("SELECT count(*) FROM orders WHERE user_id = %s", (Int8(v),)) for v in (7, 40_000, 3_000_000_000)])
        case("different column list (a different query, correctly)", [
            ("SELECT name FROM users WHERE user_id = %s", (5,)),
            ("SELECT name, email FROM users WHERE user_id = %s", (5,))])
    print(open(os.path.join(HERE, "normalize-out.txt")).read())


if __name__ == "__main__":
    main()
