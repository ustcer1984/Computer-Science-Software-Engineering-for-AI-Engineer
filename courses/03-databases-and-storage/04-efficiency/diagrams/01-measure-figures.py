#!/usr/bin/env python3
"""Figures for M03 Ch4 §1 — measuring before tuning.

Measurements: PostgreSQL 18.6 in Docker on one laptop, 2026-12-04. Raw data and method in 01-measure-data/.

01-measure-fig2.svg (statements.csv): the baseline run's statements ranked three ways — total, mean, calls.
01-measure-fig3.svg (statements.csv, requests.csv.gz): the same 100,000 requests seen from the server and from the
    client, before and after each of two changes.
01-measure-fig4.svg (nplus1.csv): one ORM request, four loading strategies, against client-to-database round-trip time.
01-measure-fig5.svg (requests.csv.gz): latency distribution of the summary endpoint, with mean, p50, p99 marked.
01-measure-fig6.svg (explain-cache.csv): two queries in three cache states, I/O time against the rest.
01-measure-fig7.svg (waits-scenarios.csv): wait-event profiles of four workloads.

Run:  python 01-measure-figures.py
"""
import csv
import gzip
import os
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "01-measure-data")
INK, GREY, LIGHT = "#1b2430", "#64748b", "#cbd5e1"
GREEN, BLUE, ORANGE, RED, PURPLE, TEAL = "#047857", "#1d4ed8", "#c2410c", "#b91c1c", "#7c3aed", "#0f766e"
plt.rcParams.update({"font.size": 10.5, "axes.edgecolor": GREY, "axes.labelcolor": INK, "xtick.color": INK,
                     "ytick.color": INK, "axes.spines.top": False, "axes.spines.right": False,
                     "svg.fonttype": "path"})


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, name), format="svg", bbox_inches="tight")
    plt.close(fig)


def rows(name):
    opener = gzip.open if name.endswith(".gz") else open
    return list(csv.DictReader(opener(os.path.join(DATA, name), "rt")))


STMT_COLOR = {
    "product sales by product_id": RED,
    "report: revenue by category and month": PURPLE,
    "summary: all orders of a user": ORANGE,
    "history: items of one order (N+1)": BLUE,
    "history: items, one batch": TEAL,
    "history: 10 latest orders": "#60a5fa",
    "profile: user by id": GREY,
}

# Figure 2: ranking the baseline statements by total time, mean time and calls
st = [r for r in rows("statements.csv") if r["run"] == "baseline"]
fig, ax = plt.subplots(1, 3, figsize=(14, 3.9), sharey=True)
srt = sorted(st, key=lambda r: float(r["total_ms"]))          # one row order for all three panels: by total time
for a, (key, title, fmt, scale) in zip(ax, [
        ("total_ms", "(a) total execution time, s  — what it cost the server", "{:,.1f} s", 1e-3),
        ("mean_ms", "(b) mean time per call, ms (log)  — what feels slow", "{:,.4g} ms", 1),
        ("calls", "(c) calls (log)  — what runs most often", "{:,.0f}", 1)]):
    ys = [float(r[key]) * scale for r in srt]
    rank = {v: i + 1 for i, v in enumerate(sorted(ys, reverse=True))}
    a.barh(range(len(srt)), ys, color=[STMT_COLOR[r["statement"]] for r in srt])
    a.set_yticks(range(len(srt)))
    a.set_yticklabels([r["statement"] for r in srt], fontsize=9)
    a.set_title(title, loc="left", fontsize=9.5, color=INK)
    if key != "total_ms":
        a.set_xscale("log")
    for i, y in enumerate(ys):
        a.text(y * (1.12 if key != "total_ms" else 1) + (0.4 if key == "total_ms" else 0), i,
               f"{fmt.format(y)}   #{rank[y]}", va="center", fontsize=8.5, color=INK)
    a.set_xlim(right=(max(ys) * (60 if key != "total_ms" else 1.35)))
ax[0].set_xlabel("seconds of execution, 100,000 requests")
ax[1].set_xlabel("ms per call")
ax[2].set_xlabel("calls")
save(fig, "01-measure-fig2.svg")

# Figure 3: server time by statement vs client time by endpoint, three runs
runs = ["baseline", "index", "index+batch"]
run_label = {"baseline": "baseline", "index": "+ index on\nproduct_id", "index+batch": "+ index\n+ batched items"}
allst = rows("statements.csv")
req = rows("requests.csv.gz")
client = defaultdict(float)
for r in req:
    client[(r["run"], r["endpoint"])] += float(r["latency_us"]) / 1e6
