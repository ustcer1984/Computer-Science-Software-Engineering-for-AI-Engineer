"""§11 Table 8: the fixed cost of one call that does no work, per database and per client call style.

Every query returns the constant 1, so the time is the cost of getting a request to the server and the answer back:
the client library, the protocol, the server's per-query bookkeeping and the Docker port forward.

    python fixed_cost_bench.py                      # all methods, prints Table 8 (fixed-cost-out.txt)
    python fixed_cost_bench.py --only NAME --n N    # one method, N calls, no output (run it under strace -c)
    python fixed_cost_bench.py --prefix neo4j       # only the methods whose name starts with "neo4j"
    python fixed_cost_bench.py --hops               # re-time Table 3's 1-3 hop queries on a warmed-up JVM

Servers (Docker, one laptop): Neo4j and PostgreSQL 18 from README.md; Memgraph, FalkorDB and Apache AGE started as
    docker run -d --name fc-memgraph -p 57688:7687 memgraph/memgraph:3.7.1 --telemetry-enabled=false
    docker run -d --name fc-falkor   -p 56391:6379 falkordb/falkordb:latest
    docker run -d --name fc-age -e POSTGRES_PASSWORD=pg -p 55435:5432 apache/age:release_PG17_1.6.0
"""
import argparse
import statistics
import time

import numpy as np
import psycopg
import redis
from neo4j import GraphDatabase

from common import NEO4J_URI, PG_DSN

MEMGRAPH_URI = "bolt://localhost:57688"
AGE_DSN = "postgresql://postgres:pg@localhost:55435/postgres"
FALKOR_PORT = 56391

RUNS, CALLS, WARMUP = 5, 2000, 500


def methods():
    """Return {name: (description, zero-argument call)}. Connections are opened once and reused."""
    m = {}

    for label, uri in (("neo4j", NEO4J_URI), ("memgraph", MEMGRAPH_URI)):
        d = GraphDatabase.driver(uri)
        s = d.session(database="neo4j" if label == "neo4j" else None)
        m[f"{label}_autocommit"] = ("session.run('RETURN 1'), auto-commit transaction",
                                    lambda s=s: s.run("RETURN 1").consume())
        tx_holder = {}

        def in_tx(s=s, h=tx_holder):
            if "tx" not in h:
                h["tx"] = s.begin_transaction()
            h["tx"].run("RETURN 1").consume()
        m[f"{label}_in_tx"] = ("tx.run('RETURN 1'), many statements in one open transaction", in_tx)
        m[f"{label}_execute_query"] = ("driver.execute_query('RETURN 1'), managed transaction per call",
                                       lambda d=d: d.execute_query("RETURN 1"))

    pg = psycopg.connect(PG_DSN, autocommit=True)
    m["pg18_select"] = ("SELECT 1, autocommit", lambda: pg.execute("SELECT 1").fetchone())

    age = psycopg.connect(AGE_DSN, autocommit=True)
    age.execute("LOAD 'age'")
    age.execute("SET search_path = ag_catalog, public")
    m["age_select"] = ("SELECT 1 on the same PostgreSQL 17 server", lambda: age.execute("SELECT 1").fetchone())
    m["age_cypher"] = ("SELECT * FROM cypher('social', $$ RETURN 1 $$) AS (x agtype)",
                       lambda: age.execute("SELECT * FROM cypher('social', $$ RETURN 1 $$) AS (x agtype)").fetchone())

    r = redis.Redis(port=FALKOR_PORT)
    m["falkor_ping"] = ("PING (no query at all)", lambda: r.ping())
    m["falkor_query"] = ("GRAPH.QUERY social 'RETURN 1'", lambda: r.execute_command("GRAPH.QUERY", "social", "RETURN 1"))
    m["falkor_ro_query"] = ("GRAPH.RO_QUERY social 'RETURN 1'",
                            lambda: r.execute_command("GRAPH.RO_QUERY", "social", "RETURN 1"))

    rng = np.random.default_rng(1)
    indptr = np.cumsum(np.concatenate([[0], rng.poisson(10, 1_000_000)]))
    col = rng.integers(0, 1_000_000, indptr[-1])
    m["inprocess_neighbours"] = ("col[indptr[u]:indptr[u+1]] on numpy arrays in this process",
                                 lambda: col[indptr[12345]:indptr[12346]])
    return m


