# E08 · §3 — Valuation Basics: What a Price Asks You to Believe

> **Subject:** Economy & Finance *(hobby track)*
> **Module:** E08 — Analysing a Company
> **Section:** the **third and last section of E08**. §1 divided two numbers from the statements; §2 gave every
> number its two denominators. This section brings in a number the statements do not contain — **the share
> price** — and asks what it is a claim about. It covers the two families of valuation (multiples and discounted
> cash flow), shows that the first is the second with its assumptions folded away, and turns both round to read
> the assumptions out of a price.
> **Status:** 🔵 **PREPARED 2026-11-28** — body drafted, awaiting your read; **§11 Applied** will be added if your
> read raises questions. Math in LaTeX, every quantitative relationship drawn from real numbers (Form 10-K
> filings, share prices of 25 November 2026, the Singapore banks' third-quarter 2026 results), key terms glossed
> in 中文 (大陆/台灣), per [`../../../agent-docs/authoring-conventions.md`](../../../agent-docs/authoring-conventions.md).

**Estimated study time:** 1.5–2 hours including reflection.
**Prerequisites:** E08 §1 (return on equity, §2.2 there; free cash flow), E08 §2 (trends and compound growth),
**E03 §2** (the time value of money: discounting), **E06 §2** (what a share is a claim on, and the dividend
discount equation).

---

## Why this section exists (for *you*)

Everything so far in E07 and E08 described a company. Nothing said whether its shares are cheap or dear. That
needs a second input the accounts do not contain: the **price** at which other people will sell you a piece of
it. This section puts the two side by side for the first time.

There are two ways to do it. You can compare the price with one line of the accounts — earnings, book value,
cash flow — and call the ratio a **multiple**. Or you can forecast the cash the company will produce, discount
it to today and call the sum **intrinsic value**. Most commentary treats these as rival schools. They are one
method. A multiple is a discounted cash flow in which growth, returns and risk have been folded into one number,
so you cannot see them.

> **The organising instruction for this section: never ask whether a multiple is high. Ask what you would have
> to believe about growth, returns on capital and risk for the price to be fair — and whether the company's own
> past makes that believable.**

Four things this section establishes, each from real numbers.

**One — the same industry, twice the multiple.** On 25 November 2026 Walmart's shares cost **48.3 times** its
latest year's earnings per share and Target's **21.2 times**. Over the previous ten years, Walmart's earnings per
share grew **6.0%** a year and Target's 4.4%.

**Two — growth is worth nothing unless the money reinvested earns more than it costs.** With a 9% required
return, a company whose return on equity is also 9% is worth **11.1 times earnings whether it grows at 0% or
7%**. Growth adds value only through the gap between the return on reinvested money and the cost of it.

**Three — in a discounted cash flow, most of the value comes after the forecast ends.** In a standard ten-year
model, **53% to 68%** of the value is the "terminal value" for year 11 onward. Moving the discount rate one point
changes the answer by roughly a fifth.

**Four — a good business at a bad price can be a bad investment for a generation.** Cisco closed at **USD 80.06**
on 27 March 2000, **222 times** that fiscal year's earnings per share. Its earnings per share then rose about
nine-fold. Its share price did not close above 80.06 again until **10 December 2025**.

### How this section is shaped

As in §1 and §2: each content section ends in a *Contested* box, and every self-check in §9 has a computed
answer. **Table 1** in §1 is the reference card for every multiple in the section. One working assumption runs
throughout and is stated once here so it is not repeated: **a required return of 9% a year** — the 10-year US
Treasury yield on 25 November 2026 (4.85%) plus about four points for the extra risk of owning shares. Where the
answer is sensitive to that choice, the section says so. Choosing the rate properly is E09's subject.

---

## 1. From the statements to a price — market value and enterprise value

<details>
<summary><b>Vocabulary for this section</b> — market value and enterprise value (click to expand)</summary>

**Abbreviations**

| Short | Stands for | Meaning |
|---|---|---|
| **EV** | enterprise value | the market value of the whole business: shares plus debt, minus spare cash |
| **EPS** | earnings per share | net income attributable to shareholders ÷ (diluted) shares |
| **EBIT** | earnings before interest and tax | roughly operating income: profit before the lenders and the government take their share |
| **EBITDA** | earnings before interest, tax, depreciation and amortisation | EBIT with the two non-cash charges for using up assets added back |
| **NCI** | non-controlling interest | the part of a subsidiary owned by outsiders (E07 §3); also "minority interest" |
| **USD bn** | billions of US dollars | unit used in the tables |
| **FY** | fiscal year | the company's accounting year |

**Symbols used in the formulas**

| Symbol | Reads as | Meaning |
|---|---|---|
| $P$ | "P" | share price, observed in the market |
| $N$ | "N" | number of shares outstanding, from the latest filing's cover page |
| $E$ | "E" (equity value) | market capitalisation, $P \times N$ |
| $D$ | "D" | debt: borrowings plus finance-lease liabilities |
| $C$ | "C" | cash and short-term investments |

**Terms**

| Term | Definition |
|---|---|
| **Market capitalisation** (equity value) | what all the shares are worth at today's price |
| **Enterprise value** | equity value plus everything else with a claim on operating profit (debt, NCI), minus cash not needed to run the business |
| **Claim** | a right to part of the cash a business produces: shareholders, lenders and minority owners each hold one |
| **Matching rule** | a multiple's numerator and denominator must belong to the same group of claim holders |
| **Finance lease / operating lease** | two kinds of lease under US generally accepted accounting principles (US GAAP). Finance-lease cost appears as depreciation and interest; operating-lease cost appears as one rent-like expense inside operating costs |

</details>

The share price is the only number in this section that is not in the accounts. Multiply it by the number of
shares and you get the **market capitalisation** — what the market says the shareholders' claim is worth:

$$E = P \times N$$

Shareholders are not the only claim on the business. Lenders are paid first, and a subsidiary's outside owners — the
non-controlling interest (NCI) — take their share. **Enterprise value** is the price of the whole business — what you would pay to buy every
claim and keep any spare cash:

$$EV = E + D + NCI - C$$

Why subtract cash? Because a buyer of the whole company gets the cash too, so the net cost of the business is
lower by that amount. (The usual refinement — keep back the cash the business needs to operate — is the first
argument in this section's *Contested* box.)

### 1.1 The method card

Which ratio you may form depends on whose claim the numerator prices. **Equity value goes with what is left for
shareholders** (net income, book equity, free cash flow after interest). **Enterprise value goes with what is
available to all claim holders** (revenue, EBIT, EBITDA). Mixing them — enterprise value over net income, or
price over EBITDA — divides one group's claim by another group's money, and the ratio means nothing.

**Table 1** — the multiples of this section: what each prices, its numerator and denominator, and the main trap.

| Multiple | Numerator | Denominator | Whose claim | Answers | Main trap |
|---|---|---|---|---|---|
| **P/E** (price to earnings) | price per share | EPS | shareholders | how many years of current earnings the price pays for | earnings include one-off items (§2.2); a loss makes it meaningless |
| **Earnings yield** | EPS | price | shareholders | P/E turned upside down: the return if earnings stayed flat and were all paid out | ignores growth entirely |
| **EV/EBIT** | enterprise value | operating profit | all | price of the operating business per unit of operating profit | lease treatment must match (§1.2) |
| **EV/EBITDA** | enterprise value | operating profit + depreciation + amortisation | all | the same, before charges for using up assets | treats those charges as if they were not real costs (§2 *Contested*) |
| **P/B** (price to book) | price per share | book equity per share | shareholders | price per unit of the shareholders' accounting capital | book value is history; buybacks shrink it (E08 §1) |
| **FCF yield** (free cash flow yield) | free cash flow | equity value | shareholders | cash produced per unit of price | one year's investment can swing it (§2.2) |

### 1.2 Building the bridge for four companies

The same four companies as §1 and §2 of E08, priced at the close on 25 November 2026. Balance-sheet items are
from the latest 10-K; share counts are from the latest cover page, which is closer to the price date.

**Table 2** — from market capitalisation to enterprise value, USD bn (prices 25 Nov 2026; balances at latest FY end).

| | Walmart FY2026 | Costco FY2026 | Target FY2025 | Microsoft FY2026 |
|---|---|---|---|---|
| Share price (USD) | 131.94 | 1,086.81 | 172.22 | 489.93 |
| Shares outstanding (millions) | 7,933.7 | 443.1 | 452.7 | 7,426.2 |
| **Market capitalisation** | **1,046.8** | **481.6** | **78.0** | **3,638.3** |
| + borrowings | 44.8 | 6.2 | 14.3 | 40.3 |
| + finance-lease liabilities | 6.8 | 1.4 | 2.1 | 66.6 |
| + non-controlling interest | 6.3 | 0 | 0 | 0 |
| − cash and short-term investments | 10.7 | 21.3 | 5.5 | 76.8 |
| **Enterprise value** | **1,093.8** | **467.9** | **88.9** | **3,668.4** |
| Not included: operating-lease liabilities | 15.6 | 2.6 | 3.8 | 21.9 |

Three things to see in it.

- **The bridge is small for these four.** Walmart's enterprise value is 4% above its market capitalisation and
  Costco's is 3% below. For a utility, an airline or a leveraged buyout the bridge can be most of the value, and
  then a ratio built on market capitalisation alone describes only the thin slice on top.
- **Microsoft's finance leases are larger than its borrowings.** 66.6bn of leases, mostly data centres, against
  40.3bn of debt. A lease is a borrowing in all but name (E07 §3), so leaving it out would understate what is
  owed by two-thirds.
- **Operating leases are left out on purpose.** Under US generally accepted accounting principles (US GAAP), operating-lease cost sits inside operating
  expenses, *above* EBIT and EBITDA. If you add the lease liability to enterprise value, you must also add the
  rent back to the denominator; otherwise you count the lease twice — once as a debt and once as a cost. Under
  International Financial Reporting Standard (IFRS) 16, which Singapore uses, all leases are treated like finance leases, so an IFRS company's EBITDA is
  higher and its enterprise value should include all lease liabilities. **The rule is consistency, not one right
  answer.**

> ### Contested — what belongs in the bridge?
>
> **The question.** Should all cash be subtracted, and which liabilities count as debt?
>
> **Subtract all cash, count only borrowings.** It is simple, every data provider can reproduce it, and the
> numbers in Table 2 do not move much either way for these companies.
>
> **Subtract only spare cash, count every debt-like claim.** A retailer needs cash in tills and in transit;
> Costco's 21.3bn includes cash it collects from members before it pays suppliers. And unfunded pension
> obligations, leases and legal settlements are all claims that rank ahead of shareholders.
>
> **What the evidence settles.** That the choice changes enterprise value by only a few per cent for
> cash-rich, lightly indebted companies, and by much more for companies with large pensions or leases (airlines,
> old industrial companies, telecoms).
>
> **Where this section comes down.** **Use the simple bridge for comparing companies, and make sure every
> company in the comparison uses the same one.** Adjust for pensions and leases when they are large relative to
> market capitalisation. **This would be wrong** for a business where operating cash is a large share of assets —
> a bank or a payments company — where "cash" is the inventory of the business and cannot be subtracted at all.

---

## 2. Multiples — the price per unit of something

<details>
<summary><b>Vocabulary for this section</b> — price multiples (click to expand)</summary>

**Abbreviations**

| Short | Stands for | Meaning |
|---|---|---|
| **P/E** | price-to-earnings ratio | share price ÷ earnings per share |
| **EV** | enterprise value | equity value + debt + NCI − cash (§1) |
| **EBIT / EBITDA** | earnings before interest and tax / … depreciation and amortisation | operating profit, before or after the charges for using up assets |
| **EPS** | earnings per share | net income ÷ diluted shares |
| **FCF** | free cash flow | operating cash flow minus capital expenditure (E07 §4) |
| **capex** | capital expenditure | cash spent on property and equipment |
| **D&A** | depreciation and amortisation | the non-cash charges that spread an asset's cost over its life |
| **ROE** | return on equity | net income ÷ book equity (E08 §1) |

**Symbols used in the formulas**

| Symbol | Reads as | Meaning |
|---|---|---|
| $P$ | "P" | share price |
| $EPS$ | "E-P-S" | earnings per share for one year |
| $r$ | "r" | the required return: what an investor needs to earn for the risk (9% in this section) |

**Terms**

| Term | Definition |
|---|---|
| **Trailing multiple** | price over the last reported year's figure |
| **Forward multiple** | price over a forecast of next year's figure (usually analysts' consensus) |
| **Earnings yield** | $EPS / P$: the P/E upside down |
| **No-growth P/E** | $1 / r$: the P/E a company deserves if its earnings never grow and are all paid out |
| **Non-operating income** | gains and losses outside the main business: investments, currency, interest earned |

</details>

A multiple is the price per unit of one accounting number. Its attraction is speed: one division, and two
companies of very different size become comparable. Its weakness is the same as any single ratio's in E08 §1: a
ratio says nothing until you know why it differs.

![A grouped bar chart of three multiples for four companies, priced on 25 November 2026. Walmart FY2026: price to earnings 48.3, enterprise value to EBIT 36.7, enterprise value to EBITDA 24.8. Costco FY2026: 52.4, 40.0, 32.6. Target FY2025: 21.2, 17.4, 10.8. Microsoft FY2026: 27.3, 23.6, 18.9. A dashed line marks the no-growth price to earnings of 11.1 at a 9% required return.](diagrams/03-valuation-basics-fig1.svg)

**Figure 1** — three multiples for four companies, at the 25 November 2026 close and each company's latest fiscal year.

### 2.1 Reading a P/E

A P/E of 48.3 says that the price is 48.3 years of last year's earnings. Turn it upside down and it says
something more useful. The **earnings yield** is

$$\frac{EPS}{P} = \frac{1}{48.3} \approx 2.1\text{ percent}$$

for Walmart, 1.9% for Costco, 4.7% for Target and 3.7% for Microsoft. A 10-year US Treasury bond yielded 4.85% on
the same day. So a buyer of Walmart at that price accepts less than half the bond's yield, in exchange for the
**growth** of the earnings. If earnings never grew and were all paid out, a share would be a perpetual bond, and
its fair P/E would be

$$P/E_{\text{no growth}} = \frac{1}{r} = \frac{1}{0.09} = 11.1$$

That is the dashed line in Figure 1. **Every point of P/E above 11.1 is a price paid for growth** (or for lower
risk than the 9% assumes). Walmart's price pays for 37 points of it; Target's for 10. §4 measures what that
growth has to be.

### 2.2 Which earnings? Three ways the denominator misleads

The numerator is a market price, set this morning. The denominator is an accounting number, and E07 showed how
much judgement goes into one. Three traps, each from Table 2's companies.

- **One-off items.** Microsoft's FY2026 profit before tax includes **10.7bn of non-operating income**, against a
  loss of 4.9bn on the same line in FY2025. Remove it at the year's tax rate of 19.4% and net income falls from
  133.7bn to about 125.1bn; the P/E rises from 27.3 to **29.1**. EV/EBIT starts from operating income, so it is
  untouched — one reason analysts prefer it when non-operating items are large.
- **A year that is not typical.** Microsoft's free cash flow fell to 1.8% of its market value because it spent
  **115.9bn on property and equipment** in FY2026, against 44.5bn two years earlier. That cash is gone, so FCF is
  right to be low; whether the spending earns a return is the question §5 turns into a number. And note a trap
  inside the trap: data centres acquired on **finance leases** do not pass through capex at all, so FCF
  *understates* how much is being invested. The lease liability rose from 46.2bn to 66.6bn in the year.
- **Trailing against forward.** Figure 1 uses the last reported year. Market commentary usually quotes a
  **forward** P/E, on analysts' forecast of next year. For a company growing at 15% the forward P/E is about 13%
  lower than the trailing one, and two articles quoting "Costco at 52" and "Costco at 45" can both be right. Always
  ask which year the E belongs to.

### 2.3 EV/EBIT against EV/EBITDA

EBITDA adds back depreciation and amortisation. That is defensible when assets last much longer than their
accounting lives, and indefensible when they must be replaced on schedule. In Figure 1, Target's EV/EBITDA
(10.8) is much lower than its EV/EBIT (17.4) because D&A is 38% of its EBITDA: stores need refitting. Costco's
gap is smaller (D&A is 19% of EBITDA). **The lower the EBITDA multiple relative to EBIT, the more of the "cheapness"
is depreciation — a real cost that comes back as capex.**

> ### Contested — is EBITDA a meaningful number?
>
> **The question.** EV/EBITDA is the most common multiple in deal-making. Warren Buffett's partner Charlie Munger
> called EBITDA "bullshit earnings". Who is right?
>
> **For EBITDA.** It is closest to operating cash before investment, it is unaffected by how a company
> depreciates (E07 §3) or how it is financed, and it makes companies with different depreciation policies
> comparable. Lenders use it because interest is paid from cash, not from accounting profit.
>
> **Against EBITDA.** Depreciation is the accounting record of capex that has already happened and will happen
> again. A business that must spend 3.7bn a year to keep its stores current (Target, FY2025 capex) has not earned
> that 3.1bn of D&A. And EBITDA invites "adjusted EBITDA", where management adds back further costs it considers
> unusual — E07 §5's red flag.
>
> **What the evidence settles.** That EBITDA overstates the cash available to owners whenever capex is close to
> or above D&A, which is true for all four companies here (Microsoft's capex is three times its D&A).
>
> **Where this section comes down.** **Use EV/EBIT as the default operating multiple, EV/EBITDA only alongside
> capex**, and never "adjusted" EBITDA without reading the reconciliation. **This would be wrong** for a business
> in which past investment is genuinely long-lived and little reinvestment is needed — a toll road or a mature
> pipeline — where depreciation overstates the true cost of using the asset.

---

## 3. Discounted cash flow — value from first principles

<details>
<summary><b>Vocabulary for this section</b> — discounted cash flow (click to expand)</summary>

**Abbreviations**

| Short | Stands for | Meaning |
|---|---|---|
| **DCF** | discounted cash flow | value = the sum of future cash flows, each discounted to today |
| **FCF** | free cash flow | operating cash flow minus capital expenditure |
| **TV** | terminal value | the value, at the end of the forecast, of all cash flows after it |
| **PV** | present value | a future amount discounted to today |

**Symbols used in the formulas**

| Symbol | Reads as | Meaning |
|---|---|---|
| $V_{0}$ | "V nought" | value today (time 0) |
| $CF_{t}$ | "C-F at t" | cash flow in year $t$; $CF_{1}$ is next year's |
| $r$ | "r" | discount rate, the required return (9% here) |
| $g$ | "g" | growth rate of the cash flow; $g$ with no label is growth for ever |
| $n$ | "n" | number of years in the explicit forecast (10 here) |
| $TV_{n}$ | "T-V at n" | terminal value at the end of year $n$ |
| $\sum$ | "sum" | add up the terms that follow, for each year shown |

**Terms**

| Term | Definition |
|---|---|
| **Discounting** | dividing a future amount by $(1+r)^{t}$ to find what it is worth now (E03 §2) |
| **Perpetuity** | a cash flow that continues for ever; growing at $g$, it is worth $CF_{1}/(r-g)$ (the **Gordon growth formula**) |
| **Two-stage model** | an explicit forecast for $n$ years, then a perpetuity at a lower, steady growth rate |
| **Intrinsic value** | the value a DCF assigns, as opposed to the market price |
| **Sensitivity** | how much the answer moves when one input moves |

</details>

E06 §2 said a share is a claim on future cash and priced it with the dividend discount equation. A DCF is the
same idea applied to the business's cash instead of the dividend:

$$V_{0} = \sum_{t=1}^{\infty} \frac{CF_{t}}{(1+r)^{t}}$$

Nobody can forecast to infinity, so a DCF forecasts $n$ years in detail and then assumes the cash flow grows at a
steady $g$ for ever. A growing perpetuity has a closed form — the **Gordon growth formula** —

$$TV_{n} = \frac{CF_{n+1}}{r - g}$$

and the model becomes

$$V_{0} = \sum_{t=1}^{n} \frac{CF_{t}}{(1+r)^{t}} + \frac{TV_{n}}{(1+r)^{n}}$$

That is the whole method. Its difficulty is not the arithmetic; it is that the answer depends heavily on two
inputs nobody can observe.

![Two panels. Left: value per unit of next year's cash flow, 1 divided by r minus g, plotted against growth g from 0 to 8 percent for discount rates of 7, 8, 9 and 10 percent; each curve rises slowly and then steeply as g approaches r. Right: a two-stage DCF with today's cash flow of 100, discount rate 9 percent, growth for 10 years of 0, 5, 10 and 15 percent and 3 percent after: total values 1,367, 2,000, 2,933 and 4,292, of which terminal value is 53, 59, 64 and 68 percent.](diagrams/03-valuation-basics-fig2.svg)

**Figure 2** — where a DCF's value comes from: (a) the perpetuity multiple; (b) a ten-year forecast plus terminal value.

### 3.1 The two fragile inputs

**The gap between $r$ and $g$.** Figure 2(a) is $1/(r-g)$, the value of one unit of next year's cash flow growing
for ever. At $r = 9$% and $g = 3$% it is 16.7. At $g = 5$% it is 25. At $g = 7$% it is 50. The formula divides by a
difference of two uncertain numbers, and as they approach each other the answer runs away. This is why a
terminal growth rate above long-run growth of the economy — about 3–4% in nominal terms for the US — is not
allowed in a careful model: a company growing faster than the economy for ever would eventually be the economy.

**The terminal value's share.** Figure 2(b) shows that even with a full ten-year forecast, **53% to 68%** of the
value comes from year 11 onward, and the share rises with growth. So the detailed forecast — the part that takes
the work — decides about a third of the answer.

### 3.2 How sensitive is it?

**Table 3** — Figure 2(b)'s model (cash flow 100, 10% growth for ten years, then 3%) at three discount rates.

| Discount rate $r$ | 8% | 9% | 10% |
|---|---|---|---|
| Value | 3,583 | 2,933 | 2,471 |
| Change from 9% | +22% | — | −16% |

One point of discount rate moves the value by a fifth. Nobody can estimate a company's required return to within
a point; the standard method (E09) has error bars wider than that. **So a DCF does not produce a number. It
produces a range, and the honest output is the range.**

> ### Contested — is DCF precise, or false precision?
>
> **The question.** If one point of $r$ moves the answer 20% and the terminal value is two-thirds of it, is a DCF
> worth doing?
>
> **It is false precision.** Professional valuation reports quote values to the cent from inputs nobody knows to
> within a point. The answer can be steered to any desired number by nudging $g$ or $r$ within reasonable ranges,
> which is exactly what happens in contested takeovers, where each side's adviser produces a DCF supporting its
> side.
>
> **It is the only honest method.** A multiple contains the same assumptions; it just hides them (§4). A DCF
> forces every assumption to be written down, where it can be argued with. Its output is less a value than a
> list of what must be true.
>
> **What the evidence settles.** That point estimates from a DCF are not reliable, and that the inputs which
> matter most (long-run growth, the discount rate) are the least knowable.
>
> **Where this section comes down.** **Use a DCF to find out what you would have to believe, not what something
> is worth** — which is §5's method. **This would be wrong** for a business whose cash flows are contractual and
> near-certain (a bond, a long lease, a regulated utility), where a DCF really does produce a value.

---

## 4. Multiples are discounted cash flows in disguise

<details>
<summary><b>Vocabulary for this section</b> — the justified multiple (click to expand)</summary>

**Abbreviations**

| Short | Stands for | Meaning |
|---|---|---|
| **P/E** | price-to-earnings ratio | price ÷ earnings per share |
| **ROE** | return on equity | net income ÷ book equity; here, the return earned on *newly reinvested* money |

**Symbols used in the formulas**

| Symbol | Reads as | Meaning |
|---|---|---|
| $E_{1}$ | "E one" | next year's earnings |
| $b$ | "b" | the reinvestment rate: the share of earnings kept and reinvested |
| $1 - b$ | "one minus b" | the payout ratio: the share paid out as dividends or buybacks |
| $g$ | "g" | growth for ever; with reinvestment, $g = b \times ROE$ |
| $r$ | "r" | the required return (9%) |

**Terms**

| Term | Definition |
|---|---|
| **Justified P/E** | the P/E a company deserves given its growth, its return on reinvested money and the required return |
| **Value-driver formula** | justified P/E = $(1 - g/ROE)/(r - g)$ — the dividend discount model written in terms of growth and returns |
| **Value creation** | reinvesting at a return above $r$; reinvesting at exactly $r$ neither creates nor destroys value |

</details>

Take E06 §2's dividend discount model with constant growth: $P = D_{1}/(r-g)$. Growth does not come free. To grow,
a company must keep part of its earnings and reinvest it. If it keeps a fraction $b$ and earns $ROE$ on what it
reinvests, earnings grow at

$$g = b \times ROE \quad \Rightarrow \quad b = \frac{g}{ROE}$$

and it can pay out only what it does not keep, $D_{1} = (1-b) E_{1}$. Substitute and divide by $E_{1}$:

$$\frac{P}{E_{1}} = \frac{1 - g/ROE}{r - g}$$

This is the **justified P/E**, often called the value-driver formula. Every P/E is an answer to this equation.
When someone says a stock "looks expensive at 48 times", they are saying something about $g$, $ROE$ and $r$ —
whether they know it or not.

![Justified price-to-earnings ratio against growth from 0 to 7.5 percent, with a 9 percent required return, for four returns on equity. At 9 percent return on equity the line is flat at 11.1. At 15 and 30 percent it rises, reaching about 33 and above 45 at 7.5 percent growth. At 6 percent it falls, reaching zero at 6 percent growth.](diagrams/03-valuation-basics-fig3.svg)

**Figure 3** — justified P/E against growth, for four returns on equity, at a required return of 9%.

### 4.1 What Figure 3 says

- **When ROE equals $r$, growth is worth nothing.** The grey line is flat at $1/r = 11.1$. Every unit reinvested
  earns exactly what investors require; the value of the extra earnings is exactly offset by the dividends given
  up to fund them. A company that grows by issuing shares or borrowing at its cost of capital, and earns only that
  cost, gets bigger without getting more valuable.
- **When ROE is below $r$, growth destroys value.** The red line falls. Each unit reinvested is worth less than
  the unit that was not paid out. A management paid on growth in earnings, at a company earning 6% on new money,
  is paid to make shareholders poorer.
- **When ROE is above $r$, growth is worth a great deal — and its value accelerates.** At ROE 30%, growth of 3%
  justifies a P/E of 15.0; 5% justifies 20.8; 7% justifies 38.3.

**This is why E08 §1 put return on invested capital at the centre.** A ratio that measured only growth would rank
a value-destroying company above a value-creating one.

### 4.2 Where the four companies sit

Treat each company's latest ROE as the return on reinvested money (a strong assumption; see the box) and solve
the formula for the growth **for ever** that today's P/E requires. The formula prices next year's earnings, so
the forward P/E is approximated as the trailing P/E ÷ $(1+g)$.

**Table 4** — the growth for ever that each P/E implies, from the value-driver formula at a 9% required return.

| | Walmart | Costco | Target | Microsoft |
|---|---|---|---|---|
| Trailing P/E (Figure 1) | 48.3 | 52.4 | 21.2 | 27.3 |
| ROE, latest year | 22.0% | 25.8% | 22.9% | 30.2% |
| **Growth for ever that the P/E requires** | **7.5%** | **7.5%** | **5.2%** | **5.9%** |

Walmart and Costco are priced as if their earnings will grow at 7.5% a year **for ever**, against a required
return of 9%. That is 1.5 points of headroom, which Figure 2(a) showed is where the formula is most sensitive.
Target is priced for 5.2%. None of these is impossible over a decade; all of them are high for ever, which is why
§5 replaces "for ever" with a ten-year forecast.

> ### Contested — does growth always add value?
>
> **The question.** Figure 3 says growth helps only when ROE exceeds $r$. But ROE in Table 4 is 22–30%. Is
> growth therefore valuable for every one of these companies?
>
> **Yes.** All four earn far more on their equity than 9%, so every unit they reinvest at those returns adds
> value, and the market is right to pay for growth.
>
> **Not necessarily.** The formula needs the return on **new** money, not the average return on old money. Book
> equity is shrunk by buybacks (E08 §1's negative-equity companies are the extreme case), which inflates ROE. And
> a retailer's next store, or Microsoft's next data centre, may earn far less than the average of the existing
> ones — the incremental return can be well below the average.
>
> **What the evidence settles.** That the average ROE overstates the incremental return whenever a company is
> moving into new, more competitive or more capital-heavy business — as Microsoft is (E08 §2: property and
> equipment from 9.5% to 41.3% of assets in ten years).
>
> **Where this section comes down.** **Estimate the incremental return** — the change in operating profit
> divided by the change in invested capital over several years — and use it, not the latest ROE. **This would
> be wrong** for a company whose growth needs almost no new capital (software sold as a licence, a brand), where
> the incremental return is very high and the formula's $b$ is close to zero.

---

## 5. Reverse DCF — reading the assumptions out of a price

<details>
<summary><b>Vocabulary for this section</b> — reverse DCF (click to expand)</summary>

**Abbreviations**

| Short | Stands for | Meaning |
|---|---|---|
| **DCF** | discounted cash flow | §3 |
| **EPS** | earnings per share | |
| **FCF** | free cash flow | operating cash flow minus capital expenditure |
| **CAGR** | compound annual growth rate | the constant yearly growth that links a first and last value (E08 §2) |

**Symbols used in the formulas**

| Symbol | Reads as | Meaning |
|---|---|---|
| $E$ | "E" | market capitalisation |
| $g_{10}$ | "g ten" | the growth rate for the next ten years that makes the DCF equal the price |
| $r$ | "r" | required return (9%) |

**Terms**

| Term | Definition |
|---|---|
| **Reverse DCF** (implied expectations) | fix the price and solve the DCF for the growth it requires, instead of fixing growth and solving for value |
| **Base rate** | how often companies in general have achieved something, used as a check on a forecast for one company |

</details>

§3 ended on the method's weakness: its output is only as good as $r$ and $g$. A **reverse DCF** uses that
weakness. Fix what you can observe — the price — and the discount rate you require, and solve for the growth the
price needs. The question then is not "what is it worth?" but "**is this growth believable?**" — and that is a
question the company's own past and other companies' records can answer.

The model: today's cash measure grows at $g_{10}$ for ten years, then at 3% for ever, discounted at 9%. Solve for
the $g_{10}$ that makes its value equal market capitalisation. It is run twice, from net income and from free
cash flow, because the two differ for these companies.

![A grouped bar chart for four companies comparing actual growth in earnings per share a year over the past 10 years with the growth the share price implies for the next 10 years. Walmart: actual 6.0, implied from net income 16.4, from free cash flow 21.5. Costco: 14.6, 17.6, 17.4. Target: 4.4, 5.7, 9.2. Microsoft: 21.5, 9.0, 18.1.](diagrams/03-valuation-basics-fig4.svg)

**Figure 4** — the growth each price implies for the next ten years, against each company's actual growth in earnings per share over the last ten.

### 5.1 Reading Figure 4

- **Walmart: the price needs about 16% a year for ten years; the past delivered 6%.** Earnings per share would
  have to grow almost three times as fast as in the last decade, for a decade, from a company with 700bn of
  revenue. That is the clearest gap between price and record in the four.
- **Costco: the price needs about 17.5%; the past delivered 14.6%.** Ambitious, but within sight of the
  company's own record. The question is whether a 300bn-revenue business can grow faster than it did when it
  was a 120bn one.
- **Target: the price needs 5.7% from net income; the past delivered 4.4%.** The least demanding of the four.
  The free cash flow version needs 9.2% only because FY2025 free cash flow was low relative to profit.
- **Microsoft: the two measures disagree, and the disagreement is the analysis.** From net income the price needs
  only 9% — less than half its last decade. From free cash flow it needs 18%, because FY2026 capex of 115.9bn
  swallowed most of the operating cash. **The price is a bet that the data-centre spending turns back into free
  cash.** If it earns its keep, free cash flow will rise towards net income and today's price looks modest. If it
  does not, the net-income figure is the misleading one.

Notice what the method did not do. It did not say whether Walmart is overvalued. It said what Walmart's price
requires, and handed you a question you can check: how often has a company of Walmart's size grown earnings at 16% a
year for a decade? **Base rates** answer that: *The Base Rate Book* (References) tabulates, by company size, how
often each rate of growth has been sustained over ten years, and for the largest companies double-digit decades
are uncommon.
That is a judgement you can make, and defend, without pretending to know Walmart's value to the dollar.

> ### Contested — is the price a forecast?
>
> **The question.** If Walmart's price implies 16% growth, does "the market" expect 16% growth?
>
> **Yes, roughly.** The price is set by people with money at stake and better information than any one reader,
> and its implied growth is the most honest summary of their collective expectation.
>
> **No.** Implied growth depends on the $r$ you put in. Lower $r$ to 8% — perhaps investors see Walmart as safer
> than average — and the required growth falls sharply. The price could equally reflect lower required returns,
> fund flows into index funds that must buy every large company (E10), or simple enthusiasm. A reverse DCF cannot
> separate "high expected growth" from "low required return".
>
> **What the evidence settles.** That the implied growth and the required return are one equation in two
> unknowns: the price fixes the pair, not either one.
>
> **Where this section comes down.** **Read the implied growth at two or three discount rates, and treat the
> result as "growth or safety, in this combination".** Then ask which half of the combination you find hard to
> believe. **This would be wrong** if you treated the 9% as a fact rather than an assumption — the single most
> common error in reading a reverse DCF.

---

## 6. Price is not value — the cost of paying too much

<details>
<summary><b>Vocabulary for this section</b> — price and value (click to expand)</summary>

**Abbreviations**

| Short | Stands for | Meaning |
|---|---|---|
| **EPS** | earnings per share | diluted, as reported |
| **P/E** | price-to-earnings ratio | |
| **FY** | fiscal year | Cisco's ends in late July |

**Symbols used in the formulas**

| Symbol | Reads as | Meaning |
|---|---|---|
| $R$ | "R" | the investor's yearly return from price alone |
| $g_{E}$ | "g E" | yearly growth in earnings per share |
| $g_{PE}$ | "g P-E" | yearly change in the P/E multiple |

**Terms**

| Term | Definition |
|---|---|
| **Multiple compression** | a fall in the P/E, which takes return away from investors even when earnings rise |
| **Total return** | price change plus dividends received (reinvested) |
| **Margin of safety** | buying only when the price is well below your estimate of value, so that an error in the estimate does not cost you money |

</details>

A share price is the price at which the last buyer and seller agreed. Value is what the future cash flows are
worth. They are different things, and the return an investor earns depends on both. Over any holding period,

$$1 + R = (1 + g_{E}) \times (1 + g_{PE})$$

— the price return is earnings growth times the change in the multiple. A buyer gets the company's growth only
if the multiple does not fall. Cisco is the clearest real example of what happens when it does.

![Two panels for Cisco, fiscal years 2000 to 2026. Left, on log scales: the share price at the end of July and diluted earnings per share. Earnings per share rise from 0.36 in FY2000 to 3.33 in FY2026; the price falls from 65 in July 2000 to 13 in 2002 and stays below the March 2000 peak close of 80.06 until 2025. Right: price to earnings at each fiscal year end, 182 in 2000, falling to 11 in 2012, then rising to about 35 in 2026; the March 2000 peak multiple of 222 is marked.](diagrams/03-valuation-basics-fig5.svg)

**Figure 5** — Cisco FY2000–FY2026: earnings, price, and the multiple between them. EPS from Cisco's 10-K filings; prices are split-adjusted closes.

### 6.1 Cisco, 2000–2025

In March 2000 Cisco briefly became the most valuable company in the world. It was not a bad business: it sold
most of the routers the internet was being built with, and its FY2000 earnings per share were **USD 0.36**
(0.53 excluding acquisition charges and investment gains, by its own pro forma figure). On 27 March 2000 the
share closed at **80.06**:

$$\frac{80.06}{0.36} = 222 \qquad \text{or, on the company's own pro forma earnings,} \qquad \frac{80.06}{0.53} = 151$$

Then the business did well. Earnings per share rose at **8.9% a year** from FY2000 to FY2026, to 3.33 — more than
nine-fold. The share price did not keep up:

- It fell **89%** to 8.60 by October 2002.
- It did not close above 80.06 again until **10 December 2025, 25 years and 8 months later.**
- Counting dividends (which Cisco began paying in 2011) reinvested, the investor was back to even on 24 August
  2021 — 21 years later.

Put the numbers into the identity. From the peak to 25 November 2026 (price 94.20, P/E about 28 on FY2026
earnings) the price return was **0.6% a year**. Earnings grew 8.9% a year; the multiple shrank by 7.4% a year,
from 222 to 28. **The buyer at the peak bought the company's growth for the next quarter-century, paid for all
of it in advance, and received none of it.**

What did the price require? Run §4's formula backwards. Even if every reinvested dollar earned an unlimited
return, the justified P/E is $1/(r-g)$, and at $r = 9$% a P/E of 222 needs $g$ of about 8.5% **for ever** — half a
point below the required return, with no room for anything to go wrong. That was the claim the price made,
and it was knowable at the time.

> ### Contested — was Cisco's price a mistake you could have seen?
>
> **The question.** With hindsight 222 times earnings is obviously too high. Was it obvious in March 2000?
>
> **Visible.** The formula in §4 was in every textbook. Even at an unlimited return on reinvestment, a P/E of 50 at a 9%
> required return needs growth of at least 7% for ever — within two points of $r$ — which no large company had
> sustained. A reverse DCF in March
> 2000 needed nothing a reader did not have.
>
> **Not visible.** Cisco's revenue had grown 47% a year from FY1996 to FY2000 (4.1bn to 18.9bn), the
> internet was real, and analysts forecasting 30% for another decade were extrapolating a record, not inventing one. Investors who
> said "too expensive" in 1997 were wrong for three years and lost clients.
>
> **What the evidence settles.** That the price required an outcome far outside the base rate, and that this
> could be computed in March 2000. **What it does not settle** is when a mispricing ends — and an investor who
> is right about value and wrong about timing for three years may not survive to be proved right.
>
> **Where this section comes down.** **Visible as an implied-growth question, not as a timing signal.** A reverse
> DCF tells you how much must go right; it never tells you when the market will notice. That is why E09 and E10
> treat valuation as a tool for **portfolio weights and expected returns**, not for trading.

---

## 7. Singapore and the region *(local lens)*

<details>
<summary><b>Vocabulary for this section</b> — banks and REITs (click to expand)</summary>

**Abbreviations**

| Short | Stands for | Meaning |
|---|---|---|
| **P/B** | price-to-book ratio | share price ÷ book value (net asset value) per share |
| **NAV** | net asset value | book equity; per share for a bank, or the appraised value of property for a REIT |
| **ROE** | return on equity | net income ÷ average shareholders' equity; here nine months of 2026, annualised |
| **REIT** | real estate investment trust | a listed trust that owns property and must pay out most of its income |
| **DBS / OCBC / UOB** | DBS Group; Oversea-Chinese Banking Corporation; United Overseas Bank | the three Singapore banks |
| **SGD / SGX** | Singapore dollar / Singapore Exchange | |
| **STI** | Straits Times Index | the main Singapore share index |
| **3Q26 / 9M26** | third quarter of 2026 / first nine months of 2026 | the reporting periods used |

**Symbols used in the formulas**

| Symbol | Reads as | Meaning |
|---|---|---|
| $P/B$ | "P over B" | price-to-book ratio |
| $ROE$ | "R-O-E" | return on equity |
| $r$ | "r" | required return (9% or 10%) |
| $g$ | "g" | growth for ever (3%) |

**Terms**

| Term | Definition |
|---|---|
| **Justified P/B** | $(ROE - g)/(r - g)$: the P/B a company deserves given its return on equity |
| **Distribution yield** | a REIT's yearly payout ÷ its unit price — the REIT equivalent of a dividend yield |
| **Credit cost** | provisions for bad loans; for a bank, the main way a bad year shows up |

</details>

A bank's assets and liabilities are mostly financial and carried close to market value, so its book value means
much more than an industrial company's. Banks are therefore priced on **book value**, and the same algebra as §4
gives the justified multiple. Since earnings are $ROE \times B$, divide the justified P/E by $1/ROE$:

$$\frac{P}{B} = \frac{ROE - g}{r - g}$$

A bank that earns exactly $r$ on its equity is worth its book value, $P/B = 1$. Above $r$ it trades above book; below
$r$, below.

Prices are SGX closes on 25 November 2026; book value per share is at 30 September 2026; ROE is for 9M26,
annualised. All from each bank's 3Q26 results.

**Table 5** — the three Singapore banks: price, book value and return on equity.

| | DBS | OCBC | UOB |
|---|---|---|---|
| Share price (SGD) | 65.44 | 26.38 | 35.20 |
| Book value per share (SGD) | 24.47 | 13.55 | 29.00 |
| **P/B** | **2.67** | **1.95** | **1.21** |
| ROE, 9M26 | 17.0% | 13.5% | 11.1% |
| Justified P/B at $r = 9$%, $g = 3$% | 2.33 | 1.75 | 1.35 |
| ROE the price implies at $r = 9$%, $g = 3$% | 19.0% | 14.7% | 10.3% |

UOB's ROE is the mean of its three quarterly annualised figures (11.5%, 11.8%, 10.1%); the other two banks report a
nine-month figure.

![A scatter of price to book against return on equity for DBS (17.0 percent, 2.67 times), OCBC (13.5 percent, 1.95 times) and UOB (11.1 percent, 1.21 times), with two lines for the justified price to book at a 3 percent growth rate and required returns of 9 and 10 percent. DBS and OCBC lie above the 9 percent line, UOB below it.](diagrams/03-valuation-basics-fig6.svg)

**Figure 6** — Singapore's banks priced on book: price-to-book against return on equity, with the justified line.

Two readings.

- **The ranking is exactly what the formula predicts.** Higher ROE, higher P/B: the market prices these banks on
  their return on equity, not on their size. The spread is large — DBS's multiple is more than twice UOB's — for banks in the
same city under the same regulator.
- **The levels say more than the ranking.** DBS and OCBC sit above the 9% line, so their prices imply ROE a little
  above what they are earning — or a required return nearer 8%. UOB sits below, pricing an ROE of 10.3% against
  its 11.1%. UOB's third quarter of 2025 shows why investors might demand more: a large provision build-up cut its
  annualised ROE to **3.5%** that quarter. The market charges for that volatility.

**REITs** are the other locally important case. They are priced on **price to NAV** (the appraised value of their
property) and on **distribution yield**, which plays the role of the earnings yield in §2.1. A REIT that pays out
nearly everything has $b \approx 0$ in §4's formula, so its fair yield is close to $r - g$, and its price moves with
interest rates more than with its tenants: when Singapore government bond yields rise, REIT prices fall even if
rents do not change. That is E03 §2's discounting, visible every day on the SGX.

> ### Contested — is a P/B below 1 a bargain?
>
> **The question.** Regional banks and many REITs have traded below book value for years. Is that free money?
>
> **Yes, sometimes.** Book value is cash and loans at close to market value. Buying 100 of it for 80 is a margin
> of safety, and when ROE recovers the discount closes.
>
> **No.** The formula says a bank earning less than $r$ *should* trade below book: a P/B of 0.8 is fair for an
> ROE about 1.2 points below $r$ (with $g = 3$%). And book value may be overstated if loan losses have not yet been
> provided for.
>
> **What the evidence settles.** That a low P/B is cheap only relative to ROE, never on its own.
>
> **Where this section comes down.** **Plot P/B against ROE, as in Figure 6, and look for a bank or REIT that sits
> well below the line**, then check its credit costs and property valuations before believing the gap. **This
> would be wrong** when ROE is about to fall — a bank at the top of the credit cycle can look cheap on today's ROE
> and be fairly priced on next year's.

---

## 8. The one-page mental model

<!-- DIAGRAM:START -->
![Diagram 1](diagrams/03-valuation-basics-1.svg)

<details>
<summary>Diagram source (Mermaid)</summary>

```mermaid
flowchart TD
  RULE["A PRICE IS A CLAIM ABOUT GROWTH, RETURNS AND RISK<br/>never ask whether a multiple is high<br/>ask what you would have to believe for it to be fair"]

  BR["THE BRIDGE (§1)<br/>market cap = price × shares<br/>EV = market cap + debt + finance leases + NCI − cash<br/>MATCHING RULE: equity value with net income, EV with EBIT<br/>operating leases: in EV only if rent is added back<br/>CONTESTED: which cash, which debts?"]

  MU["MULTIPLES (§2)<br/>Walmart P/E 48.3, Costco 52.4, Target 21.2, Microsoft 27.3<br/>no-growth P/E = 1/r = 11.1; the rest is a price for growth<br/>one-offs: Microsoft 27.3 becomes 29.1<br/>CONTESTED: EBITDA ignores capex; prefer EV/EBIT"]

  DCF["DCF (§3)<br/>value = discounted cash flows + terminal value<br/>terminal value = 53–68% of the total<br/>1 point of r moves value about 20%<br/>state a RANGE, not a number"]

  JUS["MULTIPLES ARE DCFs (§4)<br/>justified P/E = (1 − g/ROE) / (r − g)<br/>ROE = r: growth worth nothing (11.1 at any g)<br/>ROE above r: growth valuable; below r: destructive<br/>CONTESTED: use the INCREMENTAL return"]

  REV["REVERSE DCF (§5)<br/>fix the price, solve for growth<br/>Walmart needs about 16% a year for 10 years; did 6%<br/>Microsoft: 9% on earnings, 18% on free cash flow<br/>growth and required return: one equation, two unknowns"]

  CSCO["PRICE IS NOT VALUE (§6)<br/>return = earnings growth × change in multiple<br/>Cisco: 222× in March 2000; EPS ×9 by 2026<br/>price back above 80.06 only in Dec 2025<br/>valuation sets expectations, not timing"]

  SG["SINGAPORE (§7)<br/>banks on P/B = (ROE − g) / (r − g)<br/>DBS 2.67×, ROE 17.0%; OCBC 1.95×, 13.5%; UOB 1.21×, 11.1%<br/>REITs: P/NAV and distribution yield, move with rates"]

  RULE --> BR
  BR --> MU
  RULE --> DCF
  DCF --> JUS
  MU --> JUS
  JUS --> REV
  REV --> CSCO
  JUS --> SG
```

</details>
<!-- DIAGRAM:END -->

**Figure 7** — the one-page mental model for E08 §3: a price is a claim about growth, returns and risk.

---

## 9. Check your understanding

1. A company's shares trade at USD 50, it has 200 million shares, borrowings of 3,000 million, finance-lease
   liabilities of 500 million, cash of 1,500 million and no non-controlling interest. Its EBIT is 1,600 million
   and its net income 1,000 million. Compute market capitalisation, enterprise value, P/E and EV/EBIT.
2. A colleague divides the company in question 1's enterprise value by its net income and calls the result its
   P/E. What is wrong, and which way does the error go?
3. Microsoft's FY2026 P/E was 27.3. Compute its earnings yield. With a 9% required return, how much of the P/E is
   paid for growth (or for lower risk), measured as points above the no-growth P/E?
4. A company has ROE of 12%, required return 9%, and grows at 4% for ever. Compute its justified P/E on next
   year's earnings, the share of earnings it must reinvest, and its payout ratio. What happens to the justified
   P/E if growth rises to 6% with the same ROE?
5. Redo question 4 with ROE of 9%. Explain the result in one sentence.
6. A two-stage DCF gives a value of 2,933 at a 9% discount rate. Using Table 3, what are the values at 8% and
   10%? If you were only confident of the discount rate to within one point either way, how would you state the
   result?
7. A perpetuity pays 100 next year and grows at 3%. Compute its value at $r = 9$%. How much does the value change
   if $g$ is 4% instead? If $r$ is 8% instead?
8. Over ten years a company's earnings per share grew 7% a year and its P/E fell from 30 to 20. Compute the yearly
   price return. How long would earnings have to keep growing at 7% to make up the multiple's fall?
9. A Singapore bank earns ROE of 9.0% and trades at 0.85 times book. At $r = 9$% and $g = 3$%, what P/B does the
   formula justify? Is the bank cheap? Name one thing you would check before deciding.
10. Using Figure 4, write one sentence on each company that states what its price requires, without saying
    whether it is overvalued.

<details>
<summary><b>Answers</b> (open only after you have tried all ten)</summary>

1. **Market capitalisation = 50 × 200 = 10,000 million. Enterprise value = 10,000 + 3,000 + 500 − 1,500 = 12,000
   million. P/E = 10,000 / 1,000 = 10.0** (equal to price ÷ EPS, since EPS = 1,000 / 200 = 5.00 and 50 / 5 = 10).
   **EV/EBIT = 12,000 / 1,600 = 7.5** (§1, Table 1).
2. **It breaks the matching rule** (§1.1): enterprise value prices the claims of lenders and shareholders together,
   but net income is what is left for shareholders only, after interest. The ratio is 12,000 / 1,000 = 12.0
   instead of 10.0, so it **overstates** the P/E when net debt is positive (and understates it when the company
   has net cash).
3. **Earnings yield = 1 / 27.3 ≈ 3.7%.** No-growth P/E = 1 / 0.09 = 11.1, so **about 16 points** of the P/E are a
   price for growth or lower risk (§2.1). (On the 29.1 P/E that excludes FY2026's non-operating income, §2.2, it
   is 18 points.)
4. **Justified P/E = (1 − 0.04/0.12) / (0.09 − 0.04) = 0.667 / 0.05 = 13.3. Reinvestment rate $b$ = 0.04 / 0.12 =
   33%; payout 67%.** At 6% growth: (1 − 0.06/0.12) / (0.09 − 0.06) = 0.5 / 0.03 = **16.7** — higher, because each
   unit reinvested earns 12%, above the 9% required (§4.1).
5. **At ROE 9%: (1 − 0.04/0.09) / 0.05 = 0.556 / 0.05 = 11.1, and at 6% growth (1 − 0.667) / 0.03 = 11.1** — the
   same. Reinvesting at exactly the required return creates no value, so faster growth does not change the price
   (Figure 3's grey line).
6. **3,583 at 8% and 2,471 at 10%.** State it as a range: **about 2,500 to 3,600, with 2,900 at the central
   assumption** — not as 2,933 (§3.2).
7. **100 / (0.09 − 0.03) = 1,667.** At $g$ = 4%: 100 / 0.05 = **2,000 (+20%)**. At $r$ = 8%: 100 / 0.05 = **2,000
   (+20%)** as well. Only the gap $r - g$ matters, and narrowing it from 6 to 5 points adds a fifth (§3.1).
8. **Multiple change: $(20/30)^{1/10} - 1 \approx -4.0$% a year. Price return: $1.07 \times 0.960 - 1 \approx 2.7$%
   a year**
   (§6, the identity). To make up a fall from 30 to 20 the earnings must rise by 1.5 times on their own:
   **ln 1.5 / ln 1.07 ≈ 6 years** of 7% growth.
9. **Justified P/B = (0.09 − 0.03) / (0.09 − 0.03) = 1.0. At 0.85 it trades 15% below that**, so it looks cheap
   on today's ROE (§7). Check whether ROE is about to fall — the **credit costs** (provisions for bad loans) and the
   share of loans overdue — and whether book value already reflects likely losses.
10. One defensible set (Figure 4, §5.1): **Walmart's price requires earnings growth of about 16% a year for ten
    years, nearly three times its last decade's 6%. Costco's requires about 17.5%, a little above its own 14.6%.
    Target's requires under 6%, slightly above its 4.4%. Microsoft's requires 9% from earnings but 18% from free
    cash flow — a bet that its data-centre spending turns back into cash.** Each sentence names a requirement and
    a record; none says "overvalued", because that depends on the 9% required return.

</details>

---

## 10. Optional: value one company yourself (40 minutes)

1. **Pick one company** — one you own, or the largest holding of one of your ETFs (exchange-traded funds). Note the
   price and the date.
2. **Build the bridge** (Table 2): market capitalisation, borrowings, finance leases, non-controlling interest,
   cash. Decide whether to include operating leases, and make the denominator consistent with your choice (§1.2).
3. **Compute the five multiples** of Table 1. Find the largest one-off item in the latest income statement and
   recompute the P/E without it (§2.2).
4. **Run a reverse DCF** at $r$ = 8%, 9% and 10%, from net income and from free cash flow. A spreadsheet with ten
   rows is enough; the formula is in §3.
5. **Compare** the implied growth with the company's own ten-year growth in earnings per share (E08 §2) and its
   incremental return on capital (§4 *Contested*).
6. **Write one sentence**: "At this price I would have to believe … ; the company's record says … ." For a
   Singapore bank or REIT, write it in terms of ROE or distribution yield instead (§7).

---

## Key terms — English · 中文（中国大陆 / 台灣）

Valuation vocabulary is where Mainland and Taiwanese financial news differ most: the same P/E is 市盈率 in a
Shanghai report and 本益比 in a Taipei one, and "yield" (殖利率) is a Taiwanese word a Mainland reader rarely meets.

| English | 中国大陆 (简体) | 台灣 (繁體) | Note |
|---|---|---|---|
| Valuation | 估值 | 評價 / 估值 | ⚠ 評價 common in Taiwan |
| Market capitalisation | 市值 | 市值 | script only |
| Enterprise value | 企业价值 | 企業價值 | script only |
| Price-to-earnings ratio | 市盈率 | 本益比 | ⚠⚠ genuinely different |
| Earnings yield | 盈利收益率 | 盈餘殖利率 | ⚠⚠ 收益率 vs 殖利率 |
| Price-to-book ratio | 市净率 | 股價淨值比 | ⚠⚠ genuinely different |
| Dividend yield | 股息率 | 殖利率 / 現金殖利率 | ⚠⚠ genuinely different |
| EBITDA | 息税折旧摊销前利润 | 稅息折舊及攤銷前盈餘 | ⚠ 利润 vs 盈餘 |
| Discounted cash flow | 现金流折现 | 現金流量折現 | ⚠ 现金流 vs 現金流量 |
| Discount rate | 折现率 | 折現率 | script only |
| Required return | 要求回报率 | 必要報酬率 | ⚠⚠ 回报 vs 報酬 |
| Terminal value | 终值 / 永续价值 | 終值 / 永續價值 | script only |
| Free cash flow | 自由现金流 | 自由現金流量 | ⚠ |
| Intrinsic value | 内在价值 | 內在價值 | script only |
| Multiple (valuation multiple) | 估值倍数 | 評價倍數 | ⚠ |
| Reverse DCF / implied expectations | 反向现金流折现 / 隐含预期 | 反向現金流量折現 / 隱含預期 | script only |
| Multiple compression | 估值压缩 | 本益比收縮 | ⚠ |
| Margin of safety | 安全边际 | 安全邊際 | script only |
| Book value | 账面价值 / 净资产 | 帳面價值 / 淨值 | ⚠ 净资产 vs 淨值 |
| REIT | 房地产投资信托 | 不動產投資信託 | ⚠⚠ 房地产 vs 不動產 |

---

## References (optional, for depth)

- **The data.** Company figures in Tables 2 and 4 and Figures 1, 3 and 4 are from each company's Form 10-K, through
  the Securities and Exchange Commission's (SEC) eXtensible Business Reporting Language (XBRL)
  [`companyfacts` API](https://www.sec.gov/edgar/sec-api-documentation); share counts from the
  latest cover page. Cisco's FY2000–FY2007 earnings per share are from its
  [FY2000 10-K](https://www.sec.gov/Archives/edgar/data/858877/000109581100003692/f65797e10-k.txt) and the
  selected financial data in the Exhibit 13 of its
  [FY2004](https://www.sec.gov/Archives/edgar/data/858877/000119312504158427/dex131.htm) and
  [FY2007](https://www.sec.gov/Archives/edgar/data/858877/000119312507202552/dex131.htm) 10-Ks. Share prices are
  daily closes from Yahoo Finance. The Singapore banks' figures are from the
  [DBS 3Q26 trading update](https://www.dbs.com/iwov-resources/images/investors/quarterly-financials/2026/3Q26_trading_update.pdf),
  [OCBC's 3Q26 results release](https://www.ocbc.com/group/media/release/2026/ocbc-group-third-quarter-2026-results)
  and [UOB's five-quarter financial highlights](https://www.uob.com.sg/investor-relations/financial/financial-highlights.html).
  The script that draws every figure and recomputes every multiple and implied growth rate is
  [`diagrams/03-figures.py`](diagrams/03-figures.py).
- **On valuation as a discipline:** Aswath Damodaran's [data and teaching pages](https://pages.stern.nyu.edu/~adamodar/)
  at New York University's Stern School of Business — free spreadsheets for every model in this section, and yearly data on multiples by industry.
- **On reverse DCF:** Michael Mauboussin and Alfred Rappaport, *Expectations Investing* (revised edition, 2021).
- **On base rates for growth:** Michael Mauboussin, Dan Callahan and Darius Majd,
  *The Base Rate Book* (Credit Suisse, September 2016; listed on
  [Mauboussin's writing page](https://www.michaelmauboussin.com/writing)) — how often companies of each size have
  sustained each rate of sales and earnings growth.
- **On growth and value creation:** Tim Koller, Marc Goedhart and David Wessels, *Valuation: Measuring and
  Managing the Value of Companies* (McKinsey, 7th edition, 2020), chapters 2–3, where the value-driver formula
  of §4 is derived.

---

### What's next
🔵 **PREPARED 2026-11-28.** You can now put a price next to the statements: build the bridge from market
capitalisation to enterprise value and keep every multiple's numerator and denominator on the same claim; read a
P/E as a price for growth above $1/r$; set up a two-stage DCF and state its result as a range; derive the
justified P/E and P/B from growth, return on equity and the required return, and see why growth at a return equal
to $r$ is worth nothing; run a reverse DCF and turn a price into a question about growth you can check against
the record; and explain, with Cisco's numbers, why a good business can be a bad investment.

This **closes Module E08** and with it the goal-3 half of the plan (digesting financial reports). Next,
**E09 §1 — risk, return and compounding**, which opens the investing modules by taking apart the one number this
section assumed: the required return of 9%.

Read this one and bring any questions. **§11 Applied** will be added from that session.