fig, ax = plt.subplots(1, 2, figsize=(13, 4.6), sharey=True)
order = list(STMT_COLOR)
for j, run in enumerate(runs):
    left = 0
    for s in order:
        v = sum(float(r["total_ms"]) / 1e3 for r in allst if r["run"] == run and r["statement"] == s)
        if v:
            ax[0].barh(j, v, left=left, color=STMT_COLOR[s], label=s if j == 0 or s.endswith("batch") else None,
                       edgecolor="white", linewidth=0.5)
            left += v
    ax[0].text(left + 0.6, j, f"{left:.1f} s", va="center", fontsize=9, color=INK)
EP_COLOR = {"product_sales": RED, "report": PURPLE, "summary": ORANGE, "history": BLUE, "profile": GREY}
EP_LABEL = {"product_sales": "product sales", "report": "report", "summary": "summary",
            "history": "history (orders + items)", "profile": "profile"}
for j, run in enumerate(runs):
    left = 0
    for e in ["product_sales", "report", "summary", "history", "profile"]:
        v = client[(run, e)]
        ax[1].barh(j, v, left=left, color=EP_COLOR[e], label=EP_LABEL[e] if j == 0 else None, edgecolor="white",
                   linewidth=0.5)
        if e == "history":
            ax[1].text(left + v / 2, j, f"{v:.1f} s", va="center", ha="center", fontsize=8.5, color="white")
        left += v
    ax[1].text(left + 0.8, j, f"{left:.1f} s", va="center", fontsize=9, color=INK)
ax[0].set_yticks(range(3))
ax[0].set_yticklabels([run_label[r] for r in runs])
ax[0].invert_yaxis()
ax[0].set_title("(a) server: execution time by statement (pg_stat_statements)", loc="left", fontsize=9.5)
ax[1].set_title("(b) client: wall-clock time by endpoint, summed over requests", loc="left", fontsize=9.5)
ax[0].set_xlabel("seconds")
ax[1].set_xlabel("seconds")
ax[0].set_xlim(0, 55)
ax[1].set_xlim(0, 85)
ax[0].legend(frameon=False, fontsize=7.8, loc="lower right")
ax[1].legend(frameon=False, fontsize=7.8, loc="lower right")
save(fig, "01-measure-fig3.svg")

# Figure 4: N+1 against round-trip time
n1 = rows("nplus1.csv")
strategies = [("lazy", "lazy loading (ORM default): 11 statements", RED),
              ("selectin", "selectinload: 2 statements", ORANGE),
              ("joined", "joinedload: 1 statement", BLUE),
              ("raw join", "hand-written JOIN: 1 statement", GREEN)]
rtts = sorted({float(r["rtt_ms"]) for r in n1})
fig, ax = plt.subplots(figsize=(8.6, 4.8))
for key, label, color in strategies:
    med = [np.median([float(r["latency_ms"]) for r in n1 if r["strategy"] == key and float(r["rtt_ms"]) == t])
           for t in rtts]
    slope = np.polyfit(rtts, med, 1)[0]
    ax.plot(rtts, med, "o-", color=color, label=f"{label}  — slope {slope:.1f} round trips")
    dy = {"joined": 1.6, "raw join": -1.6}.get(key, 0)
    ax.text(rtts[-1] + 0.12, med[-1] + dy, f"{med[-1]:.0f} ms", va="center", fontsize=9, color=color)
ax.set_xlabel("added round-trip time between client and database, ms  (0 = localhost)")
ax.set_ylabel("p50 time for one request, ms")
ax.set_xticks(rtts)
ax.set_xlim(-0.2, 5.8)
ax.axvspan(0.5, 2, color=LIGHT, alpha=0.35, lw=0)
ax.text(1.25, 48, "same cloud region", ha="center", fontsize=8.5, color=GREY)
ax.legend(frameon=False, fontsize=8.5, loc="upper left")
save(fig, "01-measure-fig4.svg")

# Figure 5: summary endpoint latency distribution
lat = np.array([float(r["latency_us"]) / 1e3 for r in req if r["run"] == "index" and r["endpoint"] == "summary"])
power = np.array([r["power_user"] == "1" for r in req if r["run"] == "index" and r["endpoint"] == "summary"])
fig, ax = plt.subplots(figsize=(9, 4.4))
bins = np.logspace(np.log10(0.05), np.log10(30), 70)
ax.hist([lat[~power], lat[power]], bins=bins, stacked=True, color=[BLUE, ORANGE],
        label=[f"ordinary users ({(~power).sum():,} requests)", f"power users ({power.sum():,} requests, 2 %)"])
