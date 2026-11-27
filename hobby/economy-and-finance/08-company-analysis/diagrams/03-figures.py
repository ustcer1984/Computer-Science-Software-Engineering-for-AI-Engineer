#!/usr/bin/env python3
"""Figures for Econ E08 §3 — valuation basics: price against the statements.

Editable source of truth for the committed SVGs (see agent-docs/diagrams.md).

Sources (all pulled 2026-11-28):
  * Company fundamentals: filed Form 10-K figures through the SEC XBRL
    companyfacts API, 10-K facts only, flows filtered to 330-400 day durations,
    latest-filed value per year. USD millions. Share counts: the cover page of
    the latest 10-K or 10-Q (dei:EntityCommonStockSharesOutstanding).
  * Cisco FY2000-FY2007 earnings per share: the FY2000 10-K and the Exhibit 13
    selected financial data of the FY2004 and FY2007 10-Ks; FY2008 onward from
    XBRL. No stock split since March 2000, so all figures are comparable.
  * Share prices: daily closes from Yahoo Finance (split-adjusted, not
    dividend-adjusted). US prices: close of 2026-11-25. SGX prices: close of
    2026-11-25.
  * Singapore banks: DBS 3Q26 trading update; OCBC 3Q26 results press release;
    UOB five-quarter financial highlights (uob.com.sg). Book value per share at
    30 Sep 2026; ROE = nine-month 2026, annualised (UOB: mean of its three
    quarterly annualised figures).

  fig1 — FOUR COMPANIES, THREE MULTIPLES (§2).
  fig2 — WHERE A DCF'S VALUE COMES FROM (§3): (a) the perpetuity multiple
         1/(r-g); (b) a two-stage DCF split into years 1-10 and terminal value.
  fig3 — GROWTH IS WORTH WHAT ITS RETURNS ARE WORTH (§4): justified P/E
         against growth for four returns on equity.
  fig4 — WHAT THE PRICE IMPLIES (§5): reverse-DCF growth against the past
         ten years' growth in earnings per share.
  fig5 — A GOOD BUSINESS AT A BAD PRICE (§6): Cisco FY2000-FY2026.
  fig6 — BANKS PRICED ON BOOK (§7): price-to-book against ROE, with the
         justified line.
"""
import os

import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
import numpy as np

OUT = os.path.dirname(os.path.abspath(__file__))
BASE = "03-valuation-basics"
plt.rcParams.update({
    "font.size": 12, "axes.titlesize": 13, "axes.labelsize": 12,
    "svg.fonttype": "none", "figure.dpi": 100, "text.parse_math": False,
})
C1 = "#1f77b4"; C2 = "#d62728"; C3 = "#2ca02c"; C4 = "#ff7f0e"; C5 = "#9467bd"
GREY = "#555555"

R = 0.09    # discount rate used throughout: 10-year Treasury 4.85% + ~4 points
GT = 0.03   # growth after year 10


def save(fig, n):
    path = os.path.join(OUT, f"{BASE}-fig{n}.svg")
    fig.savefig(path, format="svg", bbox_inches="tight")
    plt.close(fig)
    print("wrote", path)


# ------------------------------------------------------------- the companies
# p = price 2026-11-25; sh = shares (millions, latest cover page); flows are the
# latest fiscal year, balances at that year end, USD millions.
CO = {
    "Walmart": dict(fy="FY2026", p=131.94, sh=7933.746, ni=21893, eps=2.73, oi=29825,
                    da=14203, cfo=41565, capex=26642, debt=6596 + 3542 + 34624, fl=6761,
                    nci=6270, cash=10727, eq=99617, eps10=4.57 / 3),   # 3-for-1 split 2024
    "Costco": dict(fy="FY2026", p=1086.81, sh=443.129, ni=9226, eps=20.76, oi=11685,
                   da=2674, cfo=15817, capex=6435, debt=2248 + 3914, fl=1413,
                   nci=0, cash=20207 + 1094, eq=35803, eps10=5.33),
    "Target": dict(fy="FY2025", p=172.22, sh=452.742, ni=3705, eps=8.13, oi=5117,
                   da=3134, cfo=6562, capex=3727, debt=16456 - 2113, fl=2113,
                   nci=0, cash=5488, eq=16165, eps10=5.31),
    "Microsoft": dict(fy="FY2026", p=489.93, sh=7426.195, ni=133749, eps=17.95, oi=155237,
                      da=34300 + 4700, cfo=182935, capex=115948, debt=40294, fl=66594,
                      nci=0, cash=20935 + 55908, eq=442387, eps10=2.56),
}


