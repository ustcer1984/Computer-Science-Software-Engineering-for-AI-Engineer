# M03 · Ch4 · §1 — Measuring before tuning: finding the queries that actually cost

> **Module:** Databases & Storage (from first principles)
> **Chapter:** Efficiency — making one database do less work: measuring first, indexes that pay for themselves,
> connections and pooling, caching
> **Section:** Before you change anything for speed, you need to know where the time goes, and intuition is a poor
> guide: the query that looks slow is often not the one that costs. This section is about the instruments PostgreSQL
> gives you and what each can and cannot see. `pg_stat_statements` adds up time per query shape; `EXPLAIN (ANALYZE,
> BUFFERS)` and `auto_explain` show one execution operator by operator; wait events in `pg_stat_activity` show what
> sessions are waiting for; and the client's own clock shows what the database never sees, the network. Everything is
> measured on PostgreSQL 18 in Docker on one laptop, with a simulated web shop sending 100,000 requests that include a
> missing index, an N+1 loop, a query that is fast on average and slow at the 99th percentile, and a two-second report.
> `tc netem` adds client-to-database round-trip time. The scripts are in `diagrams/01-measure-data/`.
> **Status:** 🔵 PREPARED 2026-12-04 — body written, awaiting your read and the Q&A.
> **Prerequisites:** **Ch1 §3** (reading `EXPLAIN ANALYZE`, row estimates; its §8c named the tools this section
> opens), **Ch1 §4** (B-tree indexes and what they cost), **Ch2 §1** (the write-ahead log, `fsync`, group commit),
> **Ch2 §3** (row locks, `pg_stat_activity`) and **Ch3 §4** (round-trip time, the tail of a fan-out).

**Estimated study time:** 3 hours including the hands-on.

---

## Why this section exists — and how it's pitched

Every efficiency chapter is tempted to start with fixes: add an index, add a cache, add a pool. Each of those has a
cost (Ch4 §2 to Ch4 §4 measure them), and each helps only if it removes work that was actually being done. So the first
skill is not a fix; it is finding where the time goes. The same 100,000 requests, measured from the server and from the
client, gave five results that intuition gets wrong:

- **The query that cost the most was not the slow one.** A two-second report was the slowest query by far and the
  only one the slow-query log reliably caught. It used 13.5% of the server's time. A 66-millisecond lookup on a column
  with no index used **69.7%**, and only 48 of its 490 executions crossed the 100 ms slow-query threshold. One
  `CREATE INDEX` cut total server execution time from 46.3 s to 12.9 s.
- **The database cannot see the N+1.** Fetching each order's items with its own query took 3.7% of server time. The
  same endpoint took **30% of the clients' time** (22.3 s of 73.4 s), because every query is also a round trip.
  Replacing the loop with one query halved the endpoint's latency (0.75 to 0.34 ms) while server time barely moved
  (12.9 to 11.9 s). Through an object-relational mapper (ORM) with 1 ms to the database, lazy loading took 17.3 ms per
  request against 2.7 ms for one join.
- **The mean described no request.** The account-summary query had a median of 0.13 ms, a mean of 0.33 ms and a 99th
  percentile of 8.6 ms. Almost no request took anything near the mean: 98% took under 0.4 ms, and the 2% that were
  power users took 6 to 21 ms.
- **Each instrument distorts in a specific way.** Per-node timing in `EXPLAIN ANALYZE` added 48% to a scan (123 to
  182 ms). A fully cached sequential scan still reported 39,420 of 41,148 pages as `read`, because of how PostgreSQL
  protects its cache from big scans. And the psycopg 3 driver's choice of integer types made `pg_stat_statements` file
  one query under three separate entries.
- **Wait events say why a session is slow, not just that it is.** Sixteen sessions updating one row managed 643
  statements per second and spent 92% of their time waiting for row locks; the same update on random rows did 20,730
  per second and spent 93% of its time waiting for the write-ahead log to reach disk; with `synchronous_commit = off`,
  98,523 per second.

The pitch matches the earlier chapters: mechanisms first, then measurements, then a choosing table and the failure
modes. This section fixes almost nothing on purpose. It is about how you know what to fix.

---

## 1. The method, and what each instrument can see

<details>
<summary><b>Vocabulary for this section</b> — terms and abbreviations (click to expand)</summary>

**Abbreviations**

| Short | Stands for | Meaning |
|---|---|---|
| **RTT** | round-trip time | time for a message to reach the database and the reply to come back |
| **ORM** | object-relational mapper | a library that maps tables to classes and writes the SQL for you (SQLAlchemy, Django, Active Record) |
| **p50 / p99** | 50th / 99th percentile | the latency that half / 99% of requests beat |
| **I/O** | input/output | here, reading or writing data pages or the log on disk |
| **WAL** | write-ahead log | PostgreSQL's change log, flushed to disk at commit (Ch2 §1) |
| **SQL** | Structured Query Language | the language the queries are written in |

**Terms**

| Term | Definition |
|---|---|
| **Instrument** | anything that records where time goes: a statistics view, a plan, a log, a client-side timer |
| **Query shape** | a statement with its constants replaced by placeholders; all executions of one shape are counted together |
| **Top contributor** | the query (or endpoint) responsible for the largest share of total time |
| **Observer effect** | the change in what you measure caused by measuring it |
| **Wait event** | what a PostgreSQL session is blocked on at this instant: a lock, a disk read, the client |

</details>

The method fits in one line, and every part of it is there because skipping it has a known failure:

1. **Measure** the whole workload, not the query you suspect.
2. **Rank** by total time, and find the few contributors that hold most of it.
3. **Explain** the top one: its plan, its buffers, what it waits on.
4. **Change one thing.**
5. **Measure again**, the same way, and keep the change only if the number moved.

Ranking first matters because time is additive and attention is not. If one query holds 70% of the time, making
everything else infinitely fast saves 30%. Changing one thing at a time matters because two simultaneous changes can
cancel or mask each other, and you learn nothing about either. Measuring again the same way matters because a laptop,
a cache and a busy neighbour all move numbers by more than many fixes do.

No single instrument sees the whole request. Figure 1 shows where each one sits.

<!-- DIAGRAM:START -->
![Diagram 1](diagrams/01-measuring-before-tuning-1.svg)

<details>
<summary>Diagram source (Mermaid)</summary>

```mermaid
flowchart TB
    H["request handler"] --> D["driver or ORM"]
    D -- "one network round trip<br/>per statement" --> PP["parse and plan"]
    PP --> EX["execute:<br/>CPU, buffer reads"]
    EX --> WT["wait: row lock, WAL flush,<br/>disk read, client"]
    I1["client-side timing, tracing:<br/>sees the whole request,<br/>cannot say which part is slow"] -.-> H
    I3["EXPLAIN ANALYZE, auto_explain:<br/>one execution, per operator"] -.-> PP
    I2["pg_stat_statements:<br/>totals per query shape,<br/>blind to the network"] -.-> EX
    I4["pg_stat_activity wait events:<br/>sampled: what each session<br/>is waiting for now"] -.-> WT

    classDef inst fill:#eef2ff,stroke:#4338ca,color:#1e1b4b
    classDef app fill:#fefce8,stroke:#a16207,color:#422006
    classDef db fill:#ecfdf5,stroke:#047857,color:#022c22
    class I1,I2,I3,I4 inst
    class H,D app
    class PP,EX,WT db
```

</details>
<!-- DIAGRAM:END -->

**Figure 1** — the path of one request, and which instrument observes which part. Yellow boxes run in the application,
green boxes in the PostgreSQL backend process that serves the connection, blue boxes are instruments. Only the
client's clock covers the network round trips; only the server's instruments can say which operator or which wait the
time went into.

**Table 1** — PostgreSQL's built-in instruments and their blind spots.

| Instrument | Answers | Granularity | Blind to |
|---|---|---|---|
| `pg_stat_statements` | which query shapes used the most server time, calls, rows, buffers | cumulative totals per shape since the last reset | the network and the client; the distribution (no percentiles); which parameter values were slow |
| Slow-query log (`log_min_duration_statement`) | which individual executions exceeded a threshold | one log line per slow execution | everything faster than the threshold, however often it runs |
| `EXPLAIN (ANALYZE, BUFFERS)` | where one execution spent its time and pages, per operator | one execution you run by hand | other parameter values, other cache states, concurrency |
| `auto_explain` | the plans of slow executions, as they ran in production | one log entry per slow execution | the same as the slow-query log |
| `pg_stat_activity` (wait events) | what each session is doing or waiting for right now | an instantaneous snapshot; sample it to get shares | anything between samples; history, unless you store it |
| Client timing, tracing | how long the user waited, per request | every request | where inside the database the time went |

The rest of the section runs all six on one workload.

---

## 2. `pg_stat_statements`: where the time actually goes

