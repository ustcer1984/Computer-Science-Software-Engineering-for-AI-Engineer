"""§6: what wait-event sampling of pg_stat_activity shows for four workloads that are slow for different reasons.

16 client processes run one workload for 10 s while a sampler polls pg_stat_activity every 10 ms and counts, for
every active client session, its wait_event_type:wait_event (no wait event = running on the CPU).

    hot row          UPDATE counters SET n = n + 1 WHERE id = 1               (every session wants one row lock)
    spread, commit   the same UPDATE on a random one of 100,000 rows         (each commit waits for its WAL flush)
    spread, no wait  the same with synchronous_commit = off                   (no flush wait at commit)
    reads            SELECT one user by primary key                           (pure reads, all in memory)

Output: waits-scenarios.csv.  Run: python waits.py   (about 1 minute)
"""
import csv
import multiprocessing as mp
import os
import random
import time
from collections import Counter

import common

HERE = os.path.dirname(os.path.abspath(__file__))
CLIENTS, SECONDS = 16, 10
SCENARIOS = {
    "hot row": ("UPDATE counters SET n = n + 1 WHERE id = 1", None, "on"),
    "spread, commit": ("UPDATE counters SET n = n + 1 WHERE id = %s", 100_000, "on"),
    "spread, no wait": ("UPDATE counters SET n = n + 1 WHERE id = %s", 100_000, "off"),
    "reads": ("SELECT name FROM users WHERE user_id = %s", 100_000, "on"),
}


def client(i, sql, nkeys, sync, stop, out):
    rng = random.Random(i)
    n = 0
    with common.connect() as c:
        c.execute(f"SET synchronous_commit = {sync}")
        t0 = time.time()
        while not stop.is_set():
            c.execute(sql, (rng.randint(1, nkeys),) if nkeys else None)
            n += 1
    out.put(n / (time.time() - t0))


def main():
    common.start()
    with common.connect() as c:
        c.execute("DROP TABLE IF EXISTS counters")
        c.execute("CREATE TABLE counters (id int PRIMARY KEY, n bigint NOT NULL DEFAULT 0)")
        c.execute("INSERT INTO counters SELECT g FROM generate_series(1, 100000) g")
        c.execute("VACUUM ANALYZE counters")
    rows = []
    for name, (sql, nkeys, sync) in SCENARIOS.items():
        stop, out = mp.Event(), mp.Queue()
        ps = [mp.Process(target=client, args=(i, sql, nkeys, sync, stop, out)) for i in range(CLIENTS)]
        for p in ps:
            p.start()
        time.sleep(1)                                   # let them connect and settle
        waits, ticks = Counter(), 0
        with common.connect() as c:
            t_end = time.time() + SECONDS
            while time.time() < t_end:
                for wt, we in c.execute("SELECT wait_event_type, wait_event FROM pg_stat_activity "
                                        "WHERE backend_type = 'client backend' AND state = 'active' "
                                        "AND pid <> pg_backend_pid()"):
                    waits[f"{wt}:{we}" if wt else "CPU (no wait event)"] += 1
                ticks += 1
                time.sleep(0.01)
        stop.set()
        rate = sum(out.get() for _ in ps)                # statements per second, all clients
        for p in ps:
            p.join()
        seen = sum(waits.values())
        print(f"{name}: {rate:,.0f} statements/s, {ticks} ticks, "
              f"{seen / ticks:.1f} active sessions per tick")
        for k, v in waits.most_common():
            print(f"    {k:<32} {100 * v / seen:5.1f} %")
            rows.append((name, k, v, ticks, round(100 * v / seen, 1), round(rate)))
    with open(os.path.join(HERE, "waits-scenarios.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["scenario", "wait", "samples", "ticks", "share_pct", "statements_per_s"])
        w.writerows(rows)


if __name__ == "__main__":
    main()
