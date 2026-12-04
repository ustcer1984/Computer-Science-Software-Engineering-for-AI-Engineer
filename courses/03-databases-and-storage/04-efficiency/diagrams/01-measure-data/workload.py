"""§1, §2, §5, §7: a simulated web application against the shop schema, measured from both sides.

Eight client processes each send 12,500 "requests" (100,000 in all) as fast as they can, on localhost. A request is one
of five endpoints, chosen at random with fixed weights and a fixed seed, so every run sends the same requests:

    profile        50 %      SELECT one user by primary key                                       1 statement
    history        30 %      the user's 10 latest orders, then their items                        1 + 10 statements (N+1)
    summary        19.5 %    count and sum of ALL the user's orders                               1 statement
    product_sales   0.5 %    how many of one product were sold (order_items has no index on product_id)
    report          0.006 %  revenue by category and month over every order (an admin report)     1 statement

For history and summary the user is one of the 20 power users with probability 2 %, otherwise an ordinary user.

The client records every request's wall-clock latency (requests.csv.gz). The server records what pg_stat_statements
saw (statements.csv). A sampler process polls pg_stat_activity every 10 ms and counts what the active sessions were
doing (waits.csv). The slow-query log (log_min_duration_statement = 100 ms) is counted from the container's log.

Every integer parameter is sent as Int8 (bigint). psycopg 3 otherwise sends a Python int as int2, int4 or int8
depending on its value, and pg_stat_statements then files one query under two or three entries (normalize.py).

Three runs, one change each:
    baseline        as described
    index           + CREATE INDEX ON order_items (product_id)
    index+batch     + history fetches the items of all 10 orders in one statement (order_id = ANY(...))

Run:  python workload.py         (about 5 minutes; needs the container from common.py)
"""
import csv
import gzip
import multiprocessing as mp
import os
import random
import re
import time
from collections import Counter

import common
from psycopg.types.numeric import Int8

HERE = os.path.dirname(os.path.abspath(__file__))
PROCS, PER_PROC = 8, 12_500
WEIGHTS = [("profile", 0.50), ("history", 0.30), ("summary", 0.195), ("product_sales", 0.005),
           ("report", 0.00006)]

Q_PROFILE = "SELECT user_id, email, name FROM users WHERE user_id = %s"
Q_ORDERS = ("SELECT order_id, status, total, created_at FROM orders WHERE user_id = %s "
            "ORDER BY created_at DESC LIMIT 10")
Q_ITEMS = "SELECT product_id, qty, price FROM order_items WHERE order_id = %s"
Q_ITEMS_ANY = "SELECT order_id, product_id, qty, price FROM order_items WHERE order_id = ANY(%s)"
Q_SUMMARY = "SELECT count(*), coalesce(sum(total), 0) FROM orders WHERE user_id = %s"
Q_SALES = "SELECT count(*), coalesce(sum(qty), 0) FROM order_items WHERE product_id = %s"
Q_REPORT = ("SELECT p.category, date_trunc('month', o.created_at) AS month, sum(oi.qty * oi.price) AS revenue "
            "FROM order_items oi JOIN orders o USING (order_id) JOIN products p USING (product_id) GROUP BY 1, 2")

PREWARM = ("SELECT pg_prewarm(c.oid::regclass) FROM pg_class c JOIN pg_namespace n ON n.oid = relnamespace "
           "WHERE nspname = 'public' AND relkind IN ('r', 'i')")

LABELS = [  # pg_stat_statements text -> short label
    ("FROM users WHERE user_id", "profile: user by id"),
    ("FROM orders WHERE user_id = $1 ORDER BY", "history: 10 latest orders"),
    ("FROM order_items WHERE order_id = ANY", "history: items, one batch"),
    ("FROM order_items WHERE order_id =", "history: items of one order (N+1)"),
    ("count(*), coalesce(sum(total)", "summary: all orders of a user"),
    ("FROM order_items WHERE product_id", "product sales by product_id"),
    ("GROUP BY 1, 2", "report: revenue by category and month"),
]


def label(q):
    for pat, lab in LABELS:
        if pat in q:
            return lab
    return None


def pick_user(rng):
    return rng.randint(1, 20) if rng.random() < 0.02 else rng.randint(21, 100_000)


def client(idx, batch_items, out):
    rng = random.Random(1000 + idx)
    names = [w[0] for w in WEIGHTS]
    cum, s = [], 0.0
    for _, w in WEIGHTS:
        s += w
        cum.append(s)
    rows = []
    with common.connect() as c:
        cur = c.cursor()
        for _ in range(PER_PROC):
            r = rng.random() * s
            ep = names[next(i for i, x in enumerate(cum) if r <= x)]
            uid = pick_user(rng)
            power = uid <= 20
            t0 = time.perf_counter_ns()
            n = 1
            if ep == "profile":
                cur.execute(Q_PROFILE, (Int8(uid),)).fetchall()
            elif ep == "history":
                orders = cur.execute(Q_ORDERS, (Int8(uid),)).fetchall()
                if batch_items:
                    if orders:
                        cur.execute(Q_ITEMS_ANY, ([Int8(o[0]) for o in orders],)).fetchall()
                        n += 1
                else:
                    for o in orders:
                        cur.execute(Q_ITEMS, (Int8(o[0]),)).fetchall()
                        n += 1
            elif ep == "summary":
                cur.execute(Q_SUMMARY, (Int8(uid),)).fetchall()
            elif ep == "product_sales":
                cur.execute(Q_SALES, (rng.randint(1, 10_000),)).fetchall()
            else:
                cur.execute(Q_REPORT).fetchall()
            dt = (time.perf_counter_ns() - t0) / 1e3
            rows.append((ep, round(dt, 1), n, int(power and ep in ("history", "summary"))))
    out.put(rows)