<details>
<summary><b>Vocabulary for this section</b> — terms, abbreviations and symbols (click to expand)</summary>

**Abbreviations**

| Short | Stands for | Meaning |
|---|---|---|
| **ms** | millisecond | one thousandth of a second |
| **ORM** | object-relational mapper | library that generates SQL from objects |

**Symbols used in the formulas**

| Symbol | Reads as | Meaning |
|---|---|---|
| $T_{q}$ | "T sub q" | total execution time of query shape $q$ over the measurement window |
| $n_{q}$ | "n sub q" | number of calls of $q$ in the window |
| $\bar{t}_{q}$ | "t-bar sub q" | mean time per call of $q$ |

**Terms and columns**

| Term | Definition |
|---|---|
| **`pg_stat_statements`** | an extension (shipped with PostgreSQL, loaded through `shared_preload_libraries`) that keeps one row of counters per query shape |
| **`queryid`** | a hash of the parsed query that identifies a shape; same hash, same row |
| **Normalization** | replacing constants with `$1`, `$2` … so that executions with different values share a row |
| **`total_exec_time`** | milliseconds spent executing this shape, summed over all calls |
| **`mean_exec_time`, `stddev_exec_time`, `min_exec_time`, `max_exec_time`** | per-call summary statistics; there are no percentiles |
| **`calls`, `rows`** | executions, and rows returned or affected, summed |
| **`shared_blks_hit` / `shared_blks_read`** | 8 KB pages found in shared buffers / read in from the operating system, summed |
| **Shared buffers** | PostgreSQL's own page cache in shared memory |
| **Slow-query log** | log lines for executions longer than `log_min_duration_statement` |
| **Power user** | in this workload, one of 20 business accounts with 20,000 orders each |

</details>

### The workload

The shop has 100,000 users, 10,000 products, 1,000,000 orders and 2,992,230 order items. Twenty "power users" (think
business accounts) hold 400,000 of the orders, 20,000 each; everyone else has about six. `order_items` has its primary
key on `(order_id, line_no)` and **no index on `product_id`**. Everything fits in memory, and every run started with all
tables and indexes loaded into shared buffers, so the runs measure CPU and round trips, not disk.

Eight client processes sent 100,000 requests as fast as they could. Each request is one of five endpoints:

**Table 2** — the five endpoints of the simulated shop and how often each is called.

| Endpoint | Share of requests | What it does | Statements per request |
|---|---|---|---|
| profile | 50% | one user by primary key | 1 |
| history | 30% | the user's 10 latest orders, then **one query per order** for its items | 1 + one per order (7 on average) |
| summary | 19.5% | count and sum of **all** the user's orders; 2% of these requests are for a power user | 1 |
| product sales | 0.5% | how many of one product were sold: `WHERE product_id = $1` on the unindexed column | 1 |
| report | 3 calls in the run | revenue by category and month over every order, a three-table join | 1 |

Each endpoint stands for a real pattern: a key lookup, an N+1 loop, a query whose cost depends on the parameter, a
missing index, and an analytics query run against the production database.

### Three rankings of the same counters

`pg_stat_statements` keeps one row per query shape with running totals. The question "which query is slowest?" has
three answers depending on the column you sort by:

![Three horizontal bar charts of the same six statements in the same row order. Panel (a) total execution time in seconds: product sales by product_id 32.3 s, rank 1; report 6.3 s, rank 2; summary 5.0 s, rank 3; history items of one order (N+1) 1.7 s, rank 4; history 10 latest orders 0.6 s, rank 5; profile 0.4 s, rank 6. Panel (b) mean time per call on a log scale: report 2,087 ms rank 1; product sales 65.82 ms rank 2; summary 0.2577 ms rank 3; history 10 latest orders 0.0205 ms rank 4; history items 0.0095 ms rank 5; profile 0.0076 ms rank 6. Panel (c) calls on a log scale: history items 179,201 rank 1; profile 50,184 rank 2; history 10 latest orders 29,884 rank 3; summary 19,439 rank 4; product sales 490 rank 5; report 3 rank 6.](diagrams/01-measure-fig2.svg)

**Figure 2** — the baseline run's statements ranked by total execution time (a), mean time per call (b) and number of
calls (c), from `pg_stat_statements` (`statements.csv`). Rows are in the same order in all three panels; `#n` is the
statement's rank in that panel. "history: items of one order (N+1)" is the per-order query of the history endpoint.

Each panel answers a different question, and only one of them is "what should I fix first?":

- **(b), the mean, is what feels slow.** The report takes two seconds; anyone watching it run will blame it. But it ran
  three times.
- **(c), calls, is what runs most.** The N+1 item lookup ran 179,201 times. It is a warning sign of a different kind
  (§3), but at 0.0095 ms per call the server barely notices it.
- **(a), total time, is what the server actually spent.** It is the product of the other two:

$$T_{q} = n_{q} \cdot \bar{t}_{q}$$

The product-sales lookup is second by mean and fifth by calls, and first by total: 490 calls at 66 ms is 32.3 s, 69.7%
of all execution time in the run. Fixing the report entirely would have saved at most 13.5%.

### Reading a row for cost

Total time says where to look. The other columns say what kind of problem it is. Two ratios do most of the work: rows
per call, and buffers per call.

**Table 3** — per-call figures computed from the baseline run's `pg_stat_statements` counters.

| Statement | Calls | Mean | Rows per call | Shared buffers touched per call | Reading |
|---|---|---|---|---|---|
| product sales | 490 | 65.8 ms | 1 | **41,148** | reads the whole 321 MB table to return one row: a missing index |
| report | 3 | 2,087 ms | 500 | 58,187 | reads everything by design; an analytics query, not a lookup |
| summary | 19,439 | 0.26 ms | 1 | 153 on average | stddev 1.73 ms is seven times the mean: the cost depends on the parameter (§4) |
| history: items (N+1) | 179,201 | 0.0095 ms | 3 | 4 | each call is cheap; the count is the problem (§3) |
| profile | 50,184 | 0.0076 ms | 1 | 3 | a primary-key lookup: root, leaf, heap page (Ch1 §4) |

**41,148 pages to return one row** is the signature of a missing index. A B-tree lookup touches three or four pages
(the profile row); a query that touches the whole table to return one row is scanning it. The buffer count is a better
signal than the time, because time moves with load and caching while pages touched does not: the same query showed
the same 41,148 pages per call in every run.

**After one change.** The second run added `CREATE INDEX ON order_items (product_id)` and nothing else. Product sales
fell from 65.8 ms to 0.54 ms per call and from 41,148 to 300 pages per call; total server execution time fell from
46.3 s to 12.9 s; the 100,000 requests finished in 6.4 s instead of 11.0 s. The ranking then reshuffled: the report
became first at 44.5%, the summary second. That is the loop of §1 working as intended. After each fix, the next
contributor is somewhere else.

### What the slow-query log saw

The server also ran the classic slow-query log, `log_min_duration_statement = 100ms`:

**Table 4** — the slow-query log against `pg_stat_statements` in the baseline run (`slowlog.csv`).

| Statement | Share of server time | Executions | Logged as slow |
|---|---|---|---|
| product sales | 69.7% | 490 | 48 (10%) |
| report | 13.5% | 3 | 3 (100%) |
| summary | 10.8% | 19,439 | 0 |
| history: items (N+1) | 3.7% | 179,201 | 0 |

The log caught the report every time and the real top contributor one time in ten, only when contention with
the other clients pushed it past 100 ms. After the index, the log showed only the report: a log built for slow
queries cannot see a cost made of many fast ones. Lowering the threshold to catch them floods the log; a ranking by
total time needs no threshold.

### How executions are grouped, and where grouping surprises you

`pg_stat_statements` puts two executions in the same row when their parsed form hashes to the same `queryid`.
Constants become `$1`, `$2`, and whitespace, letter case and comments do not matter. That is what makes ranking by
shape possible. It also has edges, measured here (`normalize.py`):

**Table 5** — which statements PostgreSQL 18's `pg_stat_statements` puts in one entry (`normalize-out.txt`).

| Statements run | Entries | Shown as |
|---|---|---|
| `… WHERE user_id = 5`, `= 6`, `= 70000` as literal SQL text | 1 | `WHERE user_id = $1` |
| same query with different spacing, upper-case table name, a `/* comment */` | 1 | the first text seen |
| `IN (…)` lists of 2, 3 and 10 constants | 1 | `IN ($1 /*, ... */)` — new in PostgreSQL 18; earlier versions made one entry per list length |
| `= ANY(%s)` with arrays of 2 and 10 elements | 1 | `= ANY($1)` |
| the same parameterized query, psycopg 3, Python ints 7, 40,000 and 3,000,000,000 | **3** | three rows with **identical text** |
| the same, with `%s::bigint` written in the SQL | **3** | three identical rows again |
| the same, with each value wrapped in psycopg's `Int8` | 1 | one row |
| two queries selecting different column lists | 2 | correctly separate |