ax.set_xscale("log")
ax.set_yscale("log")
marks = [("p50", np.percentile(lat, 50), GREEN), ("mean", lat.mean(), INK), ("p99", np.percentile(lat, 99), RED),
         ("p99.9", np.percentile(lat, 99.9), PURPLE)]
for i, (name, v, color) in enumerate(marks):
    ax.axvline(v, color=color, lw=1.4, ls="--")
    ax.text(v * 1.06, 6000 / (2.2 ** i), f"{name} {v:.2f} ms", color=color, fontsize=9)
ax.set_xlabel("client-side latency of one summary request, ms (log)")
ax.set_ylabel("requests (log)")
ax.legend(frameon=False, fontsize=8.5, loc="center", bbox_to_anchor=(0.6, 0.45))
save(fig, "01-measure-fig5.svg")

# Figure 6: EXPLAIN in three cache states
ec = rows("explain-cache.csv")
fig, ax = plt.subplots(1, 2, figsize=(12, 3.9))
for a, (q, title) in zip(ax, [("summary", "(a) summary for one power user: 20,000 rows on 7,312 scattered pages"),
                              ("scan", "(b) sum over all of order_items: sequential scan of 41,148 pages")]):
    states = ["warm", "os-warm", "cold"]
    for j, s in enumerate(states):
        rr = [r for r in ec if r["query"] == q and r["state"] == s]
        tot = np.median([float(r["execution_ms"]) for r in rr])
        io = np.median([float(r["io_read_ms"]) for r in rr])
        hit = int(np.median([int(r["shared_hit_blocks"]) for r in rr]))
        rd = int(np.median([int(r["shared_read_blocks"]) for r in rr]))
        a.barh(j, io, color=RED, label="I/O read time (track_io_timing)" if j == 0 else None)
        a.barh(j, tot - io, left=io, color=BLUE, label="everything else" if j == 0 else None)
        a.text(tot * 1.02, j, f"{tot:.0f} ms   hit={hit:,} read={rd:,}", va="center", fontsize=8.5, color=INK)
    a.set_yticks(range(3))
    a.set_yticklabels(["warm: in shared\nbuffers", "os-warm: restarted,\nin OS page cache",
                       "cold: restarted,\npage cache dropped"], fontsize=8.5)
    a.invert_yaxis()
    a.set_title(title, loc="left", fontsize=9.5)
    a.set_xlabel("execution time, ms (median of 5)")
    a.set_xlim(0, max(float(r["execution_ms"]) for r in ec if r["query"] == q) * 1.75)
ax[0].legend(frameon=False, fontsize=8.5, loc="upper right")
save(fig, "01-measure-fig6.svg")

# Figure 7: wait-event profiles
ws = rows("waits-scenarios.csv")
scen = ["hot row", "spread, commit", "spread, no wait", "reads"]
cats = [("Lock:transactionid", "Lock: transactionid (waiting for another transaction to end)", RED),
        ("Lock:tuple", "Lock: tuple (queued for the row lock)", "#f87171"),
        ("LWLock:WALWrite", "LWLock: WALWrite (waiting for another session's WAL flush)", ORANGE),
        ("IO:WalSync", "IO: WalSync (flushing the WAL to disk)", "#fdba74"),
        ("CPU (no wait event)", "no wait event (running on the CPU)", BLUE),
        ("Client:ClientRead", "Client: ClientRead (waiting for the client)", GREY)]
fig, ax = plt.subplots(figsize=(11, 3.6))
for j, s in enumerate(scen):
    rr = {r["wait"]: float(r["share_pct"]) for r in ws if r["scenario"] == s}
    rate = int(next(r["statements_per_s"] for r in ws if r["scenario"] == s))
    left = 0
    for k, label, color in cats:
        v = rr.get(k, 0.0)
        ax.barh(j, v, left=left, color=color, label=label if j == 0 else None, edgecolor="white", linewidth=0.5)
        left += v
    ax.barh(j, 100 - left, left=left, color=LIGHT, label="other" if j == 0 else None)
    ax.text(101.5, j, f"{rate:,} statements/s", va="center", fontsize=9, color=INK)
ax.set_yticks(range(len(scen)))
ax.set_yticklabels(["hot row: 16 sessions\nupdate row 1",
                    "spread: random rows,\nsynchronous_commit = on", "spread: random rows,\nsynchronous_commit = off",
                    "reads: one user\nby primary key"], fontsize=8.5)
ax.invert_yaxis()
ax.set_xlim(0, 100)
ax.set_xlabel("share of sampled active-session time, %  (pg_stat_activity every 10 ms)")
ax.legend(frameon=False, fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.25), ncol=2)
save(fig, "01-measure-fig7.svg")
print("done")