def derived(c):
    E = c["p"] * c["sh"]
    EV = E + c["debt"] + c["fl"] + c["nci"] - c["cash"]
    return dict(E=E, EV=EV, pe=c["p"] / c["eps"], ev_ebit=EV / c["oi"],
                ev_ebitda=EV / (c["oi"] + c["da"]), pb=E / c["eq"],
                fcf=c["cfo"] - c["capex"], roe=c["ni"] / c["eq"],
                cagr=(c["eps"] / c["eps10"]) ** 0.1 - 1)


def two_stage(f0, g, n=10, r=R, gt=GT):
    """PV of a cash flow f0 growing at g for n years, then gt for ever."""
    pv = 0.0
    f = f0
    for t in range(1, n + 1):
        f *= 1 + g
        pv += f / (1 + r) ** t
    tv = f * (1 + gt) / (r - gt) / (1 + r) ** n
    return pv, tv


def implied_g(f0, target):
    lo, hi = -0.5, 1.0
    for _ in range(200):
        m = (lo + hi) / 2
        if sum(two_stage(f0, m)) < target:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


# ---------------------------------------------------------------- fig 1
def fig1():
    names = list(CO)
    d = [derived(CO[k]) for k in names]
    keys = [("pe", "P/E (price / earnings per share)", C1),
            ("ev_ebit", "EV / EBIT", C4),
            ("ev_ebitda", "EV / EBITDA", C3)]
    x = np.arange(len(names))
    w = 0.26
    fig, ax = plt.subplots(figsize=(10.5, 4.8))
    for i, (k, lab, col) in enumerate(keys):
        vals = [di[k] for di in d]
        bars = ax.bar(x + (i - 1) * w, vals, w, label=lab, color=col)
        for b, v in zip(bars, vals):
            ax.text(b.get_x() + b.get_width() / 2, v + 0.6, f"{v:.1f}", ha="center",
                    fontsize=10)
    ax.axhline(1 / R, color=GREY, ls="--", lw=1.2, label="no-growth P/E at r = 9%: 11.1")
    ax.set_xticks(x)
    ax.set_xticklabels([f"{k}\n{CO[k]['fy']}" for k in names])
    ax.set_ylabel("multiple (times)")
    ax.set_ylim(0, 60)
    ax.legend(frameon=False, loc="upper right", fontsize=10)
    ax.set_title("Price 25 Nov 2026 against the latest fiscal year in each 10-K")
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, 1)


# ---------------------------------------------------------------- fig 2
def fig2():
    fig, (a, b) = plt.subplots(1, 2, figsize=(12.6, 4.8))
    g = np.linspace(0, 0.085, 400)
    for r, col in [(0.07, C2), (0.08, C4), (0.09, C1), (0.10, C3)]:
        gg = g[g < r - 0.004]
        a.plot(gg * 100, 1 / (r - gg), color=col, lw=2, label=f"r = {r*100:.0f}%")
    a.set_ylim(0, 80)
    a.set_xlabel("growth for ever, g (%)")
    a.set_ylabel("value per 1 of next year's cash flow")
    a.set_title("(a) A perpetuity is worth 1 / (r − g)")
    a.legend(frameon=False)
    a.spines[["top", "right"]].set_visible(False)

    gs = [0.0, 0.05, 0.10, 0.15]
    early, term = [], []
    for gi in gs:
        pv, tv = two_stage(100, gi)
        early.append(pv); term.append(tv)
    x = np.arange(len(gs))
    b.bar(x, early, 0.55, color=C1, label="years 1–10")
    b.bar(x, term, 0.55, bottom=early, color="#9ecae1", label="terminal value (year 11 on)")
    for i in range(len(gs)):
        tot = early[i] + term[i]
        b.text(i, tot + 60, f"{tot:,.0f}\n({term[i]/tot*100:.0f}% terminal)", ha="center",
               fontsize=10)
    b.set_xticks(x)
    b.set_xticklabels([f"{gi*100:.0f}% a year\nfor 10 years" for gi in gs])
    b.set_ylabel("present value (cash flow today = 100)")
    b.set_ylim(0, 5300)
    b.set_title("(b) Two-stage DCF, r = 9%, then 3% for ever")
    b.legend(frameon=False, loc="upper left", fontsize=10)
    b.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    save(fig, 2)