The psycopg row is the surprising one. psycopg 3 sends a Python `int` as the smallest integer type that holds it
(`smallint`, `integer` or `bigint`), and the parameter's type is part of the parsed query, so the hash differs. A cast in
the SQL does not help, because the cast from a `smallint` parameter is itself a different expression from a cast from
a `bigint` one. Only sending one type does.

It mattered in practice. The first run of this workload, before the `Int8` fix, showed the summary query as two rows:
one with mean 0.71 ms and one with mean 0.024 ms. That looks like two different queries, one thirty times slower. In
fact the split was by number size: user ids below 32,768 went as `smallint`, and they included all 20 power users. A
reader of that view would have looked for a difference between two identical statements. When the same text appears
twice in `pg_stat_statements`, suspect parameter types (or `search_path`, or a table alias, which the documentation
also lists) before you suspect the query.

**Operating notes**, from the documentation rather than measured here:

- The counters are **cumulative since the last reset**. To see the last hour, take two snapshots and subtract, or reset
  with `pg_stat_statements_reset()` at the start of a measurement, as this experiment did.
- The view holds at most `pg_stat_statements.max` shapes (5,000 by default) and evicts the least used.
  `pg_stat_statements_info.dealloc` counts evictions; if it keeps rising, an application is generating unique
  statements (constants glued into SQL in ways normalization cannot undo, such as dynamically built table names).
- Planning time is not tracked unless `pg_stat_statements.track_planning = on`. A query that is cheap to execute and
  expensive to plan looks free.
- The times are the server's execution time. The network, the driver and the application are not in them, which is
  the subject of §3.

---

## 3. The N+1 pattern: what the database cannot see

<details>
<summary><b>Vocabulary for this section</b> — terms, abbreviations and symbols (click to expand)</summary>

**Abbreviations**

| Short | Stands for | Meaning |
|---|---|---|
| **N+1** | "one plus N" | one query to fetch N things, then one more query per thing |
| **ORM** | object-relational mapper | library that maps rows to objects and writes SQL |
| **RTT** | round-trip time | time for one request to reach the server and the reply to return |
| **TCP** | Transmission Control Protocol | the connection protocol the database client uses |

**Symbols used in the formulas**

| Symbol | Reads as | Meaning |
|---|---|---|
| $t_{\text{request}}$ | "t request" | the time one request takes, as the application sees it |
| $k$ | "k" | round trips the request makes to the database |
| $\text{RTT}$ | "R-T-T" | round-trip time between application and database, ms |
| $t_{\text{server}}$ | "t server" | time spent executing statements inside the database |
| $t_{\text{client}}$ | "t client" | time spent in the driver, ORM and application code |

**Terms**

| Term | Definition |
|---|---|
| **Lazy loading** | the ORM fetches a related collection the first time code touches it, one query per parent object |
| **Eager loading** | the ORM fetches related collections up front, in one or two queries for all parents |
| **`selectinload`** | SQLAlchemy's eager loading by a second query, `WHERE parent_id IN (…)` |
| **`joinedload`** | SQLAlchemy's eager loading by a `LEFT OUTER JOIN` in the same query |
| **`tc netem`** | a Linux traffic-control module that delays or drops packets; used here to add round-trip time |
| **Implicit transaction** | the ORM session opens a transaction with `BEGIN` before its first statement, one more round trip |

</details>

An N+1 is a loop in application code that issues one query per item: fetch the user's orders, then for each order
fetch its items. Each query is fast and correct. What it costs is round trips, and §2's instrument cannot count those.

### Seen from the server, and from the client

The third run kept the index and changed the history endpoint to fetch all its orders' items in one statement,
`WHERE order_id = ANY($1)`. Figure 3 compares the two views of all three runs.

![Two panels of horizontal stacked bars for three runs: baseline, plus index on product_id, plus index and batched items. Panel (a), server execution time by statement from pg_stat_statements: 46.2 s, 12.9 s and 11.9 s, with the history statements a thin slice in every run. Panel (b), client wall-clock time summed over requests by endpoint: 73.4 s, 40.2 s and 27.5 s; the history endpoint is 22.3 s, 22.5 s and 10.2 s of those.](diagrams/01-measure-fig3.svg)

**Figure 3** — the same 100,000 requests seen from the server (a) and from the clients (b), before and after each of
two changes. "+ index on product_id" adds one index; "+ batched items" also replaces the history endpoint's per-order
item queries with one `= ANY(...)` query. Client time is each request's wall-clock latency, summed (`statements.csv`,
`requests.csv.gz`).

The two panels disagree about what matters:

- **The index** shows up in both: 33 s less on the server and 33 s less at the clients. Server work was the cost.
- **The batching** barely registers on the server, 12.9 to 11.9 s. At the clients the history endpoint's total falls
  by 12.3 s, from 0.75 ms to 0.34 ms per request. The time was never in the database. It was in seven round trips
  per request, each passing through the network stack, the driver and Python, on **localhost**.

In the run with the index and before the batching, the history endpoint's two statements were 17.7% of server time,
and the endpoint was **56%** of the clients' time. In the baseline the gap was wider still: 5% of server time against
30% of client time. A team reading only `pg_stat_statements` would rank it low and leave it.

### Through an ORM, at realistic distances

The N+1 is usually not written by hand. ORMs load related objects **lazily by default**: the first time code touches
`order.items`, one query runs for that order. The loop is invisible in the source; it is a `for` over a list that looks
already loaded. The experiment ran SQLAlchemy 2.1 over the same data: one request loads a user's 10 latest orders and
their 30 or so items, using four strategies, at added round-trip times from 0 (localhost) to 5 ms.

![A line chart of p50 time for one request against added round-trip time from 0 to 5 ms. Lazy loading, the ORM default with 11 statements, rises from 3.7 ms at 0 to 17 ms at 1 ms, 33 ms at 2 ms and 76 ms at 5 ms, a slope of 14.6 round trips. selectinload with 2 statements reaches 18 ms at 5 ms, slope 3.5. joinedload with 1 statement reaches 12 ms, slope 2.3. A hand-written join with 1 statement reaches 11 ms, slope 2.2. A shaded band from 0.5 to 2 ms marks a database in the same cloud region.](diagrams/01-measure-fig4.svg)

**Figure 4** — one ORM request ("a user's 10 latest orders with their items") in four loading strategies, median of
200 requests at each added round-trip time (`nplus1.csv`). The slope of each line is the number of round trips per
request: the statements, plus the `BEGIN` the ORM session sends implicitly, plus about one more from the driver's
automatic statement preparation (see the data README).

The model is a straight line:

$$t_{\text{request}} \approx k \cdot \text{RTT} + t_{\text{server}} + t_{\text{client}}$$

and the measured slopes say $k \approx 14.6$ for lazy loading against 2.2 to 3.5 for the eager strategies. At 1 ms,
a typical distance to a managed database in the same cloud region, lazy loading took **17.3 ms** per request and a
join **2.7 ms**. The database did the same work in both: about 30 index lookups. Two consequences follow:

- **A bigger database server does not help.** $t_{\text{server}}$ is the smallest term. The fix is in the application:
  fewer, larger statements.
- **The cost grows with distance, which is invisible on a laptop.** At localhost, lazy loading costs 3.3 ms more than
  a join; in the same region, 15 ms; across a metro area (5 ms), 65 ms. An N+1 that passes every local test becomes the
  slowest endpoint after deployment.

**What it looks like in `pg_stat_statements`.** After 200 lazy-loading requests (`nplus1-pgss.txt`), the item query
showed 1,917 + 93 calls (the integer-type split of §2 again, through SQLAlchemy this time), 3 rows per call, 0.014 ms
mean, 28 ms total. The fingerprint of an N+1 in the view is:

- a query on a **foreign key with an `=` predicate**, whose `calls` are a near-constant multiple of another query's;
- **few rows per call**;
- **negligible mean and modest total**, so it never ranks first by server time.

Divide its calls by the parent query's calls: here 2,010 / 201 = 10, one per order. A ratio near the page size of the
parent list means a loop.

**Every ORM has the same default and the same fix:**

**Table 6** — how common ORMs load related rows by default, and how each asks for eager loading.

| ORM | Default for a relationship | Eager, separate query | Eager, join | Guard against accidental lazy loads |
|---|---|---|---|---|
| SQLAlchemy (Python) | lazy, one query per parent (`lazy="select"`) | `selectinload()` | `joinedload()` | `lazy="raise"` makes a lazy load an error |
| Django (Python) | lazy | `prefetch_related()` | `select_related()` (for foreign keys) | none built in; count queries in tests |
| Active Record (Ruby on Rails) | lazy | `preload` | `eager_load`; `includes` picks one | `strict_loading` raises on lazy loads (Rails 6.1 and later) |

