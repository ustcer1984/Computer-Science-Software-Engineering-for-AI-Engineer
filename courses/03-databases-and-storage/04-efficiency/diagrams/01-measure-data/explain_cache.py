"""§3: what EXPLAIN (ANALYZE, BUFFERS) shows in three cache states, and what EXPLAIN ANALYZE's own timing costs.

Part A, cache states. Two queries, each run 5 times in each of three states:
    warm        every page already in PostgreSQL's shared buffers
    os-warm     PostgreSQL restarted (shared buffers empty), the files still in the host's page cache
    cold        PostgreSQL restarted AND the host's page cache dropped, so pages come from the SSD
Queries:
    summary     the power-user summary: count and sum of user 3's 20,000 orders (bitmap heap scan, scattered pages)
    scan        SELECT sum(qty) FROM order_items (sequential scan of 321 MB), parallel query off
Recorded from the JSON plan: execution time, shared hit / read blocks, I/O read time (track_io_timing = on).

Part B, the observer effect. Three queries with parallel query off, each timed 7 times: plain (client-side wall time
minus the round trip), EXPLAIN (ANALYZE, TIMING OFF) and EXPLAIN ANALYZE (per-node timing on). Plus pg_test_timing.

Output: explain-cache.csv, observer.csv, explain-out.txt (sample plans, pg_test_timing).
Run:  python explain_cache.py   (about 4 minutes)
"""
import csv
import json
import os
import statistics
import time

import common

HERE = os.path.dirname(os.path.abspath(__file__))
QUERIES = {
    "summary": "SELECT count(*), coalesce(sum(total), 0) FROM orders WHERE user_id = 3",
    "scan": "SELECT sum(qty) FROM order_items",
}
OBS = {
    "scan 3M rows, sum": "SELECT sum(qty) FROM order_items",
    "hash join, 200k orders": ("SELECT count(*) FROM orders o JOIN order_items i ON i.order_id = o.order_id "
                                 "AND i.line_no = 1 WHERE o.order_id <= 200000"),
    "sort 1M rows": "SELECT count(*) FROM (SELECT * FROM orders ORDER BY total OFFSET 0) s",
}


def plan(c, sql):
    c.execute("SET max_parallel_workers_per_gather = 0")
    j = c.execute(f"EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON) {sql}").fetchone()[0][0]
    p = j["Plan"]
    return j["Execution Time"], p.get("Shared Hit Blocks", 0), p.get("Shared Read Blocks", 0), \
        p.get("Shared I/O Read Time", 0.0)


def text_plan(c, sql, opts="ANALYZE, BUFFERS"):
    c.execute("SET max_parallel_workers_per_gather = 0")
    return "\n".join(r[0] for r in c.execute(f"EXPLAIN ({opts}) {sql}"))


def main():
    common.start()
    out, log = [], []
    def prepare(state, sql):
        if state == "warm":
            with common.connect() as c:
                plan(c, sql)                              # make sure it is all in shared buffers
        else:
            common.restart()                              # empties shared buffers
            if state == "cold":
                common.drop_os_cache()                    # and the host's page cache

    for state in ["cold", "os-warm", "warm"]:
        for name, sql in QUERIES.items():
            for rep in range(5):
                prepare(state, sql)
                with common.connect() as c:
                    ms, hit, read, io = plan(c, sql)
                out.append((name, state, rep, round(ms, 2), hit, read, round(io, 2)))
                print(out[-1], flush=True)
            prepare(state, sql)                           # one more run, kept as a text plan for the section
            with common.connect() as c:
                log.append(f"--- {name}, {state} ---\n{text_plan(c, sql)}\n")

    obs = []
    with common.connect() as c:
        c.execute("SET max_parallel_workers_per_gather = 0")
        rt = []
        for _ in range(50):
            t0 = time.perf_counter()
            c.execute("SELECT 1").fetchall()
            rt.append((time.perf_counter() - t0) * 1e3)
        rt = statistics.median(rt)
        for name, sql in OBS.items():
            c.execute(sql).fetchall()
            for rep in range(7):
                t0 = time.perf_counter()
                c.execute(sql).fetchall()
                plain = (time.perf_counter() - t0) * 1e3 - rt
                off = c.execute(f"EXPLAIN (ANALYZE, TIMING OFF, FORMAT JSON) {sql}").fetchone()[0][0]["Execution Time"]
                on = c.execute(f"EXPLAIN (ANALYZE, FORMAT JSON) {sql}").fetchone()[0][0]["Execution Time"]
                obs.append((name, rep, round(plain, 2), round(off, 2), round(on, 2)))
                print(obs[-1], flush=True)
            log.append(f"--- observer effect: {name} ---\n" + text_plan(c, sql, "ANALYZE") + "\n")
    log.append("--- pg_test_timing (inside the container) ---\n" +
               common.sh(f"docker exec {common.NAME} /usr/lib/postgresql/18/bin/pg_test_timing -d 3"))

    with open(os.path.join(HERE, "explain-cache.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["query", "state", "rep", "execution_ms", "shared_hit_blocks", "shared_read_blocks",
                    "io_read_ms"])
        w.writerows(out)
    with open(os.path.join(HERE, "observer.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["query", "rep", "plain_ms", "analyze_timing_off_ms", "analyze_timing_on_ms"])
        w.writerows(obs)
    with open(os.path.join(HERE, "explain-out.txt"), "w") as f:
        f.write("\n".join(log))


if __name__ == "__main__":
    main()
