#!/usr/bin/env python3
"""Figures for M03 Ch3 §4 — distribution: replication, partitioning, CAP and PACELC.

Measurements: PostgreSQL 18 (primary + streaming replica) and MongoDB 8.2 (three-node replica set) in Docker on one
laptop, 2026-12-01, with tc netem adding one-way delay between database containers only. Raw data and method in
04-dist-data/.

04-dist-fig2.svg (pg-commit.csv, mongo-latency.csv): what waiting for a replica costs per write, by round-trip time.
04-dist-fig3.svg (scatter.csv): scatter-gather — p50 and p99 of a query that waits for the slowest of n shards.
04-dist-fig5.svg (rds-write-latency.csv): §11 — hourly write latency of three production Amazon RDS for PostgreSQL
    instances, one Single-AZ and two Multi-AZ, CloudWatch 2026-11-20 to 2026-12-04.

Run:  python 04-dist-figures.py
"""
import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "04-dist-data")
INK, GREY = "#1b2430", "#64748b"
GREEN, BLUE, ORANGE, RED, PURPLE = "#047857", "#1d4ed8", "#c2410c", "#b91c1c", "#7c3aed"
plt.rcParams.update({"font.size": 10.5, "axes.edgecolor": GREY, "axes.labelcolor": INK, "xtick.color": INK,
                     "ytick.color": INK, "axes.spines.top": False, "axes.spines.right": False,
                     "svg.fonttype": "path"})


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, name), format="svg", bbox_inches="tight")
    plt.close(fig)


def rows(name):
    return list(csv.DictReader(open(os.path.join(DATA, name))))


# Figure 2: commit / write latency against round-trip time, PostgreSQL levels and MongoDB write concerns
pg = rows("pg-commit.csv")
mg = rows("mongo-latency.csv")
rtts = sorted({int(r["rtt_ms"]) for r in pg})
fig, ax = plt.subplots(1, 2, figsize=(13, 4.6), sharey=True)
pg_series = [("local", "local (asynchronous replica)", GREY), ("remote_write", "remote_write", ORANGE),
             ("on", "on (replica flushed to disk)", BLUE), ("remote_apply", "remote_apply (replica applied)", RED)]
x = range(len(rtts))
w = 0.2
for i, (lv, label, color) in enumerate(pg_series):
    ys = [float(next(r["p50_ms"] for r in pg if r["synchronous_commit"] == lv and int(r["rtt_ms"]) == t))
          for t in rtts]
    ax[0].bar([j + (i - 1.5) * w for j in x], ys, w, color=color, label=label)
    for j, y in zip(x, ys):
        ax[0].text(j + (i - 1.5) * w, y * 1.15, f"{y:.2g}", ha="center", fontsize=8, color=INK)
ax[0].set_title("(a) PostgreSQL: one-row INSERT, by synchronous_commit", loc="left", fontsize=9.5, color=INK)
mg_series = [("insert w:1", "insert, w:1", GREY), ("insert w:majority", "insert, w:\"majority\"", BLUE),
             ("read local", "read, readConcern local", GREEN),
             ("read linearizable", "read, readConcern linearizable", RED)]
for i, (op, label, color) in enumerate(mg_series):
    ys = [float(next(r["p50_ms"] for r in mg if r["operation"] == op and int(r["rtt_ms"]) == t)) for t in rtts]
    ax[1].bar([j + (i - 1.5) * w for j in x], ys, w, color=color, label=label)
    for j, y in zip(x, ys):
        ax[1].text(j + (i - 1.5) * w, y * 1.15, f"{y:.2g}", ha="center", fontsize=8, color=INK)
ax[1].set_title("(b) MongoDB, three nodes: one insert or one read on the primary", loc="left", fontsize=9.5,
                color=INK)
for a in ax:
    a.set_xticks(list(x))
    a.set_xticklabels([f"{t} ms" for t in rtts])
    a.set_xlabel("round-trip time between database nodes (client next to the primary)")
    a.set_yscale("log")
    a.legend(frameon=False, fontsize=8.5, loc="upper left")
ax[0].set_ylabel("p50 latency, ms (log)")
ax[0].set_ylim(0.02, 1000)
save(fig, "04-dist-fig2.svg")

# Figure 3: scatter-gather tail
sc = rows("scatter.csv")
k = [int(r["fanout"]) for r in sc]
fig, ax = plt.subplots(figsize=(7.5, 4.4))
ax.plot(k, [float(r["p50_ms"]) for r in sc], "o-", color=BLUE, label="p50 of the whole query")
ax.plot(k, [float(r["p99_ms"]) for r in sc], "o-", color=RED, label="p99 of the whole query")
ax.axhline(float(sc[0]["p99_ms"]), color=RED, lw=0.8, ls=":")
ax.text(k[0] * 1.15, float(sc[0]["p99_ms"]) * 0.97, "one shard's p99", ha="left", va="top", fontsize=8.5, color=RED)
ax.set_xscale("log", base=2)
ax.set_xticks(k)
ax.set_xticklabels([str(v) for v in k])
ax.set_xlabel("shards asked in parallel (the query waits for the slowest)")
ax.set_ylabel("latency, ms")
ax.set_ylim(0, None)
ax.legend(frameon=False, loc="upper left")
save(fig, "04-dist-fig3.svg")

# Figure 5 (§11): per-disk-write latency in production, Single-AZ against Multi-AZ, hours with 1-3 write IOPS
import statistics
rl = [r for r in rows("rds-write-latency.csv") if 1 <= float(r["write_iops"]) < 3 and float(r["write_latency_ms"]) > 0]
groups = [("single-az", "Single-AZ\n(db.t4g.micro)", GREEN), ("multi-az-a", "Multi-AZ instance A\n(db.t3.micro)", BLUE),
          ("multi-az-b", "Multi-AZ instance B\n(db.t3.micro)", ORANGE)]
fig, ax = plt.subplots(figsize=(7.5, 3.6))
for i, (key, label, colour) in enumerate(groups):
    v = [float(r["write_latency_ms"]) for r in rl if r["instance"] == key]
    jitter = [i + ((j * 37) % 100 - 50) / 260 for j in range(len(v))]
    ax.scatter(v, jitter, s=7, color=colour, alpha=0.45, linewidths=0)
    m = statistics.median(v)
    ax.plot([m, m], [i - 0.3, i + 0.3], color=INK, lw=1.6)
    ax.text(m * 1.06, i + 0.33, f"median {m:.2f} ms (n={len(v)} h)", fontsize=8.5, color=INK, va="bottom")
ax.set_yticks(range(len(groups)))
ax.set_yticklabels([g[1] for g in groups])
ax.set_ylim(len(groups) - 0.4, -0.6)
ax.set_xscale("log")
ax.set_xlabel("average latency of one disk write in the hour, ms (log) — CloudWatch WriteLatency")
save(fig, "04-dist-fig5.svg")
print("wrote 04-dist-fig2.svg, 04-dist-fig3.svg, 04-dist-fig5.svg")