# ---------------------------------------------------------------- fig 3
def fig3():
    fig, ax = plt.subplots(figsize=(10.0, 5.0))
    g = np.linspace(0, 0.075, 300)
    for roe, col in [(0.06, C2), (0.09, GREY), (0.15, C4), (0.30, C1)]:
        pe = (1 - g / roe) / (R - g)
        lab = f"ROE = {roe*100:.0f}%" + ("  (= r: growth adds nothing)" if roe == R else "")
        ax.plot(g * 100, pe, color=col, lw=2.2, label=lab)
    ax.set_xlabel("growth for ever, g (%)")
    ax.set_ylabel("justified P/E on next year's earnings")
    ax.set_ylim(0, 45)
    ax.set_title("Justified P/E = (1 − g / ROE) / (r − g), with r = 9%")
    ax.legend(frameon=False, loc="upper left")
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, 3)


# ---------------------------------------------------------------- fig 4
def fig4():
    names = list(CO)
    impl_ni, impl_fcf, hist = [], [], []
    for k in names:
        c = CO[k]; d = derived(c)
        impl_ni.append(implied_g(c["ni"], d["E"]) * 100)
        impl_fcf.append(implied_g(d["fcf"], d["E"]) * 100)
        hist.append(d["cagr"] * 100)
    x = np.arange(len(names)); w = 0.26
    fig, ax = plt.subplots(figsize=(10.5, 4.8))
    for off, vals, col, lab in [(-w, hist, GREY, "actual: EPS growth a year, past 10 years"),
                                (0, impl_ni, C1, "implied: growth of net income, next 10 years"),
                                (w, impl_fcf, "#9ecae1", "implied: growth of free cash flow, next 10 years")]:
        bars = ax.bar(x + off, vals, w, color=col, label=lab)
        for bb, v in zip(bars, vals):
            ax.text(bb.get_x() + bb.get_width() / 2, v + 0.4, f"{v:.1f}", ha="center", fontsize=10)
    ax.set_xticks(x)
    ax.set_xticklabels(names)
    ax.set_ylabel("% a year")
    ax.set_ylim(0, 33)
    ax.set_title("Reverse DCF at r = 9%, 3% after year 10, against market value on 25 Nov 2026")
    ax.legend(frameon=False, loc="upper center", ncol=1, fontsize=10, bbox_to_anchor=(0.62, 1.0))
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, 4)


# ---------------------------------------------------------------- fig 5
# Cisco: fiscal year ends late July; price = last close in July of that year.
CSCO_EPS = {2000: 0.36, 2001: -0.14, 2002: 0.25, 2003: 0.50, 2004: 0.62, 2005: 0.87,
            2006: 0.89, 2007: 1.17, 2008: 1.31, 2009: 1.05, 2010: 1.33, 2011: 1.17,
            2012: 1.49, 2013: 1.86, 2014: 1.49, 2015: 1.75, 2016: 2.11, 2017: 1.90,
            2018: 0.02, 2019: 2.61, 2020: 2.64, 2021: 2.50, 2022: 2.82, 2023: 3.07,
            2024: 2.54, 2025: 2.55, 2026: 3.33}
CSCO_PX = {2000: 65.44, 2001: 19.22, 2002: 13.19, 2003: 19.49, 2004: 20.92, 2005: 19.15,
           2006: 17.88, 2007: 28.91, 2008: 21.99, 2009: 22.01, 2010: 23.07, 2011: 15.97,
           2012: 15.95, 2013: 25.59, 2014: 25.23, 2015: 28.42, 2016: 30.53, 2017: 31.45,
           2018: 42.29, 2019: 55.40, 2020: 47.10, 2021: 55.37, 2022: 45.37, 2023: 52.04,
           2024: 48.45, 2025: 68.08, 2026: 115.99}
PEAK = 80.0625   # close, 27 Mar 2000; first close above it: 10 Dec 2025


def plain_log(ax, ticks):
    from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator
    ax.yaxis.set_major_locator(FixedLocator(ticks))
    ax.yaxis.set_major_formatter(FixedFormatter([f"{t:g}" for t in ticks]))
    ax.yaxis.set_minor_locator(NullLocator())