def measure(fn):
    """Return (p50 ms, p99 ms, mean ms, client CPU µs per call), each the median over RUNS runs of CALLS calls.

    Client CPU is this process's CPU time (all threads) divided by the calls: compare it with the mean, not the p50."""
    for _ in range(WARMUP):
        fn()
    p50s, p99s, means, cpus = [], [], [], []
    for _ in range(RUNS):
        lat = []
        c0 = time.process_time()
        for _ in range(CALLS):
            t = time.perf_counter()
            fn()
            lat.append((time.perf_counter() - t) * 1e3)
        cpus.append((time.process_time() - c0) / CALLS * 1e6)
        means.append(statistics.fmean(lat))
        lat.sort()
        p50s.append(statistics.median(lat))
        p99s.append(lat[int(0.99 * (CALLS - 1))])
    return statistics.median(p50s), statistics.median(p99s), statistics.median(means), statistics.median(cpus)


def warm_hops():
    """Re-time reach_bench.py's neo4j_bfs and pg_cte at 1-3 hops, same 20 starts, after 2,000 warm-up calls each.

    reach_bench.py measured its fixed cost first thing after connecting and timed each depth after only 20 warm-up
    calls, so the Neo4j numbers there include a JVM that had not finished compiling the hot code paths."""
    from reach_bench import CTE_SET, STARTS
    d = GraphDatabase.driver(NEO4J_URI)
    ns = d.session(database="neo4j")
    pg = psycopg.connect(PG_DSN, autocommit=True)
    print("k-hop reach, p50/p99 ms over 5 runs x 400 calls (20 starts in turn) after 2,000 warm-up calls")
    for k in (1, 2, 3):
        q = f"MATCH (a:User {{id:$id}})-[:FOLLOWS*1..{k}]->(b) WHERE b <> a RETURN count(DISTINCT b) AS n"
        fns = {"neo4j_bfs": lambda i: ns.run(q, id=STARTS[i % 20]).single()["n"],
               "pg_cte": lambda i: pg.execute(CTE_SET, {"s": STARTS[i % 20], "k": k}).fetchone()[0]}
        for name, fn in fns.items():
            for i in range(2000):
                fn(i)
            p50s, p99s = [], []
            for _ in range(5):
                lat = []
                for i in range(400):
                    t = time.perf_counter()
                    fn(i)
                    lat.append((time.perf_counter() - t) * 1e3)
                lat.sort()
                p50s.append(statistics.median(lat))
                p99s.append(lat[int(0.99 * 399)])
            print(f"k={k} {name:<10} p50 {statistics.median(p50s):.3f}  p99 {statistics.median(p99s):.3f}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--only")
    ap.add_argument("--n", type=int, default=10_000)
    ap.add_argument("--hops", action="store_true")
    ap.add_argument("--prefix", default="", help="measure only methods whose name starts with this")
    a = ap.parse_args()
    if a.hops:
        warm_hops()
        raise SystemExit
    ms = methods()
    if a.only:
        fn = ms[a.only][1]
        for _ in range(a.n):
            fn()
    else:
        print(f"{RUNS} runs x {CALLS} calls after {WARMUP} warm-up calls; p50/p99 = median over runs")
        print(f"{'method':<22} {'p50 ms':>8} {'p99 ms':>8} {'mean ms':>8} {'client CPU us':>14}  call")
        for name, (desc, fn) in ms.items():
            if not name.startswith(a.prefix):
                continue
            p50, p99, mean, cpu = measure(fn)
            print(f"{name:<22} {p50:8.3f} {p99:8.3f} {mean:8.3f} {cpu:14.1f}  {desc}")
