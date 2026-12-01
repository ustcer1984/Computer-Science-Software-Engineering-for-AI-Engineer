"""§2 and §4 of M03 Ch3 §4: single-leader replication in PostgreSQL 18, primary pg-a and streaming replica pg-b.

Parts (each prints a block of pg-repl-out.txt; part A also writes pg-commit.csv for Figure 2):
  A  commit latency of one-row INSERTs for each synchronous_commit level, at round-trip times 0, 2 and 70 ms
  B  read-your-writes on the replica: how often a row just committed on the primary is missing on the replica
  C  failover: SIGKILL the primary under write load, promote the replica, count acknowledged rows that are gone
  D  synchronous replication with the replica frozen: what a commit does, and what a cancelled commit leaves behind

    docker build -t dist-pg18 -f Dockerfile.pg .
    python pg_repl.py            # about 8 minutes
    python pg_repl.py --only-d   # part D alone
"""
import csv
import statistics
import sys
import threading
import time

import psycopg

from net import NET, ensure_network, sh, shape_all, wait_for

A, B = "pg-a", "pg-b"
DSN = {A: "postgresql://postgres:pg@localhost:55501/postgres", B: "postgresql://postgres:pg@localhost:55502/postgres"}
PGDATA = "/var/lib/postgresql/18/docker"
LEVELS = ["off", "local", "remote_write", "on", "remote_apply"]
RTTS = [0, 2, 70]  # ms: same machine, two zones in one region, two regions (e.g. Singapore-Tokyo)


def start_cluster():
    """Fresh primary and replica; synchronous_standby_names = '*' so the per-session synchronous_commit decides."""
    ensure_network()
    sh(f"docker rm -f {A} {B}", check=False)
    sh(f"docker run -d --name {A} --network {NET} --cap-add NET_ADMIN -p 55501:5432 -e POSTGRES_PASSWORD=pg "
       f"dist-pg18 -c shared_buffers=256MB -c synchronous_standby_names='*'")
    wait_for(lambda: psycopg.connect(DSN[A], autocommit=True).execute("SELECT 1").fetchone())
    sh(f"docker exec {A} bash -c \"echo 'host replication all all scram-sha-256' >> {PGDATA}/pg_hba.conf\"")
    with psycopg.connect(DSN[A], autocommit=True) as c:
        c.execute("SET synchronous_commit = local")   # no replica yet: a synchronous commit would wait for ever (D)
        c.execute("SELECT pg_reload_conf()")
        c.execute("CREATE TABLE t (id bigserial PRIMARY KEY, writer int, at timestamptz DEFAULT now())")
    sh(f"docker run -d --name {B} --network {NET} --cap-add NET_ADMIN -p 55502:5432 -e PGPASSWORD=pg "
       f"--entrypoint bash dist-pg18 -c \"gosu postgres pg_basebackup -h {A} -U postgres -D {PGDATA} -R -X stream "
       f"-C -S slot_b && exec gosu postgres postgres -D {PGDATA}\"")
    wait_for(lambda: psycopg.connect(DSN[B], autocommit=True).execute("SELECT pg_is_in_recovery()").fetchone()[0])
    wait_for(lambda: psycopg.connect(DSN[A], autocommit=True).execute(
        "SELECT count(*) FROM pg_stat_replication WHERE state = 'streaming' AND sync_state = 'sync'").fetchone()[0])


def conn(node, level=None):
    c = psycopg.connect(DSN[node], autocommit=True)
    if level:
        c.execute(f"SET synchronous_commit = {level}")
    return c


def pct(xs, q):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(q * (len(xs) - 1)))]


def part_a():
    print("\n== A. commit latency of a one-row INSERT (autocommit), p50 / p99 ms")
    rows = []
    for rtt in RTTS:
        shape_all([A, B], rtt / 2)
        for lv in LEVELS:
            c = conn(A, lv)
            n = 400 if rtt < 10 else 60
            for _ in range(20):
                c.execute("INSERT INTO t (writer) VALUES (0)")
            lat = []
            for _ in range(n):
                t = time.perf_counter()
                c.execute("INSERT INTO t (writer) VALUES (0)")
                lat.append((time.perf_counter() - t) * 1e3)
            rows.append([rtt, lv, round(statistics.median(lat), 3), round(pct(lat, 0.99), 3), n])
            print(f"RTT {rtt:>3} ms  synchronous_commit={lv:<13} p50 {statistics.median(lat):8.3f}  "
                  f"p99 {pct(lat, 0.99):8.3f}  (n={n})")
            c.close()
    shape_all([A, B], 0)
    with open("pg-commit.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rtt_ms", "synchronous_commit", "p50_ms", "p99_ms", "n"])
        w.writerows(rows)