def fig5():
    yrs = sorted(CSCO_EPS)
    fig, (a, b) = plt.subplots(1, 2, figsize=(12.6, 4.8))
    a.plot(yrs, [CSCO_PX[y] for y in yrs], color=C1, lw=2.2, marker="o", ms=3,
           label="share price, end of July")
    a.axhline(PEAK, color=C1, ls=":", lw=1.2)
    a.text(2001, PEAK * 1.06, "peak close 80.06, 27 Mar 2000", color=C1, fontsize=10)
    a2 = a.twinx()
    pos = [y for y in yrs if CSCO_EPS[y] > 0.1]
    a2.plot(pos, [CSCO_EPS[y] for y in pos], color=C2, lw=2.2, marker="s", ms=3,
            label="diluted EPS, fiscal year")
    a.set_yscale("log"); a2.set_yscale("log")
    a.set_ylim(8, 200); a2.set_ylim(0.2, 5)
    plain_log(a, [10, 20, 50, 100, 200]); plain_log(a2, [0.2, 0.5, 1, 2, 5])
    a.set_ylabel("price (USD, log scale)", color=C1)
    a2.set_ylabel("EPS (USD, log scale)", color=C2)
    a.set_title("(a) Earnings rose 9 times; the price took 25 years")
    h1, l1 = a.get_legend_handles_labels(); h2, l2 = a2.get_legend_handles_labels()
    a.legend(h1 + h2, l1 + l2, frameon=False, loc="lower right", fontsize=10)
    a.spines[["top"]].set_visible(False); a2.spines[["top"]].set_visible(False)

    pe = [CSCO_PX[y] / CSCO_EPS[y] for y in pos]
    b.plot(pos, pe, color=C5, lw=2.2, marker="o", ms=3)
    b.scatter([2000], [PEAK / 0.36], color=C2, zorder=3)
    b.annotate("at the March 2000 peak:\n80.06 / 0.36 = 222", (2000, PEAK / 0.36),
               xytext=(2004, 150), fontsize=10, arrowprops=dict(arrowstyle="->", color=GREY))
    b.set_yscale("log")
    b.set_ylim(5, 400)
    plain_log(b, [5, 10, 20, 50, 100, 200, 400])
    b.set_ylabel("P/E (log scale)")
    b.set_title("(b) P/E at each fiscal year end: 182 in 2000, 11 in 2012")
    b.text(2001.2, 7, "FY2001 (loss) and FY2018 (tax charge) omitted", fontsize=9, color=GREY)
    b.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    save(fig, 5)


# ---------------------------------------------------------------- fig 6
BANKS = {"DBS": (65.44, 24.47, 0.170), "OCBC": (26.38, 13.55, 0.135),
         "UOB": (35.20, 29.00, 0.111)}


def fig6():
    fig, ax = plt.subplots(figsize=(8.8, 5.0))
    roe = np.linspace(0.04, 0.20, 200)
    for r, ls in [(0.09, "-"), (0.10, "--")]:
        ax.plot(roe * 100, (roe - GT) / (r - GT), color=GREY, ls=ls, lw=1.5,
                label=f"justified P/B, r = {r*100:.0f}%, g = 3%")
    for k, (p, bv, e) in BANKS.items():
        ax.scatter([e * 100], [p / bv], s=70, color=C1, zorder=3)
        ax.annotate(f"{k}  {p/bv:.2f}×", (e * 100, p / bv), xytext=(8, -4),
                    textcoords="offset points", fontsize=11)
    ax.axhline(1, color=GREY, lw=0.8, ls=":")
    ax.set_xlabel("return on equity, 9 months 2026 annualised (%)")
    ax.set_ylabel("price / book value per share")
    ax.set_ylim(0, 3.2)
    ax.set_title("Singapore banks, 25 Nov 2026 prices, 30 Sep 2026 book values")
    ax.legend(frameon=False, loc="upper left", fontsize=10)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, 6)


def report():
    for k, c in CO.items():
        d = derived(c)
        print(f"{k:10s} E={d['E']/1e3:7.1f}bn EV={d['EV']/1e3:7.1f}bn P/E={d['pe']:.1f} "
              f"EV/EBIT={d['ev_ebit']:.1f} EV/EBITDA={d['ev_ebitda']:.1f} P/B={d['pb']:.1f} "
              f"ROE={d['roe']*100:.1f}% FCF={d['fcf']} hist={d['cagr']*100:.1f}% "
              f"implNI={implied_g(c['ni'], d['E'])*100:.1f}% "
              f"implFCF={implied_g(d['fcf'], d['E'])*100:.1f}%")


if __name__ == "__main__":
    report()
    fig1(); fig2(); fig3(); fig4(); fig5(); fig6()
