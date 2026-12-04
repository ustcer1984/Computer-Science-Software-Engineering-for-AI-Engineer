# M03 · Ch3 · §4 — Distribution: replication, partitioning, CAP and PACELC

> **Module:** Databases & Storage (from first principles)
> **Chapter:** Graph, document and key-value databases — their data models and internal design, when each beats a
> relational database, and the CAP (consistency, availability, partition tolerance) trade-off
> **Section:** Every measurement in §1 to §3 ran on one database server. This section spreads the data over several.
> **Replication** keeps copies of the same data on several machines; **partitioning** (sharding) splits the data so
> each machine holds part of it. Both buy something real (surviving a dead machine, more reads, more data, data near
> users) and both cost something that a single server never charged: a write must now travel to other machines, and
> the network between them can be slow or broken. The section measures that cost. A PostgreSQL 18 primary with a
> streaming replica and a three-node MongoDB 8.2 replica set ran in Docker on one laptop, with `tc netem` adding delay
> or cutting the link between database nodes only, to stand in for zones and regions. It measures what each level of
> waiting costs per write, how often a replica returns stale data, what a failover loses, and what a network partition
> does; then it computes what partitioning moves when a node is added, how badly §3's graph splits, and what a query
> that asks many shards waits for. The scripts are in `diagrams/04-dist-data/`.
> **Status:** ✅ finalized 2026-12-04 (body prepared 2026-12-01). Your question, what the multi-zone settings of a
> production database actually are, is answered in §11: Amazon RDS's four deployment options mapped onto §2's settings
> (Table 12), and three production instances showing what the synchronous standby costs per disk write (Figure 5,
> Table 13). The body is unchanged.
> **Prerequisites:** **Ch2 §1** (durability, the write-ahead log (WAL), `fsync`, acknowledged commits), **Ch2 §4** (idempotency keys),
> **Ch3 §1** (DynamoDB's partitions and replicas, hot partitions) and **Ch3 §3** (the follow graph and k-hop reach).

**Estimated study time:** 3 hours including the hands-on.

---

## Why this section exists — and how it's pitched

§1 to §3 compared data models on one machine. The arguments for a NoSQL store, though, were usually about many
machines: DynamoDB spreads a table over partitions, MongoDB ships with replica sets and sharding, Cassandra was built
to have no single leader. "Scales horizontally" is the claim. This section measures what horizontal costs:

- **Every guarantee you add is paid in round trips.** With the replica 70 ms away, as between Singapore and Tokyo, a
  PostgreSQL commit that waits for the replica took 72 ms instead of 0.4 ms, and a MongoDB `w: "majority"` write the
  same. A MongoDB `linearizable` read also took 72 ms; a plain read stayed at 0.15 ms. The network round trip is the
  unit of cost, and no setting avoids it.
- **Not waiting is paid in correctness.** With an asynchronous replica, a row read from the replica straight after its
  commit was missing **every time** (300 of 300). Killing the primary under load and promoting the replica lost 81 to
  90 acknowledged rows when the replica was 70 ms away. In MongoDB, a client writing with `w: 1` to a primary cut off
  from its peers got 990 acknowledgements during the partition, and 959 of those writes were gone after the network
  healed.
- **Waiting can turn into not answering.** With a synchronous replica frozen, a PostgreSQL commit waited indefinitely;
  `statement_timeout` did not stop it. Cancelling it returned success with a warning, and left a row that existed on
  the primary only. In MongoDB, the cut-off side refused majority writes, and for about 11 seconds no node accepted
  writes at all while the majority elected a new primary.
- **Splitting data is cheap to state and expensive to change.** Adding a fifth node to four moved 80% of the keys
  under `hash mod N` and 20% under a consistent-hash ring or fixed slots. §3's follow graph, split over 16 machines by
  hashing the user id, had 94% of its edges crossing machines; splitting by city cut that to 45% but made one machine
  hold 3.6 times its share.

These are the measured forms of CAP (consistency, availability, partition tolerance) and PACELC (if partitioned,
availability or consistency; else, latency or consistency). The pitch is the same as §1 to §3: mechanisms first, then
measurements, then a choosing table and the failure modes.

---

## 1. Why distribute, and the two tools

<details>
<summary><b>Vocabulary for this section</b> — terms and abbreviations (click to expand)</summary>

**Abbreviations**

| Short | Stands for | Meaning |
|---|---|---|
| **AZ** | availability zone | one or more data centres in a cloud region with independent power and network; zones in a region are a few milliseconds apart |
| **RTT** | round-trip time | time for a message to reach another machine and the reply to come back |
| **WAL** | write-ahead log | PostgreSQL's log of every change, written before the data files (Ch2 §1); replication ships it |
| **CAP** | consistency, availability, partition tolerance | the theorem that a system cut in two must give up one of linearizable consistency or availability (§6) |
| **PACELC** | if Partitioned: Availability or Consistency; Else: Latency or Consistency | Abadi's extension of CAP to the normal case, when nothing is broken (§6) |

**Terms**

| Term | Definition |
|---|---|
| **Replication** | keeping a copy of the same data on several machines |
| **Partitioning** (sharding) | splitting the data so that each machine holds a different part; a part is a **partition** or **shard** |
| **Replica** | one copy of the data; in single-leader replication the copies that only follow are also called **followers**, **standbys** or **secondaries** |
| **Leader** (primary) | the one replica that accepts writes and sends them to the others |
| **Single-leader replication** | one leader takes all writes; the others copy it (PostgreSQL, MySQL, MongoDB) |
| **Multi-leader replication** | several replicas take writes and exchange them, so conflicting writes must be merged |
| **Leaderless replication** | the client writes to several replicas directly and reads from several; no replica is in charge (Dynamo, Cassandra) |
| **Network partition** | a network failure that splits machines into groups that cannot reach each other, though each group is running; not to be confused with a data partition |

</details>

A single server has three limits, and each is a reason to use more than one:

1. **It fails.** Disks, power supplies and whole data centres fail. If the only copy is on one machine, its downtime is
   your downtime, and its lost disk is your lost data. **Replication** keeps copies elsewhere.
2. **It serves a bounded number of requests.** Reads can be spread over replicas; writes cannot, because every replica
   must apply every write. When writes or data outgrow one machine, **partitioning** gives each machine part of the
   data and part of the writes.
3. **It is in one place.** A user in São Paulo reading from Singapore pays about 300 ms per round trip. A replica in
   the user's region answers in a few milliseconds.

**Note the word collision.** A *network partition* is a fault: machines that cannot reach each other. A *data
partition* is a design choice: a slice of the data. CAP's P is the fault; §5's partitions are the slices. Most of
this section is about what network partitions and slow networks do to replicated data.

Real systems use both tools at once. Each partition is replicated, usually three times, and the replicas of different
partitions are spread so that no machine holds two copies of the same partition (Figure 1). DynamoDB does exactly this
(Ch3 §1 §4): each partition is a B-tree on three replicas in three zones.

<!-- DIAGRAM:START -->
![Diagram 1](diagrams/04-distribution-1.svg)

<details>
<summary>Diagram source (Mermaid)</summary>

```mermaid
flowchart TB
    C["client"] --> R["router: which partition holds this key?"]
    subgraph Z1["zone A"]
        P1L["partition 1 · LEADER"] ~~~ P2F1["partition 2 · follower"] ~~~ P3F2["partition 3 · follower"]
    end
    subgraph Z2["zone B"]
        P2L["partition 2 · LEADER"] ~~~ P3F1["partition 3 · follower"] ~~~ P1F1["partition 1 · follower"]
    end
    subgraph Z3["zone C"]
        P3L["partition 3 · LEADER"] ~~~ P1F2["partition 1 · follower"] ~~~ P2F2["partition 2 · follower"]
    end
    R --> P1L
    R --> P2L
    R --> P3L
```

</details>
<!-- DIAGRAM:END -->

**Figure 1** — three partitions, each replicated three times across three zones. The router sends a key to its
partition's leader; each leader ships its changes to the two followers of the same partition in the other zones, so
losing one zone loses one copy of each partition and one leader.

**Three ways to replicate** differ in who may accept a write:

**Table 1** — replication topologies.

| Topology | Who accepts writes | Examples | What it costs |
|---|---|---|---|
| **Single-leader** | one leader per partition | PostgreSQL, MySQL, MongoDB, DynamoDB within a region, Redis | all writes go to one place; if the leader fails, a follower must be promoted (§2, §3) |
| **Multi-leader** | one leader per region, each takes local writes | DynamoDB global tables, CouchDB, EDB Postgres Distributed (formerly BDR, bi-directional replication) | two regions can change the same row at once; the conflict is resolved later, often by "last write wins", which drops one write |
| **Leaderless** | any replica, the client writes to several | Cassandra, ScyllaDB, Riak, Amazon's original Dynamo | the client must read from several replicas and reconcile (§4); no failover step |

This section measures single-leader replication in two forms, PostgreSQL's (§2) and MongoDB's elected one (§3), because
that is what almost every application uses. §4 covers what leaderless systems do instead.

---

## 2. Single-leader replication, measured in PostgreSQL

<details>
<summary><b>Vocabulary for this section</b> — terms, abbreviations and settings (click to expand)</summary>

**Abbreviations**

| Short | Stands for | Meaning |
|---|---|---|
| **WAL** | write-ahead log | PostgreSQL's change log; a replica replays it to stay identical to the primary |
| **RTT** | round-trip time | here, between the primary and the replica only; the client sits next to the primary |
| **LSN** | log sequence number | a position in the WAL; replication progress is measured in LSNs |

**Terms and settings**

| Term | Definition |
|---|---|
| **Streaming replication** | the primary sends WAL records to the replica over a connection as they are written; the replica replays them |
| **Hot standby** | a replica that answers read-only queries while it replays |
| **`synchronous_commit`** | per-transaction setting: how much replica progress a commit waits for before it reports success (Table 2) |
| **`synchronous_standby_names`** | which replicas count as synchronous; empty means none, and then every commit is asynchronous |
| **Asynchronous replication** | the commit returns after the primary's own disk flush; the replica catches up later |
| **Synchronous replication** | the commit also waits for the replica to confirm |
| **Replication lag** | how far the replica's replay is behind the primary, in time or WAL bytes |
| **Failover** | promoting a replica to primary after the primary fails |
| **Promote** | turn a replica into a primary that accepts writes (`pg_promote()`) |
| **In doubt** | a commit whose outcome the client does not know, because the connection died before the reply |

</details>

PostgreSQL's replication ships the WAL. Every change the primary makes is already written to the WAL for durability
(Ch2 §1); a **WAL sender** process streams those records to each replica, and the replica's **startup process**
replays them into its own data files. The replica is a byte-for-byte copy that is a little behind.

How far behind a commit is allowed to be is set per transaction by `synchronous_commit`, once
`synchronous_standby_names` names at least one synchronous replica:

**Table 2** — what a commit waits for at each `synchronous_commit` level (PostgreSQL 18 documentation).

| Level | The commit returns after | A crash of … loses the commit |
|---|---|---|
| `off` | the WAL record is in memory; the flush happens within about 0.6 s | the primary (up to the last 0.6 s) |
| `local` | the primary has flushed the WAL to its disk | the primary's disk, or a failover before the replica received it |
| `remote_write` | the replica has written the WAL to its operating system, not yet to disk | both machines' operating systems at once |
| `on` (default) | the replica has flushed the WAL to its disk | both disks |
| `remote_apply` | the replica has replayed it, so queries on the replica see it | both disks |

With `synchronous_standby_names` empty, `on` behaves like `local`: asynchronous. The experiment set it to `'*'` and
varied the level per session, with the round-trip time (RTT) between the two servers set to 0 (one machine), 2 ms (two zones
in one region) and 70 ms (two regions, such as Singapore and Tokyo).

### The price of waiting

![Two panels of bar charts on a log scale. Panel (a), PostgreSQL p50 latency of a one-row INSERT by synchronous_commit level at round-trip times 0, 2 and 70 ms: local 0.48, 0.38 and 0.37 ms; remote_write 0.49, 2.5 and 71 ms; on 0.75, 2.8 and 72 ms; remote_apply 0.76, 2.8 and 72 ms. Panel (b), MongoDB three-node replica set p50 latency: insert with w:1 0.37, 0.29 and 0.24 ms; insert with w:majority 0.86, 2.9 and 72 ms; read with readConcern local 0.12, 0.12 and 0.15 ms; read with readConcern linearizable 0.89, 3.0 and 72 ms.](diagrams/04-dist-fig2.svg)

**Figure 2** — what waiting for other nodes costs per operation, by round-trip time between the database nodes
(`pg-commit.csv`, `mongo-latency.csv`). The client sat next to the primary, so its own network time is not included.

Panel (a) is the whole PACELC argument in three groups of bars. At 0 ms the synchronous levels cost one extra disk
flush on the replica (0.48 against 0.75 ms). At 2 ms they cost one round trip on top. At 70 ms a synchronous commit is
**190 times** slower than an asynchronous one: 72 ms against 0.37 ms. That is a floor set by distance, not a tuning
problem. A transaction that commits 10 times in a request handler now spends 0.7 s waiting for Tokyo.

`remote_write`, `on` and `remote_apply` differ by a fraction of a millisecond here because the replica was idle; on a
busy replica, `remote_apply` also waits for replay behind other work, and `on` for the replica's disk.

### Reading your own write from the replica

Applications send reads to replicas to spread load. The experiment committed a row on the primary, and the moment the
commit returned, looked for it on the replica.

**Table 3** — rows missing from the replica on the first read after the commit returned (`pg-repl-out.txt` part B).

| RTT | `local` (asynchronous) | `on` | `remote_apply` |
|---|---|---|---|
| 0 ms | 299 of 300 missing; visible after 0.35 ms (p50) | 0 of 300 | 0 of 300 |
| 2 ms | 300 of 300; visible after 1.4 ms | 0 of 300 | 0 of 300 |
| 70 ms | 60 of 60; visible after 35 ms | 0 of 60 | 0 of 60 |

**Asynchronous means missing, not "rarely missing".** Even on one machine with no added delay, the replica needed a
third of a millisecond to receive and replay a commit, and the client's next query arrived in a twentieth of that. The
row appeared after about one one-way trip, 35 ms at 70 ms RTT. Any code that writes and then reads through a
load-balanced pool that includes replicas will read stale data, and on a busy replica it can be seconds stale.

`on` showed no stale reads, but it does not promise any: it waits for the replica's flush, not its replay. Only
`remote_apply` makes a committed row visible on the replica before the commit returns. The usual alternatives are
cheaper: read your own recent writes from the primary for a few seconds, or remember the WAL position of your commit
(`pg_current_wal_lsn()`) and read from a replica only once `pg_last_wal_replay_lsn()` there has passed it.

### What a failover loses

Four writers inserted rows as fast as they could for three seconds, recording every ID whose commit was acknowledged.
Then the primary was killed with SIGKILL, the replica promoted, and the acknowledged IDs looked up on the new primary.

**Table 4** — acknowledged rows missing after failover, three runs each (`pg-repl-out.txt` part C).

| Setting | RTT | Rows acknowledged | Acknowledged rows lost | Rows present but never acknowledged |
|---|---|---|---|---|
| `local` (asynchronous) | 2 ms | about 16,600 | 0, 0, 0 | 0 |
| `local` (asynchronous) | 70 ms | about 19,500 | **90, 81, 90** | 0 |
| `on` (synchronous) | 2 ms | about 4,190 | 0, 0, 0 | 4, 3, 4 |
| `on` (synchronous) | 70 ms | 160 | 0, 0, 0 | 4, 4, 4 |

**Asynchronous failover loses the replication lag.** At 70 ms, the last commits before the kill had been
acknowledged to the client but had not reached the replica, and they are gone: 81 to 90 rows, about 13 ms of commits
at 6,500 per second. That is less than the 35 ms one-way delay would suggest, because Docker tears a container down
over a few milliseconds and some packets already queued still went out; a real machine that loses power sends
nothing more. At 2 ms the window was so short that this run lost nothing, which is luck, not a guarantee: under
heavier load or a slow replica disk the lag grows to seconds. Ch2 §1 asked
"is an acknowledged commit durable?" and answered yes for one machine. With asynchronous replication and automatic
failover, the honest answer is "yes, unless the primary dies in the next few milliseconds and you promote".

**Synchronous replication lost nothing, at a price.** Throughput fell from about 5,500 to 1,400 commits per second at
2 ms, and to 53 per second at 70 ms, because four writers each waited one round trip per commit.

**The right-hand column is the in-doubt commit.** Each run left 3 or 4 rows on the new primary that the clients never
saw acknowledged: the four writers' last commits had reached the replica, and the primary died before replying. The
client got a connection error and does not know whether the write happened. Retrying blindly inserts a duplicate; this
is why Ch2 §4's idempotency key exists.

### When the synchronous replica stops answering

The last experiment froze the replica (`docker pause`) and sent one INSERT with `synchronous_commit = on` and
`statement_timeout = '3s'` (`pg-repl-out.txt` part D):

1. **After 10 seconds the INSERT was still waiting**, in wait event `SyncRep`. `statement_timeout` did not fire:
   PostgreSQL disarms the statement timer when the statement's own work ends, before the commit, so the wait for the
   replica is outside it. Without a replica,
   a synchronous primary stops accepting writes. This is CAP's choice made for you: consistency over availability.
2. **Another session could not see the row**, which is correct: it was not yet committed as far as anyone was told.
3. **`pg_cancel_backend()` ended the wait, and the INSERT returned normally**: no exception, only a server notice,
   `WARNING: canceling wait for synchronous replication due to user request`. **The row was then visible on the
   primary.** It is committed locally and exists nowhere else. A driver that ignores notices, which is most of them,
   reports success. If the primary dies now and the replica is promoted, an acknowledged write is lost, which is what
   synchronous replication was configured to prevent.
4. The same INSERT with `synchronous_commit = local` took 1.4 ms. Switching affected transactions to `local` is the
   usual emergency step when the replica is down; it is a decision to accept data loss on failover, and should be
   taken knowingly.

Production setups name two or more replicas with `ANY 1 (…)`, so one dead replica does not stop writes, and use a
failover manager (Patroni, or a cloud service's own) that knows which replica was synchronous.

---

## 3. Replica sets with elections: MongoDB under a network partition

<details>
<summary><b>Vocabulary for this section</b> — terms and settings (click to expand)</summary>

**Abbreviations**

| Short | Stands for | Meaning |
|---|---|---|
| **RTT** | round-trip time | between the three MongoDB nodes; the client is next to the primary |
| **pv1** | protocol version 1 | MongoDB's replication protocol, a Raft-style consensus protocol |

**Terms and settings**

| Term | Definition |
|---|---|
| **Replica set** | a group of MongoDB nodes holding the same data: one primary, the rest secondaries |
| **Majority** | more than half of the voting members: 2 of 3, 3 of 5 |
| **Election** | the vote by which the members choose a new primary; a candidate needs a majority |
| **Term** | an election's number; a node that sees a higher term knows a newer primary exists |
| **Step down** | a primary giving up the role, for example when it can no longer reach a majority |
| **Consensus** | agreement among nodes on one value or one order of operations despite failures; Raft and Paxos are protocols for it |
| **Raft** | a consensus protocol: one elected leader appends to a log, an entry counts once a majority has stored it |
| **Write concern** (`w`) | how many members must acknowledge a write before it returns: `w: 1` (the primary only), `w: "majority"` (the default since MongoDB 5.0) |
| **`wtimeout`** | how long a write waits for its write concern before it returns an error; the write is not undone |
| **Read concern** | what a read may return: `local` (whatever this node has), `majority` (only data a majority has stored), `linearizable` (the latest majority-acknowledged write, confirmed with the majority at read time) |
| **Rollback** | undoing writes on a former primary that the new primary never received; MongoDB saves them to files in a `rollback` directory |
| **Election timeout** | how long secondaries wait without hearing from the primary before calling an election: `electionTimeoutMillis`, 10 seconds by default |

</details>

PostgreSQL leaves failover to an outside tool. A MongoDB replica set does it itself, with a consensus protocol close to
Raft: the members send heartbeats every two seconds; if the secondaries hear nothing from the primary for 10 seconds,
one stands for election, and it wins only with a majority of votes. A write is **committed** once a majority of
members have it in their logs, because any future primary must win a majority, and any two majorities share a member
that has the write. That one rule is why three nodes survive one failure and five survive two.

The client chooses what it waits for. Figure 2(b) shows the price. A `w: 1` insert returned after the primary's own
write, 0.24 to 0.37 ms whatever the distance. A `w: "majority"` insert waited for one secondary: 0.87 ms on one
machine, 2.9 ms at 2 ms RTT, 72 ms at 70 ms. Reads with `local` and `majority` read concern were answered by the
primary alone, about 0.12 ms. A `linearizable` read cost the same 72 ms as a majority write, because the primary must
confirm with a majority that it is still the primary before it answers.

### The partition

The experiment then cut m1, the primary, off from m2 and m3 with `netem loss 100%` in both directions, and left the
client able to reach every node. One client kept inserting into m1 with `w: 1`, another with `w: "majority"` and
`wtimeout` of one second, each every 10 ms. After 40 seconds the network was healed.

**Table 5** — timeline of a 40-second partition of the primary from the majority (`mongo-out.txt` part B).

| Time | What happened |
|---|---|
| 0 s | m1 cut off from m2 and m3. m1 is still primary and accepts `w: 1` writes; `w: "majority"` writes time out |
| 10.6 s | m1 steps down: it has not heard from a majority for an election timeout. From here **no node accepts writes** |
| 21.3 s | m3 wins an election and is primary. The counter document is set to 1 on m3 with `w: "majority"` |
| 25, 30, 35 s | a read of the counter from m1 returns **0**; from m3, **1** |
| 40.2 s | network healed |
| 43.4 s | m1 has rejoined as a secondary, rolled back its divergent writes and caught up |

**Table 6** — what each client's acknowledgements were worth.

| Client | Acknowledged after the cut began | Failed or timed out | Missing after the heal |
|---|---|---|---|
| `w: 1` to m1 | 990 | 2,768 | **959** |
| `w: "majority"` to m1 | 29 | 1,842 | **0** |

Four findings:

- **`w: 1` acknowledgements during a partition are not durable.** For 10.6 seconds m1 still believed it was primary
  and accepted 990 `w: 1` writes. When it rejoined, the new primary's log did not contain them, so m1 rolled them back
  and wrote them to a file under `/data/db/rollback/`. 959 were gone from the database; the other 31 had reached the
  secondaries before the cut was in place on all three nodes. Nothing tells the client: it had its acknowledgements.
  MongoDB's rollback files exist so an operator can recover such writes by hand.
- **`w: "majority"` lost nothing, by refusing.** The same client received timeouts for the whole partition. A
  `wtimeout` error does not undo the write on m1; it means "not confirmed". Those writes were rolled back too, and
  that is correct, because none had been acknowledged.
- **There was a window with no primary at all.** Between m1's step-down at 10.6 s and m3's election at 21.3 s, every
  write failed on both sides. MongoDB's documentation gives a median election time that "should not typically exceed
  12 seconds" with default settings; this one run took 21 s from the cut, and the cause was not investigated. Drivers
  retry a write once (`retryWrites`, on by default), which hides a short election but not this one.
- **The cut-off node served stale reads.** For the 19 seconds after m3 took over, m1 answered reads with the old
  value. Reads that go to secondaries (`readPreference: secondary` or `nearest`) can be arbitrarily stale during a
  partition; `readConcern: "linearizable"` would have refused to answer instead.

---

## 4. Consistency models: what a read is allowed to return

<details>
<summary><b>Vocabulary for this section</b> — terms and symbols (click to expand)</summary>

**Symbols used in the formulas**

| Symbol | Reads as | Meaning |
|---|---|---|
| $N$ | "N" | the number of replicas that hold a key in a leaderless store |
| $W$ | "W" | how many replicas must acknowledge a write before it succeeds |
| $R$ | "R" | how many replicas a read asks before it answers |

**Terms**

| Term | Definition |
|---|---|
| **Consistency model** | a promise about which values a read may return, given the writes that happened before it |
| **Linearizability** (strong consistency) | the system behaves as if there were one copy and every operation took effect at one instant between its start and end; a read returns the latest completed write |
| **Sequential consistency** | all clients see operations in one order consistent with each client's own order, which need not match real time |
| **Causal consistency** | if one write could have caused another (one client read the first, then wrote the second), everyone sees them in that order; unrelated writes may appear in any order |
| **Read-your-writes** | a client always sees its own earlier writes |
| **Monotonic reads** | a client never sees data go back in time: once it read a value, later reads return that or newer |
| **Eventual consistency** | if writes stop, all replicas eventually return the same value; no promise about when or what is read meanwhile |
| **Session guarantees** | read-your-writes, monotonic reads and two related promises, kept per client session rather than globally |
| **Quorum** | a set of replicas large enough that any two such sets overlap |
| **Sloppy quorum** | a quorum that may include replicas outside the key's usual $N$ during a failure; keeps writes available but breaks the overlap guarantee |
| **Read repair** | fixing a stale replica found during a read by writing the newer value back to it |
| **Last write wins** | resolving concurrent writes by keeping the one with the latest timestamp and discarding the rest |

</details>

A **consistency model** says which values a read may return. §2 and §3 produced every common violation in a few
seconds of testing, which makes the definitions concrete:

**Table 7** — consistency models, strongest first, with the measured case that broke each.

| Model | The promise | Broken in this section by | How to get it |
|---|---|---|---|
| **Linearizable** | every read returns the latest completed write, as if there were one copy | m1 returning 0 after m3 committed 1 (Table 5) | read from the leader and confirm leadership: MongoDB `readConcern: "linearizable"`; PostgreSQL primary only; DynamoDB `ConsistentRead=true` within a region |
| **Causal** | writes that depend on each other are seen in order by everyone | a reply visible on a replica before the post it answers, when they replicate by different paths | MongoDB causally consistent sessions; single-leader replication within one partition keeps it naturally |
| **Read-your-writes** | you see your own writes | 300 of 300 rows missing on the asynchronous replica (Table 3) | read from the leader after writing, or wait for the replica to pass your commit's log position |
| **Monotonic reads** | your reads never go back in time | two consecutive reads routed to replicas with different lag | pin each user's session to one replica |
| **Eventual** | replicas agree once writes stop | only by data loss: the 959 rolled-back writes were never "eventually" visible | the default of every asynchronous replica |

**Linearizability is the one CAP talks about.** It is what a single machine gives you, and it is what fails first:
to provide it, a node must check with a majority before answering, which costs a round trip (the 72 ms `linearizable`
read in Figure 2) and is impossible when the majority cannot be reached.

The sequence of a stale replica read, the most common violation in practice, is short:

<!-- DIAGRAM:START -->
![Diagram 2](diagrams/04-distribution-2.svg)

<details>
<summary>Diagram source (Mermaid)</summary>

```mermaid
sequenceDiagram
    participant C as client
    participant P as primary
    participant R as replica
    C->>P: INSERT row 7
    P->>P: flush WAL to disk
    P-->>C: COMMIT ok
    P--)R: WAL for row 7 (still on the wire)
    C->>R: SELECT row 7
    R-->>C: no row
    R->>R: replay WAL: row 7 now visible
```

</details>
<!-- DIAGRAM:END -->

**Figure 3** — an asynchronous replica read straight after a commit. The commit returns before the replica has the
change, so the client's own next read, sent to the replica, does not find it (Table 3).

### Leaderless replication and quorums

Dynamo-style stores (Cassandra, ScyllaDB, Riak) have no leader. Each key lives on $N$ replicas, usually 3. A write is
sent to all $N$ and succeeds when $W$ of them acknowledge; a read asks $R$ of them and takes the newest value. If

$$R + W > N$$

then every read set overlaps every successful write set in at least one replica, so a read sees the latest successful
write. With $N = 3$, $W = 2$, $R = 2$ (Cassandra's `QUORUM` for both) the system survives one dead replica for reads
and writes. With $W = 1$, $R = 1$ (`ONE`), it is faster and survives two dead replicas, and reads can be stale.

Quorums are weaker than they look. Two concurrent writes to the same key are both "successful" and the replicas keep
whichever has the later timestamp, so one is silently dropped (last write wins); clocks on different machines disagree
by milliseconds. A write that reached fewer than $W$ replicas fails but is not undone, so a later read may or may not
see it. A **sloppy quorum** accepts writes on substitute nodes during a failure, which keeps writes available and
breaks the overlap. Cassandra therefore offers lightweight transactions (Paxos) for the cases that need
compare-and-set, at about four round trips each. This section did not run a leaderless store; the mechanisms are from
the Dynamo paper and the Cassandra documentation.

---

## 5. Partitioning: splitting data across machines

<details>
<summary><b>Vocabulary for this section</b> — terms, symbols and abbreviations (click to expand)</summary>

**Abbreviations**

| Short | Stands for | Meaning |
|---|---|---|
| **2PC** | two-phase commit | a protocol that commits a transaction on several partitions: all vote "prepared", then all commit |

**Symbols used in the formulas**

| Symbol | Reads as | Meaning |
|---|---|---|
| $N$ | "N" | the number of nodes the keys are spread over |
| $h(k)$ | "h of k" | the hash of key $k$, a large integer |
| $P$ | "P" | the number of machines a graph is split over |
| $n$ | "n" | the number of shards a query asks in parallel |

**Terms**

| Term | Definition |
|---|---|
| **Partition key** (shard key) | the attribute that decides which partition a row or document lives in |
| **Range partitioning** | each partition holds a contiguous range of keys (A–F, G–M, …); range scans stay on one partition, but a monotonically increasing key sends every new write to the last one |
| **Hash partitioning** | the partition is chosen from a hash of the key; spreads load evenly, loses range scans |
| **Rebalancing** (resharding) | moving data between nodes when nodes are added or removed |
| **Consistent hashing** | nodes and keys are hashed onto a ring; a key belongs to the next node clockwise, so adding a node moves only the keys it takes over |
| **Virtual node** (vnode, token) | one of many points a single physical node holds on the ring, so its share is the sum of many small arcs |
| **Fixed slots** | a fixed number of partitions, many more than nodes (Redis Cluster: 16,384 slots); rebalancing moves whole slots |
| **Hot spot** | a partition that receives far more than its share of traffic (Ch3 §1 §4) |
| **Local secondary index** | each partition indexes only its own rows; a query on the indexed attribute must ask every partition |
| **Global secondary index** | an index partitioned by the indexed attribute itself; one partition answers, but writes update another partition asynchronously |
| **Scatter-gather** | sending one query to many partitions and combining the answers; it finishes when the slowest answers |
| **Edge cut** | the share of a graph's edges whose two ends are on different machines |
| **Tail latency** | the slow end of the latency distribution: p99, p99.9 |

</details>

Replication copies; it does not add write capacity or storage. When one machine cannot hold the data or take the
writes, the data must be split, and the split is decided by one choice: the **partition key**.

**Range partitioning** keeps keys in order, so "all orders from 1 to 7 December" is one partition's scan. Its failure
is the one Ch3 §1 measured for DynamoDB: if the key increases with time (a timestamp, an auto-increment ID), every new
write goes to the newest partition. **Hash partitioning** sends $h(k)$ to a partition, which spreads writes evenly and
makes every range query ask every partition. Most systems hash by default (DynamoDB, Cassandra, MongoDB's hashed shard
keys); databases that keep ordered keys (HBase, CockroachDB, Spanner, MongoDB's ranged shard keys) split hot ranges
automatically.

### What moves when a node is added

The obvious hash scheme, node $= h(k) \bmod N$, has a fatal property: change $N$ and almost every key's node changes.
The experiment placed 1,000,000 keys on four nodes and added a fifth (`partition-out.txt` part A):

**Table 8** — adding a fifth node to four, 1,000,000 keys.

| Scheme | Keys that moved | Busiest node ÷ mean, 4 nodes | Used by |
|---|---|---|---|
| $h(k) \bmod N$ | **79.9%** | 1.00 | nothing that rebalances online |
| Consistent-hash ring, 1 point per node | 51.5% | **2.43** | the 1997 paper's basic form |
| Consistent-hash ring, 256 points per node | 20.6% | 1.07 | Cassandra before 4.0 (256 tokens; 16 since 4.0), Riak |
| 1,024 fixed slots, whole slots move | 20.0% | 1.00 | Redis Cluster (16,384 slots); Elasticsearch shards and Kafka partitions, whose count is fixed and which move between nodes |

The ideal is 20%: the new node's fair share, and nothing else. `mod N` moved four times that, which means copying 80%
of the data over the network while serving traffic. A ring with one point per node moves little in theory, but the arcs
between random points are very unequal: one of four nodes held 2.4 times its share. **Many points per node**
(virtual nodes) make each node's share the sum of many small arcs, which evens out the load and lets a new node take a
little from every old one. **Fixed slots** reach the same result more simply: create many more slots than nodes, map
keys to slots once, and move whole slots between nodes. The key-to-slot mapping never changes.

### Secondary indexes and scatter-gather

A partitioned table answers questions about its partition key from one partition. Any other question goes to all of
them. With **local secondary indexes** (each partition indexes its own rows) the query is sent to every partition and
waits for every answer: **scatter-gather**. It is only as fast as the slowest partition.

![A line chart: latency in milliseconds against the number of shards asked in parallel, 1 to 128 on a log scale. The p50 of the whole query rises from 0.050 ms with one shard to 0.100 ms with 64 and 0.117 ms with 128. The p99 rises from 0.102 to 0.195 and 0.237 ms. A dotted line marks one shard's p99 at 0.102 ms; the p50 curve reaches it at 64 shards.](diagrams/04-dist-fig3.svg)

**Figure 4** — scatter-gather: a query that waits for the slowest of $n$ shards, resampled from 20,000 measured
primary-key lookups on §3's PostgreSQL (`scatter.csv`).

The probability that at least one of $n$ shards is having a slow moment, one with probability 1%, is

$$1 - 0.99^{n}$$

which is 15% at 16 shards, 47% at 64 and 72% at 128. At 64 shards the **median** query is as slow as one shard's p99.
This laptop's lookups had a narrow spread (p99 about twice the p50); real servers have garbage-collection pauses, disk
hiccups and noisy neighbours, which stretch the tail to 10 or 100 times the median, and the effect grows with it. Dean
and Barroso's *The Tail at Scale* (2013) is the classic account; their remedies include sending a backup request to a
second replica if the first is slow.

**Global secondary indexes** avoid the fan-out by partitioning the index by the indexed value, so one index partition
answers. The cost moves to writes: updating a row now also updates an index entry on another partition, which
DynamoDB does asynchronously, so a global secondary index can return stale results (Ch3 §1 §5).

### Partitioning a graph

§3 left a question: a graph is the hardest data to split, because a traversal follows edges and an edge between two
machines costs a network round trip. The experiment split §3's follow graph (1,000,000 users, 9,973,434 edges) two
ways and replayed the 3-hop reach query from 20 users:

**Table 9** — §3's graph on $P$ machines (`partition-out.txt` part B).

| $P$ | Split by | Edges crossing machines | Biggest machine ÷ mean | 3-hop reach: machines asked | Neighbour lists read remotely |
|---|---|---|---|---|---|
| 4 | hash of user id | 75.0% | 1.00 | 4 of 4 | 74% |
| 4 | city | 37.4% | 1.00 | 4 of 4 | 53% |
| 16 | hash of user id | **93.8%** | 1.01 | 16 of 16 | 92% |
| 16 | city | 45.3% | **3.56** | 15 of 16 | 65% |

**Hashing cuts almost every edge.** With $P$ machines, an edge's two ends land on the same machine with probability
$1/P$, so $1 - 1/P$ of edges cross: 75% at 4, 94% at 16. A 3-hop query asked every machine, and 92% of its neighbour
reads were remote. **Splitting by a property the edges follow** (half of each user's follows stay in their city)
halved the cut, but the popular accounts half of the edges point at are spread across all cities, so a 3-hop query still
touched 15 of 16 machines. And the split inherited the data's skew: the biggest city holds about a fifth of all users,
so one machine of 16 carried 3.6 times its share.

This is why the large social graphs are served the way §3 described: Facebook's TAO keeps the graph in sharded MySQL
and puts a large cache in front, so most hops are cache hits, not cross-machine traversals; and graph analytics copy
the whole graph into memory on one large machine where they can. Graph databases that partition (TigerGraph,
NebulaGraph, JanusGraph on Cassandra) pay this cost on every hop that leaves a machine. Neo4j's clustering and Amazon
Neptune's replicas copy the whole graph to every server instead, which adds read capacity but not size.

### Transactions across partitions

A transaction that touches two partitions needs both to commit or neither, which takes **two-phase commit**: a
coordinator asks every partition to prepare (make the change durable but invisible), and if all say yes, tells all to
commit. That is two round trips plus a flush on every partition, and a coordinator that dies between the phases leaves
the prepared partitions holding locks until it returns. Systems that offer it (Spanner, CockroachDB, YugabyteDB,
DynamoDB's `TransactWriteItems`, MongoDB's multi-shard transactions) pay those round trips; most sharded designs choose
a partition key so that each transaction stays inside one partition: one customer, one tenant, one order.

---

## 6. CAP and PACELC

<details>
<summary><b>Vocabulary for this section</b> — terms and abbreviations (click to expand)</summary>

**Abbreviations**

| Short | Stands for | Meaning |
|---|---|---|
| **CAP** | consistency, availability, partition tolerance | the theorem: during a network partition, a replicated system cannot be both linearizable and available |
| **PACELC** | if Partitioned (P): Availability (A) or Consistency (C); Else (E): Latency (L) or Consistency (C) | Abadi's framing: the trade-off applies every day, not only during partitions |
| **CP / AP** | consistent under partition / available under partition | labels for which side of CAP a system takes; §6 explains why they mislead |

**Terms**

| Term | Definition |
|---|---|
| **Consistency** (in CAP) | linearizability: every read returns the latest completed write. Not the C of ACID (atomicity, consistency, isolation, durability), which means "constraints hold" |
| **Availability** (in CAP) | every request to a node that has not failed gets a non-error response, eventually |
| **Partition tolerance** | the system keeps operating while messages between nodes are lost; on a real network this is not optional |
| **Split brain** | two nodes both acting as leader and accepting writes, which then conflict |

</details>

**CAP**, as proved by Gilbert and Lynch in 2002 from Brewer's conjecture, says: when the network splits the nodes into
groups that cannot communicate, each node can either answer requests (availability) or guarantee that answers are
linearizable (consistency), not both. A node on the minority side that accepts a write cannot tell the majority side,
so either it refuses, or reads elsewhere miss the write.

Partitions are not optional, so CAP is a choice between two behaviours during a failure, and §2 and §3 measured both:

- **Choosing consistency** — MongoDB `w: "majority"` refused all writes on the minority side (Table 6); PostgreSQL with
  a synchronous replica stopped committing when the replica stopped (§2). No acknowledged write was lost; requests
  failed or hung.
- **Choosing availability** — MongoDB `w: 1` kept acknowledging on the cut-off primary, and 959 writes were rolled back;
  an asynchronous PostgreSQL failover lost the commits still in flight; m1 kept serving reads with the old value.

**Why "CP database" and "AP database" are poor labels.** The same MongoDB cluster was on both sides in the same
experiment, depending on the client's write concern. PostgreSQL is CP with a synchronous replica and AP-with-data-loss
with an asynchronous one and automatic failover. And during the 11-second election, neither side of the MongoDB
cluster was available for writes, so the "CP" choice still had a window of unavailability for everyone. Kleppmann's
essay "Please stop calling databases CP or AP" (2015) makes this case. The useful question is per operation: **what
does this write or read do when the nodes cannot talk?**

**PACELC adds the everyday case.** Partitions are rare. What is paid every day is the **E** branch: else, latency or
consistency. Figure 2 is that branch: at 70 ms between nodes, the consistent settings cost 72 ms per write and per
linearizable read, and the fast settings cost 0.2 to 0.4 ms and accept stale reads and lost writes.

**Table 10** — common systems by setting, in PACELC terms.

| System and setting | During a partition | Normally | Notes |
|---|---|---|---|
| PostgreSQL, asynchronous replica | A (after failover, loses the lag) | L | replica reads are stale (Table 3) |
| PostgreSQL, synchronous replica (`on`/`remote_apply`) | C (writes stop) | C | each commit pays a round trip; name two replicas with `ANY 1` |
| MongoDB, `w: 1`, reads from secondaries | A | L | the cut-off primary's writes are rolled back |
| MongoDB, `w: "majority"`, `readConcern: "majority"` or `"linearizable"` | C | C for writes; `majority` reads are not linearizable | the defaults since 5.0 are `w: "majority"` and `readConcern: "local"` |
| DynamoDB, default (eventually consistent) reads | A | L | half the read capacity units of a strongly consistent read |
| DynamoDB, `ConsistentRead=true` | C | C | served by the partition's leader; can return an error during a failure |
| Cassandra, `ONE` / `QUORUM` | A / C (for reads that overlap writes, §4) | L / C | last write wins in both |
| Spanner, CockroachDB | C | C | Paxos or Raft per range; Spanner waits out clock uncertainty at commit |

---

## 7. Choosing: one machine, replicas, or partitions

<details>
<summary><b>Vocabulary for this section</b> — terms and abbreviations (click to expand)</summary>

**Abbreviations**

| Short | Stands for | Meaning |
|---|---|---|
| **RPO** | recovery point objective | how much recent data you can afford to lose in a failure, in time |
| **RTO** | recovery time objective | how long the system may be unavailable after a failure |
| **AZ** | availability zone | an independent data centre (or group) within a cloud region |
| **RDS** | Relational Database Service | Amazon's managed PostgreSQL, MySQL and others |

**Terms**

| Term | Definition |
|---|---|
| **Multi-AZ** | a managed database with a standby in another zone, promoted automatically on failure |
| **Read replica** | a replica used to serve read queries, usually asynchronous |
| **Failover manager** | software that detects a dead primary and promotes a replica: Patroni, the cloud provider's own |

</details>

Distribution is not a feature to adopt; it is a cost paid for a specific limit. Start from the requirement, stated as
a recovery point objective (RPO: how much recent data you may lose) and a recovery time objective (RTO: how long you
may be down):

**Table 11** — what to run for which requirement.

| Requirement | Run | Why, from this section |
|---|---|---|
| Losing the last minutes is acceptable, an hour of downtime is acceptable | **one server**, with WAL archiving or point-in-time backups | every measurement in §1 to §3 ran on one; most internal tools and early products fit here |
| Survive a machine or zone failure with no lost commits, minutes of downtime acceptable | **primary + synchronous standby in another zone** (Amazon RDS Multi-AZ, Cloud SQL high availability, Patroni with `ANY 1`) | a zone away is 1–2 ms per commit (Figure 2); lost commits 0 (Table 4) |
| More read capacity | **asynchronous read replicas**, with reads that need your own writes sent to the primary | replica reads are stale by design (Table 3) |
| Users on several continents | **replicas in their regions for reads**; writes to one home region, or a multi-leader or geo-partitioned database | a synchronous cross-region commit costs a full round trip, 70–300 ms |
| Writes or data beyond one large machine | **partitioning**, with a partition key that keeps each transaction in one partition | resharding cost (Table 8), scatter-gather (Figure 4), two-phase commit (§5) |
| A deep graph traversed online | **one machine** holding the graph (with replicas for reads) for as long as it fits | hashing cut 94% of edges at 16 machines (Table 9) |

**How large is one machine now?** A single cloud instance offers several hundred cores and terabytes of memory, and
PostgreSQL on one such machine handles tens of thousands of writes per second. Partitioning is needed later than the
"scales horizontally" pitch suggests, and it is the hardest of the three tools to undo.

**Public examples.**

- **GitHub, 21 October 2018.** A 43-second loss of connectivity between GitHub's East Coast network hub and its
  primary data centre led its failover tool to promote MySQL primaries in the West Coast data centre. Writes from the
  East Coast in those seconds had not replicated, and the West Coast now took new writes, so the two sides diverged.
  Restoring consistency took 24 hours of degraded service, and the East Coast writes that had not replicated had to be
  reconciled afterwards. Every
  ingredient is in §2: asynchronous replication, automatic failover, and a cross-region round trip.
- **Jepsen.** Kyle Kingsbury's Jepsen analyses run tests like §3's (partitions, clock skew, process pauses) against
  distributed databases and check the histories for consistency violations. Many databases have been shown to lose
  acknowledged writes or return stale reads under settings their documentation described as safe, and many were fixed
  as a result. Before relying on a distributed database's guarantees, read its Jepsen report if one exists, and check
  which settings it tested.
- **Amazon's Dynamo (2007).** The shopping-cart store chose availability: a cart must accept "add item" even during a
  partition, and conflicting versions are merged later, so a deleted item can reappear. The paper introduced the
  combination of consistent hashing, sloppy quorums and read repair that Cassandra and Riak adopted.

---

## 8. Failure modes — the distribution checklist

<details>
<summary><b>Vocabulary for this section</b> — terms (click to expand)</summary>

**Terms**

| Term | Definition |
|---|---|
| **Stale read** | a read that returns a value older than a write that had already completed |
| **Split brain** | two nodes acting as leader at once, each accepting writes |
| **Fencing** | preventing a former leader from writing after a new one is elected, for example with a term number checked by storage |
| **Replication slot** | PostgreSQL's record of how far a replica has consumed the WAL; the primary keeps WAL until the slot has passed it |
| **Clock skew** | the difference between two machines' clocks |

</details>

1. **Read-after-write through a replica pool.** A user saves a form and the next page, served from a replica, shows
   the old value. *Check:* which reads go to replicas, and whether any follow a write by the same user. *Fix:* read
   from the primary for a few seconds after a write, or wait for the replica to pass the commit's log sequence number
   (LSN) (§2).
2. **Async failover loses acknowledged writes.** Automatic failover with an asynchronous replica loses the lag: 81–90
   rows at 70 ms here (Table 4). *Check:* is the standby synchronous, and does the failover tool promote only a
   synchronous one? *Fix:* synchronous standby with `ANY 1` of two; or accept and document the RPO.
3. **One synchronous replica is a single point of failure.** If it stops, writes stop, and `statement_timeout` does
   not save you (§2). *Fix:* `ANY 1 (r1, r2)`; alerts on `pg_stat_replication`; a runbook for switching to `local`.
4. **A cancelled synchronous commit reports success.** The INSERT returned normally with a WARNING, committed on the
   primary only (§2). *Check:* does your driver log or surface server warnings? *Fix:* treat a cancelled synchronous
   wait as "not replicated"; do not cancel synchronous waits as a timeout policy.
5. **`w: 1` (or any "fast" write setting) during a partition.** Acknowledged writes rolled back: 959 here (Table 6).
   *Fix:* use the default `w: "majority"` for anything you cannot lose; monitor the `rollback` directory.
6. **Retrying an in-doubt write duplicates it.** 3–4 rows per failover were committed without an acknowledgement
   (Table 4). *Fix:* idempotency keys (Ch2 §4); drivers' retryable writes cover only some operations.
7. **Election gaps.** 11 seconds with no writable primary in this run (Table 5). *Fix:* client retries with backoff
   that last longer than an election; do not lower the election timeout below what your network's hiccups need, or
   you get needless elections.
8. **`hash mod N` sharding.** Adding a node reshuffles 80% of the data (Table 8). *Fix:* fixed slots or many virtual
   nodes from the start.
9. **A partition key that does not match the queries.** Every query without the key becomes scatter-gather, and its
   latency becomes the slowest shard's (Figure 4). *Fix:* write the access patterns down first (Ch3 §1 §5), choose the
   key from them, and add global indexes for the rest.
10. **Skew from a "natural" partition key.** Splitting by city put 3.6 times the average load on one machine of 16
    (Table 9); a monotonically increasing key puts every write on one. *Fix:* hash, or compound keys with a hashed
    prefix.
11. **A replica that disappears fills the primary's disk.** A replication slot keeps WAL until the replica consumes it,
    so a dead replica with a slot makes the primary's WAL grow until the disk is full. *Fix:*
    `max_slot_wal_keep_size`, and an alert on slot lag.
12. **Last write wins across regions.** Multi-leader and leaderless stores resolve concurrent writes by timestamp, and
    the loser is discarded silently; clock skew decides which. *Fix:* avoid concurrent writes to the same key across
    regions (route each key to a home region), or use data types that merge (counters, sets).

---

## 9. Check your understanding

1. Table 2 lists five `synchronous_commit` levels. For each of `local` and `on`, say which crash loses an acknowledged
   commit, and which of Figure 2's bars it corresponds to.
2. In Table 3, the asynchronous replica missed the row on the first read even with no added delay. Why, and what are
   two ways to give a user read-your-writes while still sending most reads to replicas?
3. Table 4: asynchronous failover lost 0 rows at 2 ms RTT and 81–90 at 70 ms. Explain the mechanism, and why "0 at
   2 ms" is not a guarantee.
4. What is the right-hand column of Table 4 ("present but never acknowledged"), and what must a client do about it?
5. In §2's frozen-replica experiment, the INSERT returned normally after `pg_cancel_backend()`. What state is the row
   in, and what can go wrong next?
6. In Table 6, the `w: "majority"` client got 1,842 errors and lost nothing, while the `w: 1` client lost 959
   acknowledged writes. Which of CAP's choices did each make? Was the cluster "CP" or "AP"?
7. Why does a `linearizable` read in MongoDB cost a round trip, while a `majority` read does not? Which of the two
   would have returned the stale 0 from m1 in Table 5?
8. With $N = 3$, which $(R, W)$ pairs satisfy $R + W > N$? Name two ways a leaderless store with $R = W = 2$ can still
   return a value that is not the latest write.
9. Table 8: why did `mod N` move 80% of keys, and why did a ring with one point per node give one node 2.4 times its
   share? What do virtual nodes and fixed slots each change?
10. A service asks 64 shards in parallel for every request. Each shard has p99 = 10 ms and p50 = 1 ms. Roughly what
    share of requests take at least 10 ms? What can you change?
11. Table 9: why does hashing user ids cut $1 - 1/P$ of the edges, and why did splitting by city not make 3-hop
    queries local?
12. Your team plans a PostgreSQL primary in Singapore with a synchronous replica in Tokyo "for safety". Using Figure 2,
    what will a request that commits five times cost, and what would you propose instead?

<details>
<summary>Answers</summary>

1. **`local`: the primary's disk failing, or a failover before the replica received the WAL** — the commit waited only
   for the primary's own flush; it is the grey bar, flat at about 0.4 ms whatever the distance. **`on`: only losing
   both disks** — the commit waited for the replica's flush too; it is the blue bar, which grows to 72 ms at 70 ms
   RTT, one round trip plus the replica's flush (§2, Table 2).
2. **Because the client's next query is faster than replication.** The commit returns after the primary's flush; the
   WAL then has to reach the replica and be replayed, which took 0.35 ms on one machine, while the client's next query
   arrived within a few hundredths of a millisecond. Two fixes: (a) send a user's reads to the primary for a short
   window after they write; (b) record `pg_current_wal_lsn()` after the commit and read from a replica only when its
   `pg_last_wal_replay_lsn()` has passed that position, otherwise use the primary. `remote_apply` also works, but makes
   every commit pay a round trip (§2).
3. **Failover keeps only what the replica had received.** The last commits before the kill had been acknowledged by
   the primary but were still travelling to the replica, 35 ms away; they were lost, 81–90 rows, about 13 ms of
   commits at 6,500 per second (some queued packets still left while Docker tore the container down). At 2 ms the
   window was about 1 ms, and everything in it got through before the kill took effect. With more load, a slower
   replica disk, or replay falling behind, the lag grows to seconds and so does the loss (§2, Table 4).
4. **In-doubt commits: committed on the replica (and now the new primary), but the reply never reached the client**,
   because the primary died between replicating and replying. The client saw a connection error. It must not assume
   failure: a blind retry inserts a duplicate. Make the write idempotent (an idempotency key with a unique constraint,
   Ch2 §4) and retry, or look the write up before retrying (§2).
5. **Committed on the primary only.** The cancel ended the wait for the replica but cannot undo a local commit, so the
   row is visible on the primary and absent on the frozen replica, and the client saw success with only a WARNING. If
   the primary now dies and the replica is promoted, the acknowledged row is lost: exactly what synchronous replication
   was meant to prevent. Also note `statement_timeout` did not fire at all; the wait is outside it (§2).
6. **`w: "majority"` chose consistency** (refused while it could not reach a majority), **`w: 1` chose availability**
   (answered, and its writes were rolled back). The cluster was neither: CAP is decided per operation by the client's
   settings, and during the 11-second election no one could write at all. That is the argument for asking "what does
   this operation do during a partition" instead of labelling the database (§3, §6).
7. **A `linearizable` read must prove the node is still primary**, so it confirms with a majority (a round trip)
   before answering. A `majority` read returns the newest data that a majority had stored as far as this node knows,
   which needs no round trip, and on a deposed primary that can be old. So a `majority` read on m1 could have returned
   0; a `linearizable` read on m1 would have failed or timed out instead (§3, §4).
8. **(1, 3), (2, 2), (3, 1), and any with larger values, such as (2, 3) or (3, 3).** Two ways to still read old data:
   two concurrent writes resolved by last write wins, where clock skew lets the older one win; a sloppy quorum during a
   failure, where the write went to substitute nodes that the read set does not include. Others: a write that failed
   (reached fewer than $W$) but was not undone and is seen by some reads and not others (§4).
9. **`mod N` changes almost every key's remainder when $N$ changes**: going from 4 to 5 keeps a key in place only if
   $h \bmod 4 = h \bmod 5$, which is true for about one key in five. **One point per node** gives arcs of random
   length, so one node can own a much larger arc. **Virtual nodes** give each node many small arcs, which average out
   and let a new node take a little from everyone. **Fixed slots** decouple keys from nodes: keys map to slots once,
   and only whole slots move, chosen to balance load (§5, Table 8).
10. **About half.** The chance that none of 64 shards hits its 1% slow case is $0.99^{64} \approx 0.53$, so about 47%
    of requests wait for at least one shard's p99, 10 ms. Changes: avoid the fan-out (a partition key or global index
    that sends the query to one shard); hedge (send a backup request to another replica after, say, the p95);
    tolerate partial answers where the product allows; reduce the shards' tail itself (§5, Figure 4).
11. **Hashing places each user independently**, so an edge's two ends share a machine with probability $1/P$. City
    partitioning keeps the local half of the edges local, but the other half point at popular accounts in any city, and
    three hops reach hundreds of users across most cities, so the query still touched 15 of 16 machines and read 65% of
    neighbour lists remotely. It also inherited the city sizes' skew: 3.6 times the average load on one machine (§5,
    Table 9).
12. **About 360 ms of waiting per request**: each synchronous commit costs one 70 ms round trip plus a flush, about
    72 ms in Figure 2, so five cost about 0.36 s. Propose: a synchronous standby in another zone of the Singapore region
    (1–2 ms per commit, no lost commits if a zone fails), plus an asynchronous replica in Tokyo for disaster recovery,
    with the region-loss RPO, about the replication lag, written down and accepted (§2, §7, Table 11).

</details>

---

## 10. Optional: get your hands dirty (60 min)

Everything runs in Docker on one machine. Build the two images (PostgreSQL and MongoDB with `iproute2` added, so
`tc netem` can shape traffic between containers), then run the scripts:

```bash
python -m venv .venv && .venv/bin/pip install psycopg[binary] pymongo numpy matplotlib
cd diagrams/04-dist-data
docker build -t dist-pg18 -f Dockerfile.pg .
docker build -t dist-mongo82 -f Dockerfile.mongo .
../../.venv/bin/python pg_repl.py          # §2, about 8 minutes
../../.venv/bin/python mongo_partition.py  # §3, about 4 minutes
../../.venv/bin/python partition_sim.py    # §5; part C needs §3's graph-pg container
```

To keep a cluster running for your own experiments, start one from a Python shell:
`from pg_repl import *; start_cluster()` (primary on port 55501, replica on 55502) or
`from mongo_partition import *; start_set()` (ports 57011–57013). `net.shape()` adds delay or cuts links.

**1. Watch the lag.** With the PostgreSQL pair running and `net.shape_all(["pg-a", "pg-b"], 35)`, run a loop of inserts
on the primary and, on the primary, `SELECT write_lag, flush_lag, replay_lag FROM pg_stat_replication`. Then start a
long query on the replica, and on the primary delete and `VACUUM` the rows it reads: replay must wait for the query,
`replay_lag` grows, and after `max_standby_streaming_delay` (30 s) the replica cancels your query.

**2. Fill the disk with a slot.** Stop the replica (`docker stop pg-b`) and insert a few million rows on the primary.
Watch `SELECT slot_name, pg_size_pretty(pg_current_wal_lsn() - restart_lsn) FROM pg_replication_slots` grow. What
would `max_slot_wal_keep_size = '1GB'` change, and what does it cost the replica?

**3. Two replicas, `ANY 1`.** Add a third container as a second replica and set
`synchronous_standby_names = 'ANY 1 (*)'`. Freeze one replica: do commits still return? Freeze both?

**4. Minority reads.** In the MongoDB set, cut off a *secondary* instead of the primary. Read from it with
`readPreference: secondary` while writing on the primary. How stale does it get, and what does
`maxStalenessSeconds` do?

**5. Your own sharding.** In `partition_sim.py`, change part A to go from 10 nodes to 11. What share moves under each
scheme? Then add a hot key that receives 10% of all requests: which scheme helps?

When you are done: `docker rm -f pg-a pg-b m1 m2 m3 && docker network rm distnet`.

---

## 11. Applied — captured from our session Q&A

*(The session, 2026-12-04. One question: production databases at work run "in several availability zones"; what
exactly are their settings? Reading the live configuration answered it, and found a surprise: of two products built
from the same template, only one database had a standby in another zone. The other was a single instance in one
zone, and the database subnet group listing two zones had made it look like two. The answer below uses Amazon's
documentation for the guarantees and three production instances' CloudWatch metrics for the cost. Product names,
accounts and network details are left out because this repository is public. Data:
`diagrams/04-dist-data/rds-write-latency.csv`.)*

### 11a. Four managed shapes, in §2's terms

Amazon RDS (Relational Database Service) for PostgreSQL offers four deployment options, named by how many availability
zones (AZs) they span. Each is one of §2's settings, chosen for you and given a product name:

**Table 12** — Amazon RDS for PostgreSQL deployment options in §2's terms (AWS documentation, read 2026-12-04).

| Option | Copies, zones | How a commit is replicated | Can the copies serve reads? | Failover | A failover loses |
|---|---|---|---|---|---|
| **Single-AZ** instance | 1, one zone | not replicated; backups only | — | none: AWS restarts or replaces the instance, or you restore from a backup | everything since the last restorable point, if you must restore |
| **Multi-AZ DB instance** | 2, two zones | **synchronous, at the block level**: each write to the primary's EBS (Elastic Block Store) volume is mirrored to the standby's volume before it completes. PostgreSQL itself has no replica and does not know | **no**, the standby is hidden | automatic, "typically 60–120 seconds"; the DNS name moves to the standby, and clients must reconnect | nothing committed (Table 4, synchronous rows) |
| **Multi-AZ DB cluster** | 3, three zones | PostgreSQL's own replication, **semi-synchronous**: a commit waits for at least one of the two readers, which is §2's `ANY 1` | **yes**, through a reader endpoint, with Table 3's staleness | automatic, "typically under 35 seconds" | nothing committed |
| **Read replica** | 1 extra per replica; any zone or another region | **asynchronous** | yes, stale by design | **manual**: you promote it, and it reboots | the replication lag (Table 4, asynchronous rows) |

**Aurora**, Amazon's own PostgreSQL-compatible engine, is a fifth design. Its storage layer keeps six copies across
three zones, so the storage is replicated whether or not you add instances, and up to 15 read replicas read that same
storage instead of keeping their own copy. AWS gives its failover as "typically restored in less than 60
seconds, and often less than 30 seconds".

The Multi-AZ DB instance is the shape most teams mean by "Multi-AZ". Two details follow from the block-level design.
The standby is not a PostgreSQL replica, so it cannot answer queries, and `pg_stat_replication` on the primary shows
nothing. And because the copying happens below the database, it covers everything the database writes: the WAL, the
data files, and the temporary files of a large sort.

### 11b. The price of waiting, in production

§2 measured a synchronous commit at one extra round trip, about 2.8 ms at 2 ms between zones (Figure 2). The block-level
mirror should show the same cost at the disk. CloudWatch's `WriteLatency` metric reports the average time of one disk
write, and three production instances in one account and region, all on the same gp3 (general-purpose solid-state drive, third
generation) storage at 3,000 IOPS (input/output operations per second), give a direct comparison:

![A strip plot on a log scale of hourly average disk write latency for three production PostgreSQL instances, over hours with 1 to 3 write operations per second. Single-AZ db.t4g.micro: points between about 0.4 and 0.9 ms, median 0.56 ms over 326 hours. Multi-AZ instance A, db.t3.micro: points between about 2.4 and 3.4 ms, median 2.88 ms over 336 hours. Multi-AZ instance B, db.t3.micro: points between about 4.2 and 9.6 ms, median 5.73 ms over 336 hours.](diagrams/04-dist-fig5.svg)

**Figure 5** — average latency of one disk write per hour, for hours with 1 to 3 writes per second, 2026-11-20 to
2026-12-04 (`rds-write-latency.csv`).

**Table 13** — the same hours as Figure 5.

| Instance | Deployment | Hours | Median write latency | 90th percentile |
|---|---|---|---|---|
| single-az | Single-AZ, db.t4g.micro | 326 | 0.56 ms | 0.67 ms |
| multi-az-a | Multi-AZ DB instance, db.t3.micro | 336 | 2.88 ms | 3.15 ms |
| multi-az-b | Multi-AZ DB instance, db.t3.micro | 336 | 5.73 ms | 6.68 ms |

**A Multi-AZ instance's disk writes took 5 to 10 times as long.** The two groups do not overlap at all. The gap, 2.3
to 5 ms, is a round trip to another zone plus a write on the standby's volume, which is what the documentation means by
"increased write and commit latency compared to a Single-AZ deployment". Every commit flushes the WAL, which is at least
one disk write, so a commit pays it too.

Read the numbers for their size, not their decimals. This is an observation, not an experiment: the instance classes
differ (Graviton t4g against Intel t3), the workloads differ, and an hourly average hides the spread within the hour.
The two Multi-AZ instances differ from each other by a factor of two, which no setting explains; their zone pairs and
write sizes differ. What survives every caveat is the sign and the order of magnitude, and they match §2.

For most web applications this cost is invisible. A request that commits once pays a few milliseconds; a batch job
that commits 10,000 rows one at a time pays 20 to 50 seconds more. Batching commits (Ch2 §1) matters more on a
Multi-AZ instance than on a single one.

### 11c. How to read what you actually have

The setting that matters is on the instance, not on its network. A DB subnet group must list subnets in at least two
zones even for a Single-AZ instance, so "the database is in two zones' subnets" says nothing about copies. Ask the
instance:

```bash
aws rds describe-db-instances --query 'DBInstances[].{id:DBInstanceIdentifier,
  multiAZ:MultiAZ, zone:AvailabilityZone, standbyZone:SecondaryAvailabilityZone,
  replicas:ReadReplicaDBInstanceIdentifiers, backupDays:BackupRetentionPeriod}'
aws rds describe-db-clusters --query 'DBClusters[].{id:DBClusterIdentifier,
  engine:Engine, members:DBClusterMembers[].DBInstanceIdentifier}'
```

`MultiAZ: true` with a `SecondaryAvailabilityZone` is a Multi-AZ DB instance. `MultiAZ: false` with no replicas is
one copy. A Multi-AZ DB cluster or an Aurora cluster appears in the second command. If the database is defined in
infrastructure code (CDK, the AWS Cloud Development Kit, or Terraform), the same answer is one flag, `multi_az`, in
the file per environment, and it is worth reading in the code review that copies a template from one product to
another, because a template copied with one value changed looks identical at a glance.

### 11d. Switching it on

Changing a Single-AZ instance to Multi-AZ needs no downtime. AWS takes a snapshot of the instance's EBS volumes,
builds the standby's volumes from it, and turns on the block-level mirror; the instance shows `modifying`, then
`available` again while the new volumes finish loading in the background. Writes slow down while that happens, and
AWS's own advice for a busy production database is to avoid the in-place change: create a read replica, make the
replica Multi-AZ, then promote it. For a small database with idle hours, the in-place change in a quiet hour is the
usual choice.

The bill roughly doubles for the instance and its storage, and AWS notes that write I/O "will double", because every
write now happens on two volumes. Against that, the recovery point objective (RPO, how much recent data a failure may
lose) for a machine or zone failure goes from minutes to zero, and the recovery time objective (RTO, how long the
database may be down) from "until someone restores it" to one or two minutes, unattended.

### 11e. What Multi-AZ does not protect against

- **Your own mistakes.** A `DROP TABLE` or a bad migration is mirrored to the standby within the same write.
  Point-in-time recovery from backups is the protection, and it is separate: check the retention period, and restore
  one to a scratch instance once to know it works.
- **The region.** Both zones are in one region, within about 100 km of each other. Surviving a regional outage needs
  a cross-region read replica or snapshots copied to another region (§7, Table 11's "several continents" row).
- **Dropped connections.** A failover breaks every open connection. The application must reconnect, and a commit that
  was in flight is in doubt (§2, Table 4's right-hand column), so the retry needs Ch2 §4's idempotency key. A client
  that caches DNS answers for longer than the record's lifetime keeps connecting to the old primary; AWS's guidance is
  a cache time of no more than 60 seconds, which matters mainly for Java applications.
- **A slow primary.** The standby is a spare, not extra capacity. Reads that overload the primary need read replicas or
  a Multi-AZ DB cluster's readers, with §2's staleness rules.

---

## Key terms (English · 大陆 简体 · 台灣 繁體)

| English | 大陆 (简体) | 台灣 (繁體) | Note |
|---|---|---|---|
| Replication | 复制 | 複寫 / 複製 | ⚠ 复制 ↔ **複寫** in database usage |
| Replica | 副本 | 複本 | ⚠ 副本 ↔ **複本** |
| Partitioning / sharding | 分区 / 分片 | 分割 / 分片 | ⚠ 分区 ↔ **分割** |
| Leader / primary | 主节点 | 主節點 / 主要節點 | |
| Follower / secondary | 从节点 | 次要節點 / 從節點 | ⚠ |
| Failover | 故障转移 | 容錯移轉 / 故障轉移 | ⚠ 转移 ↔ **移轉** |
| Network partition | 网络分区 | 網路分割 | ⚠ 网络 ↔ **網路** |
| Consistency | 一致性 | 一致性 | |
| Availability | 可用性 | 可用性 | |
| Partition tolerance | 分区容错性 | 分割容忍度 | ⚠ |
| Linearizability | 线性一致性 | 線性一致性 | |
| Eventual consistency | 最终一致性 | 最終一致性 | |
| Causal consistency | 因果一致性 | 因果一致性 | |
| Consensus | 共识 | 共識 | |
| Election | 选举 | 選舉 | |
| Quorum | 法定人数 / 仲裁 | 法定人數 / 仲裁 | |
| Split brain | 脑裂 | 腦裂 | |
| Consistent hashing | 一致性哈希 | 一致性雜湊 | ⚠ 哈希 ↔ **雜湊** |
| Virtual node | 虚拟节点 | 虛擬節點 | |
| Hot spot | 热点 | 熱點 | |
| Scatter-gather | 分散-聚合 | 分散-聚集 | |
| Tail latency | 尾延迟 | 尾端延遲 | ⚠ |
| Two-phase commit | 两阶段提交 | 兩階段提交 / 二階段認可 | ⚠ |
| Rollback | 回滚 | 回滾 / 復原 | ⚠ |
| Replication lag | 复制延迟 | 複寫延遲 | |

---

## References

- PostgreSQL 18 documentation — *Write Ahead Log: `synchronous_commit`* —
  <https://www.postgresql.org/docs/18/runtime-config-wal.html> · *Log-shipping standby servers: synchronous replication* —
  <https://www.postgresql.org/docs/18/warm-standby.html> · *Replication: `synchronous_standby_names`* —
  <https://www.postgresql.org/docs/18/runtime-config-replication.html>
- MongoDB documentation — *Replica set elections* — <https://www.mongodb.com/docs/manual/core/replica-set-elections/> ·
  *Write concern* — <https://www.mongodb.com/docs/manual/reference/write-concern/> · *Read concern* —
  <https://www.mongodb.com/docs/manual/reference/read-concern/> · *Rollbacks during replica set failover* —
  <https://www.mongodb.com/docs/manual/core/replica-set-rollbacks/>
- S. Gilbert, N. Lynch — *Brewer's conjecture and the feasibility of consistent, available, partition-tolerant web
  services* (ACM SIGACT News, 2002) — <https://dl.acm.org/doi/10.1145/564585.564601>
- E. Brewer — *CAP twelve years later: how the "rules" have changed* (IEEE Computer, 2012) —
  <https://www.infoq.com/articles/cap-twelve-years-later-how-the-rules-have-changed/>
- D. Abadi — *Consistency tradeoffs in modern distributed database system design* (IEEE Computer, 2012) —
  <https://www.cs.umd.edu/~abadi/papers/abadi-pacelc.pdf>
- M. Kleppmann — *Please stop calling databases CP or AP* (2015) —
  <https://martin.kleppmann.com/2015/05/11/please-stop-calling-databases-cp-or-ap.html>
- G. DeCandia et al. — *Dynamo: Amazon's highly available key-value store* (SOSP 2007) —
  <https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf>
- D. Ongaro, J. Ousterhout — *In search of an understandable consensus algorithm* (Raft, USENIX ATC 2014) —
  <https://raft.github.io/raft.pdf>
- J. Dean, L. A. Barroso — *The tail at scale* (Communications of the ACM, 2013) —
  <https://research.google/pubs/the-tail-at-scale/>
- D. Karger et al. — *Consistent hashing and random trees* (STOC 1997) — <https://dl.acm.org/doi/10.1145/258533.258660>
- GitHub — *October 21 post-incident analysis* (2018) — <https://github.blog/news-insights/company-news/oct21-post-incident-analysis/>
- Jepsen analyses — <https://jepsen.io/analyses>
- Redis Cluster specification (hash slots) — <https://redis.io/docs/latest/operate/oss_and_stack/reference/cluster-spec/>
- M. Kleppmann — *Designing Data-Intensive Applications* (O'Reilly, 2017), chapters 5 (replication), 6 (partitioning)
  and 9 (consistency and consensus)

### What's next

**M03 Ch4 — Efficiency.** Ch3 compared data models and then spread them over machines. Ch4 returns to one database
and asks how to make it do less work: reading query plans for cost, indexes that pay for themselves, batching, caching
and connection pooling, and measuring before tuning. Many of this chapter's surprises (Neo4j's fixed cost per call,
§3's planner trap, scatter-gather's tail) were efficiency questions in disguise.