`joinedload` sent 1 statement and `selectinload` 2, but `joinedload` repeats each order's columns on every item row; with
large parents or several collections at once, a join can multiply rows (a cartesian product of two collections), which
is why SQLAlchemy recommends `selectinload` for collections. Both are far from lazy loading, and the difference between
them is small next to it.

---

## 4. Percentiles: the mean describes no request

<details>
<summary><b>Vocabulary for this section</b> — terms, abbreviations and symbols (click to expand)</summary>

**Abbreviations**

| Short | Stands for | Meaning |
|---|---|---|
| **p50, p90, p99, p99.9** | 50th, 90th, 99th, 99.9th percentile | the latency that 50%, 90%, 99%, 99.9% of requests beat |
| **SLO** | service-level objective | a target such as "p99 under 200 ms over 30 days" |

**Symbols used in the formulas**

| Symbol | Reads as | Meaning |
|---|---|---|
| $\bar{t}$ | "t-bar" | mean latency over all requests |
| $f$ | "f" | fraction of requests that take the slow path (here, power users: 0.02) |
| $t_{\text{fast}}$, $t_{\text{slow}}$ | "t fast", "t slow" | typical latency of the fast and the slow path |
| $n$ | "n" | number of database calls one page makes |

**Terms**

| Term | Definition |
|---|---|
| **Percentile** | the value below which a given share of observations fall; p99 = 1 in 100 requests is slower |
| **Tail latency** | the slow end of the distribution, p99 and beyond |
| **Bimodal distribution** | one with two separate peaks, here ordinary users and power users |
| **Standard deviation** | the root-mean-square distance from the mean; describes a single bell-shaped peak, not two |
| **Coordinated omission** | a load generator that waits for each reply before sending the next request stops sending during a stall, and so under-records the stall |
| **Closed-loop load** | each client sends its next request only after the previous one returns; this experiment's clients |

</details>

The summary endpoint counts all of a user's orders. For an ordinary user that is about six rows; for a power user,
20,000. Figure 5 shows the client-side latency of its 19,439 requests in the run with the index.

![A histogram on log-log axes of summary request latency. Ordinary users, 19,060 requests, form a peak between 0.05 and 0.4 ms. Power users, 379 requests or 2%, form a separate peak between 7 and 21 ms. Dashed lines mark p50 at 0.13 ms, the mean at 0.33 ms, p99 at 8.60 ms and p99.9 at 16.19 ms. The mean falls in the gap to the right of almost all ordinary requests.](diagrams/01-measure-fig5.svg)

**Figure 5** — client-side latency of every summary request in the run with the index (`requests.csv.gz`), split by
whether the user was a power user (20,000 orders) or an ordinary one (about 6).

Each statistic describes a different thing:

- **p50, 0.13 ms**, is what a typical request takes.
- **The mean, 0.33 ms**, is 2.5 times the median and matches **no request**: it falls in the gap between the two peaks.
  It is a weighted sum of the two paths, $\bar{t} = (1 - f) t_{\text{fast}} + f t_{\text{slow}}$, and with $f = 0.02$,
  $t_{\text{fast}} = 0.13$ ms and $t_{\text{slow}} \approx 10$ ms it is pulled up by the 2%.
- **p99, 8.6 ms**, is set entirely by the power users. One request in a hundred takes 66 times the median.

**`pg_stat_statements` cannot show this.** It reported the summary query as mean 0.22 ms, standard deviation 1.45 ms,
maximum 20 ms. A standard deviation six times the mean is a hint that the distribution is not one peak, but it cannot
tell you that 98% of calls are under 0.4 ms and 2% are near 10 ms, or which parameter values are the slow ones.
For that you need a histogram from the client or a tracing system, or `auto_explain` to log the slow executions with
their parameters (§5).

**Which statistic to use for what.** The two kinds answer different questions, and both are needed:

- **Totals and means are for capacity.** Server time is additive: §2's ranking is a sum, and the mean is that sum
  divided by calls. To decide what costs the machine the most, use totals.
- **Percentiles are for experience.** Users meet individual requests, and the slow ones are what they remember. An SLO
  is written as a percentile for this reason.

**Three ways percentiles get misused** (canonical; sourced, not measured here):

1. **Averaging percentiles.** The mean of the p99s of five servers, or of sixty one-minute windows, is not the p99 of
   anything. Percentiles of a combined population must be computed from the combined data, which is why monitoring
   systems keep histograms (HdrHistogram, Prometheus histograms) rather than precomputed percentiles.
2. **Ignoring fan-out.** A page that makes $n$ independent calls, each with a 1% chance of being slow, is slow with
   probability $1 - 0.99^{n}$: 18% for $n = 20$. Ch3 §4 §5 measured the same effect for a query that waits for many
   shards; Dean and Barroso's *The tail at scale* is the standard reference.
3. **Coordinated omission.** A closed-loop load generator, like this section's, waits for each reply before sending
   the next request. When the server stalls, it stops sending, so the stall is recorded once instead of once per request
   that would have arrived during it. The wrk2 documentation shows a 99th percentile understated by a factor of about
   200 this way. Tools that send at a fixed rate, and measure from when each request *should* have been sent, avoid it.
   This section's percentiles share the flaw; they are fine for comparing runs with each other, not as absolute
   promises.

---

## 5. `EXPLAIN (ANALYZE, BUFFERS)` read for cost, and `auto_explain`

<details>
<summary><b>Vocabulary for this section</b> — terms and abbreviations (click to expand)</summary>

**Abbreviations**

| Short | Stands for | Meaning |
|---|---|---|
| **I/O** | input/output | reading pages from the operating system or the disk |
| **OS** | operating system | here, Linux and its page cache |
| **SSD** | solid-state drive | the laptop's disk |
| **JIT** | just-in-time compilation | PostgreSQL compiling expressions for expensive queries; it appears in plans above a cost threshold |
| **ns** | nanosecond | one billionth of a second |

**Terms**

| Term | Definition |
|---|---|
| **`BUFFERS`** | the `EXPLAIN` option that reports pages touched per node; included automatically with `ANALYZE` from PostgreSQL 18 |
| **shared hit** | a page found in shared buffers |
| **shared read** | a page PostgreSQL had to request from the OS, which may still serve it from its page cache without touching the disk |
| **Page cache** | the OS's cache of file contents in otherwise unused memory |
| **`track_io_timing`** | a setting that times every page read; adds `I/O Timings` lines to plans and read-time columns to statistics views |
| **Ring buffer** | a small, reused set of shared buffers that a large sequential scan reads through, so that it cannot evict the rest of the cache |
| **`TIMING OFF`** | an `EXPLAIN ANALYZE` option that counts rows per node but does not time each node |
| **`auto_explain`** | an extension that logs the plan of every statement slower than a threshold, as it ran |
| **Generic plan** | a plan for a prepared statement built without looking at the parameter values; custom plans use them |
| **Cold / os-warm / warm** | this section's three cache states: nothing cached; pages in the OS page cache only; pages in shared buffers |

</details>

Ch1 §3 taught how to read a plan's shape: which operators, which estimates were wrong. When the question is cost,
read the same output for three other things: **pages touched**, **where they came from**, and **how much of the time
was I/O**.

### Pages touched, and where they came from

`BUFFERS` reports, per plan node, how many 8 KB pages were found in shared buffers (`hit`) and how many had to be
requested from the operating system (`read`). With `track_io_timing = on`, `I/O Timings` adds how long those reads took.
Pages touched are the most stable cost measure a plan offers: they do not change with load or caching, only with the
plan and the data.

But `read` does not mean "read from disk". PostgreSQL reads through the operating system, which keeps its own page
cache. The experiment ran two queries in three cache states (`explain_cache.py`):

![Two panels of horizontal bars, execution time split into I/O read time in red and everything else in blue, median of 5 runs, for three cache states: warm, os-warm and cold. Panel (a), summary for one power user, 20,000 rows on 7,312 scattered pages: warm 10 ms with hit 7,394 and read 0; os-warm 17 ms with hit 3 and read 7,391, about 6 ms of it I/O; cold 38 ms with hit 3 and read 7,391, about 25 ms of it I/O. Panel (b), sum over all of order_items, a sequential scan of 41,148 pages: warm 182 ms with hit 1,728 and read 39,420; os-warm 184 ms with read 41,148; cold 238 ms with read 41,148, about 50 ms of it I/O.](diagrams/01-measure-fig6.svg)