def sampler(stop, out):
    waits, per_query, samples = Counter(), Counter(), 0
    with common.connect() as c:
        while not stop.is_set():
            for wt, we, q in c.execute(
                    "SELECT wait_event_type, wait_event, query FROM pg_stat_activity "
                    "WHERE backend_type = 'client backend' AND state = 'active' AND pid <> pg_backend_pid()"):
                waits[f"{wt}:{we}" if wt else "CPU (no wait event)"] += 1
                per_query[label(q) or "other"] += 1
            samples += 1
            time.sleep(0.01)
    out.put((samples, waits, per_query))


def run(tag, batch_items):
    with common.connect() as c:
        c.execute("SELECT pg_stat_statements_reset()")
        c.execute("SELECT pg_stat_reset()")
    log_mark = common.sh(f"docker logs {common.NAME} 2>&1 | wc -l")
    q = mp.Queue()
    stop = mp.Event()
    sq = mp.Queue()
    sp = mp.Process(target=sampler, args=(stop, sq))
    sp.start()
    t0 = time.time()
    ps = [mp.Process(target=client, args=(i, batch_items, q)) for i in range(PROCS)]
    for p in ps:
        p.start()
    reqs = []
    for _ in ps:
        reqs += q.get()
    for p in ps:
        p.join()
    wall = time.time() - t0
    stop.set()
    samples, waits, per_query = sq.get()
    sp.join()
    print(f"[{tag}] {len(reqs)} requests in {wall:.1f} s, {samples} activity samples")

    with common.connect() as c:
        st = c.execute("""SELECT query, calls, total_exec_time, mean_exec_time, stddev_exec_time, min_exec_time,
                                 max_exec_time, rows, shared_blks_hit, shared_blks_read
                          FROM pg_stat_statements WHERE dbid = (SELECT oid FROM pg_database WHERE datname = 'shop')
                          ORDER BY total_exec_time DESC""").fetchall()
    # slow-query log lines written during this run
    log = common.sh(f"docker logs {common.NAME} 2>&1 | tail -n +{int(log_mark) + 1}")
    slow = Counter()
    for m in re.finditer(r"duration: [\d.]+ ms\s+(?:statement|execute [^:]*): (.*)", log):
        slow[label(m.group(1)) or "other"] += 1
    return wall, reqs, st, samples, waits, per_query, slow


def main():
    common.start()
    with common.connect() as c:
        c.execute("DROP INDEX IF EXISTS order_items_product_id")
        c.execute("CREATE EXTENSION IF NOT EXISTS pg_prewarm")
    req_rows, st_rows, wait_rows, slow_rows, summ = [], [], [], [], []
    for tag, batch, idx in [("baseline", False, False), ("index", False, True), ("index+batch", True, True)]:
        if idx:
            with common.connect() as c:
                c.execute("CREATE INDEX IF NOT EXISTS order_items_product_id ON order_items (product_id)")
                c.execute("ANALYZE order_items")
        with common.connect() as c:  # every run starts with all tables and indexes in shared buffers
            c.execute(PREWARM)
        wall, reqs, st, samples, waits, per_query, slow = run(tag, batch)
        req_rows += [(tag,) + r for r in reqs]
        db_total = sum(s[2] for s in st)
        for s in st:
            lab = label(s[0])
            if lab is None:
                continue
            st_rows.append((tag, lab, s[1], round(s[2], 1), round(s[3], 4), round(s[4], 4), round(s[5], 4),
                            round(s[6], 2), s[7], s[8], s[9], round(100 * s[2] / db_total, 1)))
        for k, v in waits.most_common():
            wait_rows.append((tag, "wait", k, v, samples))
        for k, v in per_query.most_common():
            wait_rows.append((tag, "query", k, v, samples))
        for k, v in slow.most_common():
            slow_rows.append((tag, k, v))
        summ.append((tag, round(wall, 1), len(reqs), round(db_total / 1000, 2)))
        print(f"  server execution time, all statements: {db_total / 1000:.1f} s")
        for r in st_rows:
            if r[0] == tag:
                print("  ", r[1:])
        print("  slow log:", dict(slow))
        print("  waits:", waits.most_common(6))

    def w(name, header, rows):
        opener = gzip.open if name.endswith(".gz") else open
        with opener(os.path.join(HERE, name), "wt", newline="") as f:
            cw = csv.writer(f)
            cw.writerow(header)
            cw.writerows(rows)

    w("requests.csv.gz", ["run", "endpoint", "latency_us", "statements", "power_user"], req_rows)
    w("statements.csv", ["run", "statement", "calls", "total_ms", "mean_ms", "stddev_ms", "min_ms", "max_ms", "rows",
                         "shared_blks_hit", "shared_blks_read", "share_of_total_pct"], st_rows)
    w("waits.csv", ["run", "kind", "key", "samples_seen", "sampler_ticks"], wait_rows)
    w("slowlog.csv", ["run", "statement", "lines_logged_over_100ms"], slow_rows)
    w("runs.csv", ["run", "wall_s", "requests", "server_exec_s"], summ)


if __name__ == "__main__":
    main()