def part_b():
    print("\n== B. read your own write on the replica, immediately after the primary acknowledged the commit")
    for rtt in RTTS:
        shape_all([A, B], rtt / 2)
        for lv in ("local", "on", "remote_apply"):
            w, r = conn(A, lv), conn(B)
            n = 300 if rtt < 10 else 60
            stale, delays = 0, []
            for _ in range(n):
                i = w.execute("INSERT INTO t (writer) VALUES (1) RETURNING id").fetchone()[0]
                t = time.perf_counter()
                if r.execute("SELECT 1 FROM t WHERE id = %s", (i,)).fetchone():
                    continue
                stale += 1
                while not r.execute("SELECT 1 FROM t WHERE id = %s", (i,)).fetchone():
                    pass
                delays.append((time.perf_counter() - t) * 1e3)
            d = f"; when missing, visible after p50 {statistics.median(delays):.2f} ms, max {max(delays):.2f} ms" \
                if delays else ""
            print(f"RTT {rtt:>3} ms  synchronous_commit={lv:<13} missing on first read: {stale}/{n} "
                  f"({100 * stale / n:.0f}%){d}")
            w.close()
            r.close()
    shape_all([A, B], 0)


def part_c(rtt, level, writers=4, seconds=3.0):
    """Fresh cluster, `writers` threads inserting as fast as they can, then SIGKILL the primary and promote."""
    start_cluster()
    shape_all([A, B], rtt / 2)
    acked = [[] for _ in range(writers)]
    errors = [0] * writers
    stop = threading.Event()

    def writer(k):
        c = conn(A, level)
        while not stop.is_set():
            try:
                acked[k].append(c.execute("INSERT INTO t (writer) VALUES (%s) RETURNING id", (k,)).fetchone()[0])
            except Exception:  # noqa: BLE001 - the primary is killed under us
                errors[k] += 1
                return

    th = [threading.Thread(target=writer, args=(k,)) for k in range(writers)]
    for x in th:
        x.start()
    time.sleep(seconds)
    sh(f"docker kill -s KILL {A}")
    stop.set()
    for x in th:
        x.join()
    r = conn(B)
    r.execute("SELECT pg_promote(wait => true)")
    have = {i for (i,) in r.execute("SELECT id FROM t")}
    ack = {i for a in acked for i in a}
    lost = ack - have
    extra = have - ack
    print(f"RTT {rtt:>3} ms  synchronous_commit={level:<13} acknowledged {len(ack):>6}  lost after failover "
          f"{len(lost):>5}  on the new primary but never acknowledged {len(extra)}")


def part_d():
    print("\n== D. synchronous_commit=on, replica frozen (docker pause)")
    start_cluster()
    sh(f"docker pause {B}")
    c = conn(A, "on")
    pid = c.execute("SELECT pg_backend_pid()").fetchone()[0]
    c.execute("SET statement_timeout = '3s'")
    notices, outcome = [], {}
    c.add_notice_handler(lambda d: notices.append(f"{d.severity}: {d.message_primary}"))

    def insert():
        t = time.perf_counter()
        try:
            c.execute("INSERT INTO t (writer) VALUES (42) RETURNING id")
            outcome["r"] = "returned normally"
        except Exception as e:  # noqa: BLE001
            outcome["r"] = f"raised {type(e).__name__}: {str(e).strip().splitlines()[0]}"
        outcome["t"] = time.perf_counter() - t

    th = threading.Thread(target=insert)
    th.start()
    time.sleep(10)
    mon = conn(A, "local")
    st = mon.execute("SELECT wait_event, round(extract(epoch FROM now() - query_start)) FROM pg_stat_activity "
                     "WHERE pid = %s", (pid,)).fetchone()
    print(f"after 10 s, with statement_timeout = 3s, the INSERT is still waiting: wait_event {st[0]}, "
          f"running {st[1]:.0f} s")
    seen = mon.execute("SELECT count(*) FROM t WHERE writer = 42").fetchone()[0]
    print(f"rows with writer=42 visible to another session on the primary while it waits: {seen}")
    mon.execute("SELECT pg_cancel_backend(%s)", (pid,))
    th.join()
    print(f"after pg_cancel_backend: the INSERT {outcome['r']} after {outcome['t']:.2f} s")
    for m in notices:
        print(f"  server notice to the client: {m}")
    seen = mon.execute("SELECT count(*) FROM t WHERE writer = 42").fetchone()[0]
    print(f"rows with writer=42 visible on the primary afterwards: {seen}")
    loc = conn(A, "local")
    t = time.perf_counter()
    loc.execute("INSERT INTO t (writer) VALUES (43)")
    print(f"the same INSERT with synchronous_commit=local: {1e3 * (time.perf_counter() - t):.2f} ms")
    sh(f"docker unpause {B}")


if __name__ == "__main__":
    print("PostgreSQL", sh("docker run --rm dist-pg18 postgres --version"))
    if "--only-d" in sys.argv:
        part_d()
        sh(f"docker rm -f {A} {B}")
        raise SystemExit
    start_cluster()
    part_a()
    part_b()
    print("\n== C. failover: 4 writers for 3 s, then SIGKILL the primary and promote the replica")
    for rtt, lv in ((2, "local"), (70, "local"), (2, "on"), (70, "on")):
        for _ in range(3):
            part_c(rtt, lv)
    part_d()
    sh(f"docker rm -f {A} {B}")