**Figure 6** — the same two queries in three cache states (`explain-cache.csv`). **Warm**: every page already in
shared buffers. **Os-warm**: PostgreSQL restarted, so shared buffers are empty, but the files are still in the
laptop's OS page cache. **Cold**: PostgreSQL restarted and the OS page cache dropped, so pages come from the SSD.
`hit` and `read` are the plan's `Buffers: shared` counts; the red part is `I/O Timings: shared read`.

Three readings:

1. **The same `read=7,391` cost 6 ms or 25 ms.** In the os-warm and cold states the plan's buffer counts are
   identical; only `I/O Timings` tells a page-cache copy from an SSD read. Without `track_io_timing`, the plan cannot
   tell you which one you had.
2. **Scattered pages suffer most from a cold cache.** The power-user summary visits 7,312 heap pages scattered across
   the table: cold, it took 4 times as long as warm. The sequential scan took 1.3 times as long, because sequential
   reads are prefetched and arrive in large batches.
3. **A "warm" large scan still reads.** Run after run, the scan of `order_items` reported about 39,000 of its 41,148
   pages as `read`. A sequential scan of a table larger than a quarter of `shared_buffers` (here 321 MB against 1 GB)
   reads through a small **ring buffer** that it reuses, so that one big scan cannot evict everyone else's pages. Its
   pages never stay in shared buffers; on a well-sized server they come from the OS page cache, which is why it was no
   slower than os-warm. Seeing `read` on a big scan does not mean the cache is too small.

The practical rule: **compare buffers between plans, and read time only alongside the buffers and the cache state.** A
plan captured right after a restart or a deploy will show more `read` and more time than the same plan an hour later,
and a fix "measured" across a restart may be measuring the cache.

### The observer effect of `EXPLAIN ANALYZE`

`EXPLAIN ANALYZE` times every node by reading the clock as rows pass through it. On this laptop a clock read costs
13 ns (`pg_test_timing`), and a query that pushes millions of rows through several nodes reads the clock millions of
times. The experiment timed three queries three ways, with parallel query off:

**Table 7** — the cost of per-node timing, median of 7 runs (`observer.csv`).

| Query | Plain execution | `EXPLAIN (ANALYZE, TIMING OFF)` | `EXPLAIN ANALYZE` | Added by timing |
|---|---|---|---|---|
| sum over 3 million rows (sequential scan, aggregate) | 123 ms | 123 ms | 182 ms | **+48%** |
| join of 200,000 orders to 1 million items (hash join) | 207 ms | 206 ms | 235 ms | +14% |
| sort 1 million orders | 373 ms | 372 ms | 416 ms | +12% |

The overhead is per row, so it is largest where each row costs little: a scan feeding an aggregate. `TIMING OFF` still
counts rows and buffers per node and costs nothing measurable here. Two consequences:

- **The total in `Execution Time` is inflated**, by up to half here, and more on machines with slow clocks (some
  virtual machines read the clock far more slowly than 13 ns; `pg_test_timing` tells you which you have).
- **The per-node split is skewed toward cheap nodes with many rows.** Use per-node times to find the expensive
  operator, but confirm a speed-up by timing the plain query.

Figure 6's times came from `EXPLAIN ANALYZE` with timing on, so they include this overhead: the warm scan's 182 ms is
123 ms without it. The comparisons between cache states stand; the absolute numbers carry the observer's share.

### `auto_explain`: the plan as it ran in production

`EXPLAIN` shows the plan for the values you type. Production runs other values, at other times, sometimes with a
different plan. `auto_explain` logs the plan of every execution slower than `auto_explain.log_min_duration`, as it
actually ran. The experiment set the threshold to 5 ms and ran the summary query for 200 ordinary users and 2 power
users (`autoexplain-out.txt`). Two entries were logged, both power users. The second:

```
LOG:  duration: 7.090 ms  plan:
	Query Text: SELECT count(*), coalesce(sum(total), 0) FROM orders WHERE user_id = $1
	Query Parameters: $1 = '3'
	Aggregate  (cost=125.23..125.24 rows=1 width=40) (actual rows=1.00 loops=1)
	  Buffers: shared hit=7391
	  ->  Bitmap Heap Scan on orders  (cost=4.67..125.08 rows=31 width=6) (actual rows=20000.00 loops=1)
	        Recheck Cond: (user_id = $1)
	        Heap Blocks: exact=7312
	        ->  Bitmap Index Scan on orders_user_created  (cost=0.00..4.66 rows=31 width=0) (actual rows=20000.00 loops=1)
	              Index Cond: (user_id = $1)
```

It answers what neither `pg_stat_statements` nor a hand-run `EXPLAIN` could:

- **Which parameter was slow.** `Query Parameters: $1 = '3'`: user 3 is a power user.
- **Which plan actually ran.** The condition reads `user_id = $1`, not `user_id = '3'`, and the estimate is **31 rows
  against 20,000 actual**. This is a **generic plan**. The driver had prepared the statement on the server after five
  executions, and PostgreSQL, after five custom plans for a prepared statement, switches to one plan built without the
  parameter value if its estimated cost is not much higher (the `PREPARE` documentation gives the rule). The generic
  plan estimates "an average user", about 31 orders. Here the plan shape happened to be the same, so it cost nothing;
  when the shape depends on the value (an index scan for a rare value, a sequential scan for a common one), this is how
  a query becomes slow in production and fast when you paste it into `psql` with the literal value.

Settings worth knowing: `log_analyze` (actual rows and times; on here), `log_buffers`, `log_timing` (off here, which is
why the entries show rows but no times, avoiding the overhead in Table 7), `log_nested_statements`, and `sample_rate`
(log a fraction of sessions, to bound the cost on a busy server). `auto_explain` can be loaded for one session with
`LOAD 'auto_explain'`, which is a safe way to try it.

---

## 6. Wait events: what the sessions are waiting for

<details>
<summary><b>Vocabulary for this section</b> — terms and abbreviations (click to expand)</summary>

**Abbreviations**

| Short | Stands for | Meaning |
|---|---|---|
| **WAL** | write-ahead log | the change log flushed to disk at commit (Ch2 §1) |
| **LWLock** | lightweight lock | PostgreSQL's short internal locks protecting shared-memory structures |
| **CPU** | central processing unit | a session with no wait event is running (or ready to run) on a CPU |
| **IPC** | inter-process communication | the wait-event class for waiting on another PostgreSQL process, such as a parallel worker or a replica's confirmation |
| **ASH** | active session history | the practice of sampling active sessions' wait states and keeping the samples |

**Terms**

| Term | Definition |
|---|---|
| **`pg_stat_activity`** | a view with one row per server process: its state, current query and current wait event |
| **`wait_event_type`, `wait_event`** | the class and name of what a session is waiting for; both empty means it is not waiting |
| **`Lock:transactionid`** | waiting for another transaction to end, because that transaction holds a row this one wants (Ch2 §3) |
| **`Lock:tuple`** | waiting in the queue for a row lock behind other waiters |
| **`LWLock:WALWrite`** | waiting while another session writes and flushes the WAL; with many committers, this is group commit (Ch2 §1) |
| **`IO:WalSync`** | flushing the WAL to disk with `fsync` or similar |
| **`Client:ClientRead`** | the server is waiting for the client to send something |
| **Sampling** | reading the view repeatedly and counting; each sample is a snapshot, the counts estimate shares of time |

</details>

`pg_stat_statements` says how much time a query used; it does not say whether that time was computing or waiting, or
for what. `pg_stat_activity` does, for each session at the moment you look. Read once, it is a snapshot; read every
10 ms and counted, it becomes a profile of where active sessions spend their time. This is the idea behind Oracle's
active session history (ASH), the `pg_wait_sampling` extension, and the database dashboards of managed cloud
services.

Ch2 §3 §8 used `pg_stat_activity` to find who blocks whom. Here it is sampled. Sixteen sessions ran one of four
workloads for 10 seconds while a seventeenth sampled every 10 ms (`waits.py`):

![Four horizontal 100% stacked bars of sampled active-session time by wait event, with throughput at the right. Hot row, 16 sessions updating row 1: 70% Lock transactionid, 22% Lock tuple, 6% IO WalSync, 643 statements per second. Spread, random rows with synchronous_commit on: 86% LWLock WALWrite, 7% IO WalSync, 5% no wait event, 20,730 statements per second. Spread with synchronous_commit off: 44% no wait event, 54% Client ClientRead, 98,523 statements per second. Reads, one user by primary key: 29% no wait event, 71% Client ClientRead, 110,872 statements per second.](diagrams/01-measure-fig7.svg)

**Figure 7** — the share of sampled active-session time in each wait event, for four workloads of 16 sessions each
(`waits-scenarios.csv`). "No wait event" means running on a CPU; `Client:ClientRead` means the server was waiting for
the client. Throughput is statements per second across all 16 sessions.

The four profiles point at four different fixes:

