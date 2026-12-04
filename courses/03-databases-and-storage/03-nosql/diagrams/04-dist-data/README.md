# Raw data for M03 Ch3 §4

PostgreSQL 18.6 (`postgres:18` + iproute2, `Dockerfile.pg`) and MongoDB 8.2.12 (`mongo:8.2` + iproute2,
`Dockerfile.mongo`) in Docker on one laptop (22 cores), 2026-12-01. Python clients: psycopg 3.3.9, pymongo 4.20.2,
numpy, matplotlib. Every database container sits on the Docker network `distnet`; `net.py` uses `tc netem` inside the
containers to delay or drop traffic **between database nodes only**. The client reaches each node through a published
port and is never delayed, so it stands next to the primary. A one-way delay $d$ on both nodes gives a round-trip time
of $2d$: 0 ms (same machine), 2 ms (two zones in one region), 70 ms (two regions, such as Singapore and Tokyo).

**How to read the numbers.** Laptop timings are noisy; the section relies on the size of the effects (one round trip
per synchronous commit, 100% stale reads, hundreds of lost writes), not on single tenths of a millisecond.

Files:

- `net.py` — docker helper and the netem shaping (`shape`, `shape_all`).
- `pg_repl.py`, `pg-repl-out.txt`, `pg-commit.csv` — §2 Tables 3 and 4, Figure 2(a), the frozen-replica experiment.
  Primary `pg-a` with `synchronous_standby_names = '*'`; `synchronous_commit` set per session. **Setup trap found on
  the way:** with `synchronous_standby_names` set before any replica exists, the first `CREATE TABLE` waits for ever;
  the setup connection uses `synchronous_commit = local`. **Also found:** `statement_timeout` does not interrupt the
  wait for a synchronous replica (part D); the first run hung until killed. Part D was re-run alone with
  `--only-d` after that fix, and its output appended to parts A–C.
  Part C (failover): at 70 ms the loss (81–90 rows) is less than 35 ms of commits would suggest: Docker tears a
  container down over a few milliseconds and some packets already queued by netem still go out.
- `mongo_partition.py`, `mongo-out.txt`, `mongo-latency.csv` — §3 Tables 5 and 6, Figure 2(b). One run of the
  partition; the 21 s to elect m3 is longer than MongoDB's documented typical median (12 s) and was not investigated.
  Of the 990 `w: 1` writes acknowledged after the partition command started, 31 reached the secondaries before the
  three `tc` commands had all taken effect.
- `partition_sim.py`, `partition-out.txt`, `scatter.csv` — §5 Tables 8 and 9, Figure 4. Part B uses §3's graph
  (`../03-graph-data/common.py`); part C measures 20,000 primary-key lookups on §3's `graph-pg` container and resamples
  the slowest of $n$.

Figures 2 and 4 are drawn by `../04-dist-figures.py`.
- `rds-write-latency.csv` — §11 Figure 5 and Table 13. Not a laptop measurement: hourly CloudWatch `WriteLatency`
  (average seconds per disk write, stored here in ms) and `WriteIOPS` for three production Amazon RDS for PostgreSQL
  17 instances in one account and region, all gp3 at 3,000 IOPS, 2026-11-20 to 2026-12-04 (UTC hours). Instance names
  are replaced by `single-az`, `multi-az-a`, `multi-az-b`. The section uses hours with 1 to 3 write IOPS so the three
  are compared at the same load. An observation, not a controlled experiment: instance classes and workloads differ.
