"""§5 of M03 Ch3 §4: partitioning, computed exactly on real key sets and on §3's graph.

Parts (each prints a block of partition-out.txt; part C also writes scatter.csv for Figure 3):
  A  adding a fifth node to four: share of 1,000,000 keys that move, and load balance, for hash mod N, a consistent-
     hash ring with 1 and with 256 virtual nodes per node, and 1,024 fixed slots
  B  §3's follow graph (1,000,000 users, 9,973,434 edges) split over P machines by hashing the user id and by city:
     share of edges that cross machines, and how many machines a 3-hop reach query has to ask
  C  scatter-gather: a query that asks n shards in parallel waits for the slowest. The single-shard latencies are
     20,000 measured primary-key lookups on §3's PostgreSQL; the fan-out percentiles are resampled from them

    python partition_sim.py      # about 1 minute; part C needs §3's graph-pg container running
"""
import bisect
import csv
import hashlib
import random
import sys
import time

import numpy as np

sys.path.insert(0, "../03-graph-data")
from common import PG_DSN, build_graph  # noqa: E402


def h64(s):
    return int.from_bytes(hashlib.blake2b(s.encode(), digest_size=8).digest(), "big")


def part_a(n_keys=1_000_000):
    print("\n== A. 4 nodes -> 5 nodes, 1,000,000 keys")
    hs = np.array([h64(f"user:{i}") for i in range(n_keys)], dtype=np.uint64)

    def ring(nodes, vnodes):
        pts = sorted((h64(f"node{j}#{v}"), j) for j in range(nodes) for v in range(vnodes))
        keys = np.array([p for p, _ in pts], dtype=np.uint64)
        owner = np.array([j for _, j in pts])
        idx = np.searchsorted(keys, hs, side="left") % len(keys)   # next point clockwise, wrapping round
        return owner[idx]

    def slots(nodes, n_slots=1024):
        """Slots assigned to nodes; adding a node takes an equal share of slots from every existing node."""
        own = np.arange(n_slots) % 4
        for new in range(4, nodes):
            per_old = n_slots // (new + 1) // new
            for old in range(new):
                take = np.flatnonzero(own == old)[:per_old]
                own[take] = new
        return own[(hs % np.uint64(n_slots)).astype(np.int64)]

    schemes = {
        "hash mod N": lambda n: (hs % np.uint64(n)).astype(np.int64),
        "ring, 1 point per node": lambda n: ring(n, 1),
        "ring, 256 points per node": lambda n: ring(n, 256),
        "1,024 fixed slots": slots,
    }
    for name, f in schemes.items():
        a4, a5 = f(4), f(5)
        moved = (a4 != a5).mean()
        load4 = np.bincount(a4, minlength=4)
        load5 = np.bincount(a5, minlength=5)
        print(f"{name:<26} moved {100 * moved:5.1f}%   busiest node / mean: 4 nodes {load4.max() / load4.mean():.2f}, "
              f"5 nodes {load5.max() / load5.mean():.2f}")
    print("(ideal: 20.0% moved, every node 1.00)")


def part_b():
    print("\n== B. §3's graph split over P machines")
    city, _, src, dst = build_graph()
    n = len(city)
    uh = np.array([h64(f"user:{i}") for i in range(n)], dtype=np.uint64)
    order = np.argsort(src, kind="stable")
    col = dst[order]
    indptr = np.zeros(n + 1, dtype=np.int64)
    np.cumsum(np.bincount(src, minlength=n), out=indptr[1:])
    starts = random.Random(11).sample(range(n), 20)
    sizes = np.bincount(city)
    for P in (4, 16):
        by_hash = (uh % np.uint64(P)).astype(np.int64)
        part_of_city = np.zeros(len(sizes), dtype=np.int64)
        load = np.zeros(P)
        for c in np.argsort(-sizes):                     # biggest city first onto the emptiest machine
            m = int(np.argmin(load))
            part_of_city[c] = m
            load[m] += sizes[c]
        by_city = part_of_city[city]
        for name, part in (("hash of user id", by_hash), ("by city", by_city)):
            cut = (part[src] != part[dst]).mean()
            lb = np.bincount(part, minlength=P)
            touched, remote = [], []
            for s in starts:
                seen = np.zeros(n, dtype=bool)
                seen[s] = True
                frontier = np.array([s])
                machines, rem, tot = {int(part[s])}, 0, 0
                for _ in range(3):                       # expanding a node = reading its neighbour list
                    machines.update(np.unique(part[frontier]).tolist())
                    rem += int((part[frontier] != part[s]).sum())
                    tot += len(frontier)
                    nxt = np.unique(np.concatenate([col[indptr[u]:indptr[u + 1]] for u in frontier]))
                    nxt = nxt[~seen[nxt]]
                    seen[nxt] = True
                    frontier = nxt
                touched.append(len(machines))
                remote.append(rem / tot)
            print(f"P = {P:>2}  {name:<16} edges crossing machines {100 * cut:5.1f}%   biggest machine / mean "
                  f"{lb.max() / lb.mean():.2f}   3-hop reach: machines asked (median of 20) {int(np.median(touched))}"
                  f"/{P}, neighbour lists read remotely {100 * np.median(remote):.0f}%")


def part_c(n_meas=20_000):
    print("\n== C. scatter-gather: wait for the slowest of n shards")
    import psycopg
    pg = psycopg.connect(PG_DSN, autocommit=True)
    rng = random.Random(3)
    for _ in range(2000):
        pg.execute("SELECT dst FROM follows WHERE src = %s LIMIT 1", (rng.randrange(1_000_000),)).fetchone()
    lat = []
    for _ in range(n_meas):
        u = rng.randrange(1_000_000)
        t = time.perf_counter()
        pg.execute("SELECT dst FROM follows WHERE src = %s LIMIT 1", (u,)).fetchone()
        lat.append((time.perf_counter() - t) * 1e3)
    lat = np.array(lat)
    print(f"one lookup, measured: p50 {np.median(lat):.3f} ms, p99 {np.percentile(lat, 99):.3f} ms, "
          f"p99.9 {np.percentile(lat, 99.9):.3f} ms (n = {n_meas})")
    g = np.random.default_rng(5)
    rows = []
    for k in (1, 2, 4, 8, 16, 32, 64, 128):
        mx = lat[g.integers(0, len(lat), size=(100_000, k))].max(axis=1)
        p50, p99 = np.median(mx), np.percentile(mx, 99)
        share = 1 - 0.99 ** k
        rows.append([k, round(p50, 4), round(p99, 4), round(share, 4)])
        print(f"fan-out {k:>3}: p50 {p50:.3f} ms  p99 {p99:.3f} ms   requests that hit at least one shard's p99: "
              f"{100 * share:4.1f}%")
    with open("scatter.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["fanout", "p50_ms", "p99_ms", "share_hitting_a_p99"])
        w.writerows(rows)


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