- **Hot row: locks.** Every session updates the same row, so only one can hold it; the others wait for its transaction
  to end (`Lock:transactionid`) or queue behind other waiters (`Lock:tuple`). 92% of the time is lock waits, and
  throughput is 643 per second: one transaction at a time, each holding the row until its commit is flushed. No index, cache or bigger machine helps. The fix is
  to stop sharing the row: shard the counter into several rows and sum them, or accumulate in memory and write in
  batches (Ch2 §4 measured hot rows under its concurrency patterns).
- **Spread rows, synchronous commit: the WAL flush.** The rows no longer collide, and throughput is 32 times higher,
  but 93% of the time is waiting for the log to reach disk: `LWLock:WALWrite` is a session waiting while another flushes
  the WAL that includes its commit, which is Ch2 §1's group commit at work. The fix is fewer commits (batching several
  changes per transaction), a faster log device, or, if losing the last fraction of a second of commits on a crash is
  acceptable, `synchronous_commit = off` for those transactions.
- **Spread rows, no flush wait: the client.** With `synchronous_commit = off`, throughput rose to 98,523 per second and
  the flush waits vanished. What is left is CPU and `Client:ClientRead`: the server is waiting for the 16 Python
  processes to send their next statement. **The database is no longer the bottleneck**, and tuning it further is tuning
  the wrong layer.
- **Reads: the client again.** Primary-key reads from memory are the same picture: 29% CPU, 71% waiting for clients.

Three cautions about reading samples:

- **Sampling sees what is common, not what is rare.** A 10 ms sampler gives good shares for steady load and can miss a
  1 ms stall entirely. It complements `pg_stat_statements`; it does not replace it.
- **"No wait event" is not always the CPU.** It also covers waits PostgreSQL does not instrument, and a process that is
  ready to run but waiting for a CPU core looks the same. On a saturated machine, check the operating system's CPU and
  run-queue figures too.
- **Wait events are per session, at an instant.** They tell you what the sessions were doing, not how the time is
  spread across query shapes; to join them, sample `query_id` along with the wait (PostgreSQL 14 and later expose it in
  `pg_stat_activity` when `compute_query_id` is on).

**Table 8** — common wait events, what they mean, and what usually fixes them.

| Wait event | The session is waiting for | Usual cause | Usual fix |
|---|---|---|---|
| no wait event | nothing: running on a CPU | real work: scans, joins, sorts, expression evaluation | less work per query: an index, a better plan (Ch1 §3, Ch4 §2) |
| `Lock:transactionid`, `Lock:tuple` | another transaction's row lock | many writers on the same rows | remove the shared row, shorten transactions (Ch2 §3, Ch2 §4) |
| `Lock:relation` | a table-level lock | a schema change (data definition language, DDL) such as `ALTER TABLE` queued behind or ahead of queries | `lock_timeout` on migrations, run them off-peak (Ch2 §3 §4) |
| `LWLock:WALWrite`, `IO:WalSync` | the log to reach disk | one commit per small change | batch commits, faster log storage, `synchronous_commit` per transaction |
| `IO:DataFileRead` | a data page from the OS or disk | working set larger than memory, cold cache, missing index causing scans | an index, more memory, fewer pages per query |
| `IO:BuffileRead`, `IO:BuffileWrite` | temporary files | sorts or hashes larger than `work_mem` | check whether it matters first (Ch1 §3 §3 found it did not), then `work_mem` |
| `Client:ClientRead` | the client to send the next request | idle-in-transaction sessions, slow application code, round trips | look at the application, not the database |
| `IPC:SyncRep` | a synchronous replica to confirm the commit | a distant or slow replica | Ch3 §4 §2 |

---

## 7. Choosing an instrument

<details>
<summary><b>Vocabulary for this section</b> — terms and abbreviations (click to expand)</summary>

**Abbreviations**

| Short | Stands for | Meaning |
|---|---|---|
| **APM** | application performance monitoring | tools that time requests and their database calls from inside the application |
| **ORM** | object-relational mapper | library that writes SQL from objects |

**Terms**

| Term | Definition |
|---|---|
| **Tracing** | recording each request as a tree of timed spans (handler, each database call), so the database time can be seen inside the request |
| **Snapshot diff** | two readings of cumulative counters, subtracted, to get the activity between them |

</details>

**Table 9** — which instrument answers which question.

| Question | Instrument | From this section |
|---|---|---|
| What costs the server the most? | `pg_stat_statements`, sorted by `total_exec_time`, over a snapshot diff | Figure 2 (a) |
| Is it a missing index? | the same view: buffers per call against rows per call; then `EXPLAIN (ANALYZE, BUFFERS)` | Table 3 |
| Which requests are slow for users? | client-side histograms or tracing, by endpoint; percentiles, not means | Figures 3 (b), 5 |
| Is the application making too many calls? | statements per request from tracing or an ORM query counter; in the view, `calls` ratios between parent and child queries | Figures 3, 4 |
| Why is this one query slow? | `EXPLAIN (ANALYZE, BUFFERS)` with `track_io_timing`; `TIMING OFF` for the total | Figure 6, Table 7 |
| Why is it slow in production and fast when I try it? | `auto_explain` with parameters logged | §5 |
| Is the database computing or waiting, and for what? | sampled wait events from `pg_stat_activity` | Figure 7 |
| Is the database the bottleneck at all? | wait events (`Client:ClientRead` high) and client time against server time | Figures 3, 7 |

**A minimal setup for any PostgreSQL you run**, all documented, none expensive: `pg_stat_statements` loaded and
`compute_query_id` on; `track_io_timing = on` (check the clock cost with `pg_test_timing` first);
`log_min_duration_statement` at a level the log can afford (hundreds of milliseconds to a second); `auto_explain` with
a similar threshold and `log_timing = off`; and something that samples `pg_stat_activity` and keeps the samples.
Managed services expose the same data through their consoles. On the application side: per-endpoint latency
histograms and a count of database statements per request.

**Public lessons in the same direction:**

- **Knuth, 1974.** The famous line "premature optimization is the root of all evil" comes with its context: "We should
  forget about small efficiencies, say about 97% of the time … Yet we should not pass up our opportunities in that
  critical 3%." He follows it with the point of this section: programmers' intuitions about where the time goes are
  usually wrong, so measure.
- **Brendan Gregg's USE method** (utilization, saturation, errors) is the same discipline for whole systems: check every
  resource for the three before forming a theory. Wait-event sampling is its database-session form.
- **Dean and Barroso, *The tail at scale* (2013).** Why the 99th percentile, not the mean, decides a large service's
  latency, and why fan-out makes it worse (§4).

---

## 8. Failure modes — the measurement checklist

<details>
<summary><b>Vocabulary for this section</b> — terms (click to expand)</summary>

**Terms**

| Term | Definition |
|---|---|
| **Tuning the wrong layer** | changing the database when the time is in the network or the application, or the reverse |
| **Regression** | a change that makes something slower |
| **Generic plan** | a plan for a prepared statement built without the parameter values (§5) |

</details>

1. **Fixing the slowest query instead of the most expensive.** The two-second report was 13.5% of server time; the
   66 ms lookup was 69.7% (Figure 2). *Check:* sort by `total_exec_time`, not mean. *Fix:* work from the top of the
   total ranking down.
2. **Trusting the slow-query log as the workload.** It logged the report every time and the top contributor one time in
   ten, and never the N+1 (Table 4). *Fix:* use it to catch individual outliers; rank with `pg_stat_statements`.
3. **Optimizing the database for an application problem.** The N+1 was 3.7% of server time and 30% of request time
   (Figure 3); a bigger server would not have touched it. *Check:* compare client time per endpoint with server time
   per query. *Fix:* batch the statements; turn on your ORM's lazy-load guard (Table 6).
4. **Testing N+1 code on localhost.** 3.3 ms of extra latency on a laptop became 15 ms at 1 ms round-trip time and
   65 ms at 5 ms (Figure 4). *Fix:* count statements per request in tests and fail above a bound; test against a
   database at production distance.
5. **Reporting means for latency.** Mean 0.33 ms against p50 0.13 ms and p99 8.6 ms (Figure 5); `pg_stat_statements`
   has only mean and standard deviation. *Fix:* histograms per endpoint; percentiles from combined data, never averaged.
6. **Same text, several entries.** psycopg 3 sent one query's parameter as three integer types, giving three rows
   (Table 5), and the split happened to separate power users from others. *Check:* duplicate texts in the view. *Fix:*
   send one type (`Int8`), or aggregate by query text when reading.
7. **Counters read without a baseline.** `pg_stat_statements` accumulates since its last reset, which may be months.
   *Fix:* diff two snapshots over the window you care about.
8. **A plan's time read without its cache state.** The same plan with the same `read` count took 17 ms or 38 ms
   (Figure 6). *Fix:* compare buffers; note whether the plan followed a restart; turn on `track_io_timing`.
9. **Believing `read` means disk, or that a large scan's `read` means the cache is too small.** A sequential scan
   larger than a quarter of `shared_buffers` uses a ring buffer and always reports `read` (§5). *Check:* `I/O Timings`.
10. **`EXPLAIN ANALYZE` totals taken as the query's speed.** Per-node timing added 48% to a scan (Table 7). *Fix:*
    `TIMING OFF` or time the plain statement; run `pg_test_timing` on a new machine type.
11. **A hand-run `EXPLAIN` with a literal, for a prepared statement.** Production may run a generic plan (31 rows
    estimated, 20,000 actual, §5). *Fix:* `auto_explain` to see the real plan; `plan_cache_mode = force_custom_plan` for
    statements whose best plan depends on the value.
12. **Two changes at once, or a change measured against a different day.** The run-to-run spread on this laptop was
    up to about 15% for the same work (the report's mean moved between 1.8 and 2.1 s). *Fix:* one change per measurement, the same load, and several runs.
13. **A load test that cannot see stalls.** Closed-loop clients under-record exactly the slow periods (§4). *Fix:* a
    fixed-rate load generator that measures from the intended send time.

---

## 9. Check your understanding

1. Using $T_{q} = n_{q} \cdot \bar{t}_{q}$ and Figure 2, explain why the report ranks first by mean but second by
   total, and why product sales ranks second by mean but first by total.
2. Table 3 shows product sales touching 41,148 buffers per call to return 1 row. What does that ratio tell you before
   you look at any plan, and what would the ratio be after a suitable index?
3. Why did the slow-query log at 100 ms record only 48 of product sales' 490 executions, and what would happen if you
   lowered the threshold to 1 ms on a busy server?
4. `pg_stat_statements` shows the same query text in two rows, one with mean 0.71 ms and one with 0.024 ms. Give two
   possible explanations from §2, and say how you would tell which applies.
5. In Figure 3, batching the history endpoint saved 1 s of server time and 12.3 s of the endpoint's client time. Where did the other
   11.3 s go, and why could `pg_stat_statements` not show it?
6. Using Figure 4's slopes, estimate the latency of one lazy-loading request and one `joinedload` request when the
   database is 3 ms away. Which term of $t_{\text{request}}$ dominates each?
7. How would you spot an N+1 in `pg_stat_statements` without reading the application's code?
8. For Figure 5's summary endpoint, why is the mean 2.5 times the median, and why does the standard deviation (1.45 ms)
   not describe the shape? What would show the shape?
9. A dashboard averages the p99 latency of six application servers and reports 40 ms. Why is that not the fleet's p99,
   and what should it compute instead?
10. In Figure 6, the os-warm and cold runs of the summary query both show `read=7,391`. How do you tell them apart in
    the plan, and why did the cold state hurt the summary more than the sequential scan?
11. A colleague sees `Buffers: shared read=39,420` on a sequential scan that runs every minute and proposes doubling
    `shared_buffers`. What is happening, and what would you check first?
12. Table 7: why did per-node timing add 48% to the scan but only 12% to the sort, and what should you use to confirm
    that a change made a query faster?
13. The `auto_explain` entry in §5 shows `rows=31` estimated and 20,000 actual, with the condition `user_id = $1`. What
    kind of plan is this, how did it come about, and when would it cause real harm?
14. Figure 7's hot-row workload spent 92% of its time on lock waits. Why would a faster disk, more CPU or an index not
    help, and what would?
15. A team's wait-event dashboard shows mostly `Client:ClientRead` and the CPU idle, while users complain about
    latency. What does that suggest, and where would you look next?

<details>
<summary>Answers</summary>

1. **Total is mean times calls.** The report has the largest mean (2,087 ms) but only 3 calls, so its total is 6.3 s;
   product sales has a smaller mean (65.8 ms) but 490 calls, so 32.3 s. Ranking by mean finds what feels slow; ranking
   by total finds what the server actually spent, and only that tells you how much fixing a query can save (§2,
   Figure 2).
2. **It is reading the whole table to return one row**, so either an index is missing or the predicate cannot use one
   (Ch1 §3 §6a, sargability). A B-tree lookup touches a handful of pages; after `CREATE INDEX ON order_items
   (product_id)` the measured figure fell to 300 pages per call, which is the index descent plus about 300 heap pages
   for the roughly 300 matching items scattered across the table (§2, Table 3).
3. **Most executions took 40 to 100 ms; only those slowed by contention crossed 100 ms.** The log is a threshold on
   single executions, so a query that is usually just under it is mostly invisible however much total time it uses.
   At 1 ms on a busy server the log would record a large fraction of all statements: heavy I/O for the log, a large
   volume to search, and still no totals per shape. That is the job of `pg_stat_statements` (§2, Table 4).
4. **Different parameter types, or a different `search_path` or table alias.** With psycopg 3, integers below 32,768
   go as `smallint` and larger ones as `integer` or `bigint`, and each type makes its own entry; this split the summary
   query in the first run, and the split happened to separate the power users (ids 1 to 20) from most others. Check by
   running the query with a small and a large value and watching which row's `calls` increases, or by sending all
   values as one type and seeing the rows merge. A `search_path` difference would show up as different users or
   schemas (§2, Table 5).
5. **In round trips.** Each of the seven statements per request went through the client's driver and Python code, the
   socket and the network stack, and back. That time is spent outside query execution, and `pg_stat_statements`
   measures only execution inside the server. One statement instead of seven removed six round trips per request
   (§3, Figure 3).
6. **Lazy: about 14.6 × 3 + 3.7 ≈ 48 ms; `joinedload`: about 2.3 × 3 + 0.8 ≈ 8 ms**, using each strategy's measured
   slope and its latency at 0 ms. For lazy loading the $k \cdot \text{RTT}$ term (about 44 ms) dominates completely.
   For the join it is still the largest term (about 7 ms) against roughly 1 ms of server and client work: at any
   realistic distance, round trips decide (§3, Figure 4).
7. **Look for a query on a foreign key with `= $1`, few rows per call, tiny mean, and `calls` that are a steady
   multiple of another query's calls.** Here the item query ran about 10 times per call of the orders query, one per
   order in the list. A ratio near the size of the parent list is the loop's signature (§3).
8. **Because the distribution has two separate peaks.** 98% of requests take about 0.13 ms and 2% take about 10 ms;
   the mean, $0.98 \times 0.13 + 0.02 \times 10 \approx 0.33$ ms, sits between them where no request falls. A standard
   deviation describes the spread around one peak, so it cannot say "two groups, one 80 times slower". A histogram
   (Figure 5) or a set of percentiles shows it, and `auto_explain` or tracing shows which parameters are slow (§4).
9. **Percentiles do not average.** The p99 of the fleet is the value 99% of all requests beat, and depends on how many
   requests each server handled and how its tail is shaped; one server with a bad tail can make the fleet's p99 much
   worse than the average of p99s suggests, or the reverse. Keep histograms per server and merge them (sum bucket counts),
   then read the p99 from the merged histogram (§4).
10. **`I/O Timings: shared read`**: about 6 ms when the pages came from the OS page cache, about 25 ms from the SSD.
    The buffer counts are the same because both are reads from PostgreSQL's point of view. The summary visits 7,312
    pages scattered over the table, each a separate small read; the sequential scan reads consecutive pages that the
    system prefetches in large batches, so the cold penalty was 4 times against 1.3 times (§5, Figure 6).
11. **The table is larger than a quarter of `shared_buffers`, so the scan uses a ring buffer and its pages never stay
    in shared buffers**; `read` here means "from the OS page cache", which `I/O Timings` would show as a few
    milliseconds. Doubling `shared_buffers` changes nothing unless it brings the threshold above the table size. Check
    `I/O Timings` and the table size against `shared_buffers / 4` first, and ask why a query scans the whole table
    every minute at all (§5).
12. **The overhead is per row per node**, and the scan pushes 3 million cheap rows through two nodes, while the sort's
    time is dominated by comparing and moving rows, which per-node timing does not slow. To confirm a speed-up, time the
    plain statement (or use `TIMING OFF`) several times before and after (§5, Table 7).
13. **A generic plan for a prepared statement.** The driver prepared the statement after five executions; after five
    custom plans PostgreSQL built a plan without the value and kept it because its estimated cost was close. It
    estimates an average user (31 orders), not this user (20,000). It causes harm when the best plan depends on the
    value: for example, an index scan chosen for a rare value applied to a value that matches half the table. Fixes
    are `plan_cache_mode = force_custom_plan` for that statement or session, or a query that handles the heavy values
    separately (§5).
14. **Because the sessions are not using any of those resources; they are queued for one row.** Only one transaction
    can update the row at a time, so throughput is set by how quickly each one commits and releases it. Remove the
    contention: spread the counter over several rows and sum them on read, or aggregate updates in the application and
    write them in batches (§6, Figure 7).
15. **The database is mostly waiting for the application**, so the latency is probably in the application or between
    it and the database: round trips (an N+1), slow code between statements, sessions left idle inside open
    transactions, or a saturated application tier. Look next at client-side timing or tracing per request and at the
    number of statements per request (§3, §6).

</details>

---

## 10. Optional: get your hands dirty (60 min)

Everything runs in Docker on one machine. It uses the `dist-pg18` image from Ch3 §4 (PostgreSQL 18 plus `iproute2`):

```bash
python -m venv .venv && .venv/bin/pip install "psycopg[binary]" sqlalchemy numpy matplotlib
cd diagrams/01-measure-data
docker build -t dist-pg18 -f ../../../03-nosql/diagrams/04-dist-data/Dockerfile.pg .   # if not built yet
../../.venv/bin/python common.py        # start eff-pg on port 55601 and load the shop, about 1 minute
../../.venv/bin/python workload.py      # §2-§4, about 1 minute
../../.venv/bin/python nplus1.py        # §3, about 3 minutes
```

Connect with `psql "host=127.0.0.1 port=55601 user=postgres password=pg dbname=shop"`.

**1. Your own ranking.** Reset with `SELECT pg_stat_statements_reset();`, run `workload.py`'s baseline, and write the
query that produces Table 3 yourself: `total_exec_time`, `calls`, `rows / calls`,
`(shared_blks_hit + shared_blks_read) / calls`, and each query's share of the total. Which column would you put on a
dashboard?

**2. Find the plan that ran.** In `psql`, `LOAD 'auto_explain'; SET auto_explain.log_min_duration = 0;
SET auto_explain.log_analyze = on;` then `PREPARE s(bigint) AS SELECT count(*) FROM orders WHERE user_id = $1;` and
`EXECUTE s(50000);` six times, then `EXECUTE s(3);`. Read `docker logs eff-pg`: at which execution does `$1` appear in
the condition? Repeat after `SET plan_cache_mode = force_custom_plan;`.

**3. The cost of a round trip.** With `common.set_rtt(1)` from a Python shell, time 100 executions of
`SELECT 1` one by one, then 100 rows in one `SELECT generate_series(1, 100)`. Then try psycopg's pipeline mode
(`with conn.pipeline():`) for the 100 single statements. How many round trips does each take?

**4. Sample your own waits.** Start `pgbench -i -s 10` inside the container and `pgbench -c 16 -T 30` against it, and
sample `SELECT wait_event_type, wait_event, count(*) FROM pg_stat_activity WHERE state = 'active' GROUP BY 1, 2` every
second. Then rerun with `-c 16 -T 30 -N` (skipping the updates of the shared branch table). What changed, and why?

**5. Cold and warm.** Run `EXPLAIN (ANALYZE, BUFFERS) SELECT count(*), sum(total) FROM orders WHERE user_id = 7;`
twice, then `docker restart eff-pg` and run it again. Then compare with `SET track_io_timing = off;`: what can you no
longer tell?

When you are done: `docker rm -f eff-pg`.

---

## Key terms (English · 大陆 简体 · 台灣 繁體)

| English | 大陆 (简体) | 台灣 (繁體) | Note |
|---|---|---|---|
| Performance tuning | 性能调优 | 效能調校 | ⚠ 性能 ↔ **效能**; 调优 ↔ **調校** |
| Profiling | 性能剖析 | 效能分析 | ⚠ |
| Bottleneck | 瓶颈 | 瓶頸 | |
| Query plan / execution plan | 查询计划 / 执行计划 | 查詢計畫 / 執行計畫 | ⚠ 计划 ↔ **計畫** |
| Slow query log | 慢查询日志 | 慢查詢日誌 / 慢查詢記錄 | ⚠ 日志 ↔ **日誌** |
| Query normalization | 查询规范化 | 查詢正規化 | ⚠ 规范化 ↔ **正規化** |
| Prepared statement | 预处理语句 | 預備陳述式 | ⚠ |
| Generic plan | 通用计划 | 通用計畫 | |
| Object-relational mapping (ORM) | 对象关系映射 | 物件關聯對映 | ⚠ 对象 ↔ **物件** |
| Lazy loading / eager loading | 延迟加载 / 预加载 | 延遲載入 / 預先載入 | ⚠ 加载 ↔ **載入** |
| Round trip | 往返 | 往返 | |
| Latency | 延迟 | 延遲 | |
| Throughput | 吞吐量 | 吞吐量 / 處理量 | |
| Percentile | 百分位数 | 百分位數 | |
| Median / mean | 中位数 / 平均值 | 中位數 / 平均值 | |
| Tail latency | 尾延迟 | 尾端延遲 | ⚠ |
| Cache | 缓存 | 快取 | ⚠ 缓存 ↔ **快取** |
| Buffer | 缓冲区 | 緩衝區 | |
| Page cache | 页缓存 | 頁面快取 | ⚠ |
| Sequential scan | 顺序扫描 | 循序掃描 | ⚠ 顺序 ↔ **循序** |
| Observer effect | 观察者效应 | 觀察者效應 | |
| Wait event | 等待事件 | 等待事件 | |
| Lock contention | 锁争用 | 鎖定競爭 | ⚠ |
| Sampling | 采样 | 取樣 | ⚠ 采样 ↔ **取樣** |
| Statistics (of a table) | 统计信息 | 統計資訊 | ⚠ 信息 ↔ **資訊** |

---

## References

- PostgreSQL 18 documentation — *pg_stat_statements* — <https://www.postgresql.org/docs/18/pgstatstatements.html> ·
  *auto_explain* — <https://www.postgresql.org/docs/18/auto-explain.html> · *Using EXPLAIN* —
  <https://www.postgresql.org/docs/18/using-explain.html> · *EXPLAIN* — <https://www.postgresql.org/docs/18/sql-explain.html>
  · *The cumulative statistics system* (`pg_stat_activity`, wait events) —
  <https://www.postgresql.org/docs/18/monitoring-stats.html> · *Run-time statistics* (`track_io_timing`) —
  <https://www.postgresql.org/docs/18/runtime-config-statistics.html> · *pg_test_timing* —
  <https://www.postgresql.org/docs/18/pgtesttiming.html> · *PREPARE* (custom against generic plans) —
  <https://www.postgresql.org/docs/18/sql-prepare.html> · *Release 18* (constant lists in query identifiers) —
  <https://www.postgresql.org/docs/18/release-18.html>
- PostgreSQL source — *Buffer manager README* (ring buffers for bulk reads) —
  <https://github.com/postgres/postgres/blob/master/src/backend/storage/buffer/README> · `heapam.c` (the scan uses the
  ring when the table exceeds `NBuffers / 4`) — <https://github.com/postgres/postgres/blob/master/src/backend/access/heap/heapam.c>
- psycopg 3 documentation — *Adapting basic Python types* (int sent as the smallest type that fits) —
  <https://www.psycopg.org/psycopg3/docs/basic/adapt.html> · *Prepared statements* —
  <https://www.psycopg.org/psycopg3/docs/advanced/prepare.html>
- SQLAlchemy 2.x documentation — *Relationship loading techniques* —
  <https://docs.sqlalchemy.org/en/20/orm/queryguide/relationships.html>
- Django documentation — *QuerySet API: `select_related`, `prefetch_related`* —
  <https://docs.djangoproject.com/en/5.2/ref/models/querysets/>
- Ruby on Rails Guides — *Active Record query interface: eager loading, `strict_loading`* —
  <https://guides.rubyonrails.org/active_record_querying.html>
- J. Dean, L. A. Barroso — *The tail at scale* (Communications of the ACM, 2013) —
  <https://research.google/pubs/the-tail-at-scale/>
- G. Tene — *wrk2* README (coordinated omission, constant-throughput load) — <https://github.com/giltene/wrk2> ·
  *HdrHistogram* — <https://github.com/HdrHistogram/HdrHistogram>
- B. Gregg — *The USE method* — <https://www.brendangregg.com/usemethod.html>
- D. E. Knuth — *Structured programming with go to statements* (ACM Computing Surveys, 1974) —
  <https://dl.acm.org/doi/10.1145/356635.356640>
- Postgres Professional — *pg_wait_sampling* (wait-event sampling extension) —
  <https://github.com/postgrespro/pg_wait_sampling>

### What's next

**M03 Ch4 §2 — Indexes that pay for themselves.** This section found a missing index by its buffers per call and fixed
it with one statement. The next asks what an index costs on every write, and how to pick the few that earn it:
composite column order, covering indexes with `INCLUDE`, partial and expression indexes, heap-only tuple (HOT) updates,
finding unused and duplicate indexes, and declarative table partitioning with partition pruning on one machine.
