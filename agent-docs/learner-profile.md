# Learner Profile — Zhang Zhou

> **Shared, canonical profile of the learner this repo is teaching.** All AI agents (Claude, Codex,
> Cursor, …) should read this for context and keep it current. Lives in `agent-docs/` per the repo's
> multi-agent rule. Update it when a learning session reveals something new about skills/gaps.

Last updated: 2026-12-04 (v77 (2026-12-04 — **course: M03 Ch3 §4 (distribution: replication, partitioning, CAP and PACELC) FINALIZED → Ch3 COMPLETE** (prepared 2026-12-01). One question, asked from his job rather than the body: *'My question is related to the RDS in my products. I know in prod we have DB instances in multiple zones. What are their detailed setting?'* — the TRANSFER reflex: he maps a section onto the systems he runs. Reading the live configuration answered it, and **disproved his premise**: of two products built from one template, only one database was Multi-AZ; the other was a single instance, and a DB subnet group spanning two zones had made it look like two. He acted on it at once (work tickets to switch it on and to align the two stacks). **§11 Applied**: Amazon RDS's four deployment options mapped onto §2's settings (Table 12: Multi-AZ DB instance = synchronous block-level mirror, standby unreadable, 60–120 s failover; Multi-AZ DB cluster = semi-synchronous `ANY 1` with readable readers, under 35 s; read replica = asynchronous, manual promotion; Aurora's six-copy storage); three production instances' CloudWatch WriteLatency at equal load (Figure 5, Table 13): single-AZ 0.56 ms per disk write against 2.9 and 5.7 ms for Multi-AZ — §2's round-trip cost seen in production; how to read what you have (`describe-db-instances`), switching it on (no downtime; AWS advises the replica route for busy production), what Multi-AZ does not cover (mistakes, the region, dropped connections, a slow primary). Public repo: product names and accounts left out. Body unchanged. Lessons for authors: (1) infrastructure sections should end with how to *read your own configuration*, because the learner's mental model of what is deployed can be wrong; (2) a production metric is a legitimate 'measurement' for an Applied section when a laptop cannot reproduce the setup, labelled as observation, not experiment.))
Prior: v76 (2026-12-01 — **course: M03 Ch3 §3 (graph databases) FINALIZED.** One question: Neo4j's fixed cost per call — the GENERALISATION reflex (product or category?); §11 measured it; the cold-JVM defect in the body was corrected — see the v76 note.)
Prior: v75 (2026-11-28 — **hobby econ E08 §2 (common size, trends, annual report) FINALIZED.** A quiet read: no questions; body unchanged, no Applied section — see the v75 note.)
(v67 2026-10-29 M03 Ch2 §1 what a transaction guarantees finalized — one question asked from a FIGURE label ('REPEATABLE READ + retry'): every method named in a chart must be resolvable at the figure; v66 2026-10-27 hobby econ E07 §4 the cash flow statement finalized — the SECOND quiet read; v63's commitment kept: no body patch, and E07 §5 written more arguable (a Contested box per section, position-taking self-checks, open cases); v64 2026-10-16 M03 Ch1 §3 query planning finalized — 'What is bitmap?' and 'I need detailed explanation' on the joins: name the data structure under every operator and teach an algorithm by trace before its cost; then 'where are the controls?', answered as a five-level ladder ordered by what each control gives up; v63 2026-10-14 hobby econ E07 §3 the balance sheet finalized — the FIRST zero-question read; recorded rather than graded, three indistinguishable causes, no body patch, and a forward test (Table 10) plus the rule that two quiet reads in a row means make the material more arguable; v62 2026-10-10 hobby econ E07 §2 the income statement finalized — both questions audited the instrument: what the statement is permitted to say, and at what resolution; v61 2026-10-09 M03 Ch1 §2 normalization finalized — the architect shape: 'X is one fix, Y another — give me the selection criteria' (materialized view vs cache), answered as eight ordered criteria plus a correction that PostgreSQL has no result cache; v60 2026-10-08 hobby econ E07 §1 the accounting equation & double-entry finalized, opened E07 — he stopped stopping at gaps and began DERIVING the omitted half and bringing it for adjudication, which produced the standing rule to supply the account, the hidden premise and above all the MAGNITUDE; v59 2026-10-05 M03 Ch1 §1 the relational model finalized, opened M03 — v55/v58 crossing into the course track, one question about what a constraint actually buys; v58 2026-10-02 hobby econ E06 §4 finalized → closed E06 — four v55-style unbound-term halts plus a conservation instinct: 'who was losing money then?'; v57 2026-09-28 M02 Ch4 §2 running a real-time system finalized → CLOSED Ch4 and M02 — a FIVE-QUESTION DESIGN REVIEW of his own production system, answered as a ranked table of ceilings with units; v56 2026-09-27 M02 Ch4 §1 push-vs-poll finalized — he brought a production SYMPTOM plus his own proposed fix (SSE for the arena refresh bug) for a yes/no verdict; the answer was no, the log not the transport is the fix; v55 2026-09-22 hobby econ E06 §3 bonds & fixed income finalized — six interventions, not one of them a challenge to a conclusion, every one a halt at an unbound token (*name the REFERENT*, one level below v54's *name the denominator*), refined by v58 into: the halt comes at the term he must ACT on; v54 2026-09-17 hobby econ E06 §2 stocks/equity finalized — he brought HIS OWN PORTFOLIO and asked 'name the denominator' three times; v53 2026-09-16 M02 Ch3 §2 TLS-in-operation finalized → CLOSED Ch3 — the INVERT-THE-MECHANISM'S-DIRECTION reflex on HSTS `preload` (adding it is purely additive; REMOVING it enforces a revoked rule against users you cannot reach), the keeper that a control whose rollback needs the cooperation of the people it is locking out is NOT reversible, and the session that established rule 9 (self-check answers) corpus-wide; v52 2026-09-11 hobby econ E06 §1 what-financial-markets-are PREPARED then FINALIZED in one session — OPENED Module E06 and the whole third act; v51 2026-09-04 hobby econ E05 §3 capital-flows-and-crises finalized — CLOSED Module E05 and the open-economy arc; he ran the section's own optional stress-test exercise UNPROMPTED on China and then handed over a THIRD-PARTY argument for adjudication. v50 2026-09-05 M02 Ch3 §1 what-HTTPS-guarantees finalized — §11 = cert-is-public/key-is-secret, the three meanings of "compromised", and the keeper that BOTH revocation AND detection barely work; first outing of the "who operates this defence?" reflex, and v49 2026-09-04 hobby econ E05 §2 exchange rates & the balance of payments finalized — the SCOPE-CONDITION attack (he asked what the model ASSUMES, not what it predicts): monetary sovereignty decomposed into FOUR separable attributes (issue it · debt denominated in it · residents use it · it floats) so the theory RE-PARAMETERIZES rather than breaks; what breaks without it = the ER absorber (internal devaluation paid in UNEMPLOYMENT — Greece ~27%) and the LOLR (self-fulfilling runs, the euro doom loop), with **Singapore vs Greece structurally identical and the entire difference FISCAL SPACE**; the named replacement framework = **OCA theory (Mundell 1961)**, which the Eurozone fails on all four criteria; dollarization as a credibility-for-flexibility trade, and currency mismatch FLIPPING THE SIGN into contractionary devaluation + 'fear of floating'; teach-forward = name the hidden assumption, decompose it, hand him the named replacement framework, v48 2026-09-02 M02 Ch2 §3 content negotiation + the HTTP versions (1.1→2→3) finalized → CLOSES Ch2 'HTTP deeply' (§1 semantics · §2 caching · §3 negotiation/versions), v47 2026-08-14 hobby econ E05 §1 trade & comparative advantage finalized — CONFIRMS+EXTENDS-UNPROMPTED flavor of framework-as-lens (dynamic gains/EOI-vs-ISI; trade war = political economy not efficiency); trade/global-economy = a strong-prior-intuition domain for him, and v46 2026-08-26 M02 Ch2 §2 caching & conditional requests finalized — body untouched, ZERO questions on the technique (freshness vs validation; the four Cache-Control name-lies; ETag/validators; private→shared hierarchy; the payoff that the SAME conditional machinery IS optimistic concurrency, If-Match→412 fixing §1's 409 lost-update); §11 Applied = ONE DEFINITION request off the diagrams — *what is a reverse proxy?* → forward vs reverse = WHICH SIDE IT FRONTS, and the click: he already runs FOUR (API Gateway/ALB/CloudFront/nginx) → LB/API-GW/CDN are not alternatives to a reverse proxy, they ARE specialized ones; NEW SHAPE: some sessions are vocab-completion, not co-derivation, v45 2026-08-14 hobby econ E04 §3 the policy mix FINALIZED → CLOSED E04 — read the current 2026 US economy off the mix in an ITERATIVE self-correcting chain he drove: real rate ~0 not tight (nominal vs ~4% inflation), the dollar paradox = thin real rate + fiscal/Fed-independence risk premium → EM sign-flip, CA = S − I (capital inflow IS the trade deficit; the claimed narrowing was a base-effect mirage, goods deficit a record), and his UNPROMPTED peer-level insight = deficit-financed PRODUCTIVE investment as the intertemporal/development current account (validated + 3 conditions), v44 2026-08-20 M02 Ch2 §1 HTTP semantics — methods / status-codes / idempotency finalized → opens M02 Ch2 (HTTP deeply); body untouched, engaged where it met his AWS reality; the idempotency-key thread (safe/idempotent methods, the 409 lost-update that v46's If-Match→412 later fixed), v43 2026-08-14 hobby econ E04 §2 deficits/public-debt FINALIZED — he read THREE SOVEREIGNS US→Japan→China off the debt master eqn Δb=(r−g)b−p that HE built (v38 right-mechanism pole: validate + name the tradition + add the ONE structural limit — US=financial-repression+supply-side-bet, Japan=four own-currency cushions + Fed-cut escape valve, China=off-sovereign hidden debt ~300%→Japanification); learner CAUGHT a shipped render trap via screenshot (an opening dollar-sign glued to a hyphen), v42 2026-08-13 hobby econ E04 §1 taxes/spending/budget FINALIZED (opens E04) + §2 prepared — §10 = a 3-thread GOVERNMENT-FAILURE argument he reconstructed from first principles (Friedman 'spending is the true tax' + Buchanan fiscal-illusion; Hayek/Niskanen minimal-state steelman → comparative-institutional reframe; his clarified position = CAPACITY-GATED govt NOT small-govt — Fukuyama state-capacity, the capacity×size 2×2); the v39 framework-as-lens mode turned on POLITICAL ECONOMY, value = name-the-tradition + one honest correction each, v41 2026-08-12 M02 Ch1 §1 how-a-request-travels finalized → opened M02 Networking — body untouched but he engaged HARD (the OPPOSITE POLE from v37's zero-question SWE doctrine) because the IPv4/IPv6/NAT paragraph became a real AWS decision (§11 Applied, the IPv6 thread he drove): adoption about 45–50% split by side of the connection; AWS's Feb-2024 public-IPv4 hourly charge = scarcity-pricing (IPv6 free); v6 hasn't won = no backward-compat + NAT + chicken-and-egg → permanent dual-stack; pure-IPv6 answer = backend YES / public ingress NO (thin dual-stack edge CloudFront/ALB/API-GW) / egress needs NAT64+DNS64 for v4-only third-party APIs; teach-forward: for infra/systems LEAD with the real cost/ops decision, his AWS/serving practice is the anchor, v40 2026-08-11 reading #13 — the majority-machine web (career) + atom-thin transistor (hobby); **NEW MODE: returns a COMPLETE MULTI-CLAIM THESIS and expects triage** (corrective = DECOUPLE ×3, RE-FUSE ×1 → the standing refinement now has three shapes: re-rank / decouple / re-fuse); **MAJOR background correction — his decade was MAGNETIC-DISK / HDD recording-media, NOT silicon fab** (all prior 'semiconductor' hooks re-aimed; HDD SNR↔stability↔writability *is* the transistor's short-channel↔thickness↔mobility trilemma, both escaped by breaking a welded coupling), v39 2026-08-07 hobby econ E03 §5 PBoC finalized → Module E03 COMPLETE; §10 two map-building threads — the PBoC's multi-objective, NOT-independent mandate (dual internal+external currency-value = the trilemma restated as a legal duty), and a world map of central banks on the trilemma triangle + an abbreviation key he requested; established the FRAMEWORK-AS-LENS-ON-THE-REAL-WORLD mode ("where does everyone else sit?"), (v38 2026-08-06 hobby econ E03 §4 MAS finalized + §5 PBoC prepared — MAS/FX: two of three threads were his own correct generative insights (intervention asymmetry — unlimited to hold SGD down vs finite reserves to hold it up → reserve growth = the appreciation-pressure fingerprint; offshore returns move the rate only if CONVERTED) ⇒ on MAS/FX he generates correct mechanism, value = validate+sharpen+name; he ALTERNATES this right-mechanism mode with the v32/v35 mis-located-premise mode — plan for both; §5 PBoC = the trilemma's third corner (capital controls, 强制结汇 → about 4tn USD reserves → RRR-sterilization, allocative-not-independent PBoC, CNY/CNH split), v37 2026-08-04 M04 Ch2 §3 module/file boundaries → Ch2 (Decomposition) COMPLETE — body untouched, no questions; the codebase-scale zoom-out: package-by-feature vs -by-layer, the Acyclic Dependencies Principle, Stable Dependencies/DIP + ports & adapters, and §5's unifying *seams become module edges*; opened M02 Networking Ch1, v36 2026-08-03 reading #12 (post-quantum crypto migration + the collapsing quantum-codebreaking resource estimate) — self-declared rare domain gap: quantum computing AS A TECHNOLOGY is novice ground while the physics is native (⇒ teach the tech + its economics, never the physics); delivered a CREDIBILITY-RANKED, hype-tiered map (tier-1 simulation = the only structural case), and the corrective move was a DECOUPLE (practical claim TRUE / structural claim FALSE), not a re-rank, v35 2026-08-01 hobby econ E03 §3 monetary policy — the Fed model finalized (Module E03 → §4/§5 remained); the four-step outward chain from "how does the Fed create/drain reserves?" (closed-system reserves · IORB = reserves-are-Fed-deposits · bank-only settlement layer · QE-secondary-market + the validated credit-neutrality insight); the "mis-located premise" pattern ×4 in one session, v34 2026-07-30 M04 Ch2 §2 refactoring-a-monolith finalized — body untouched, no questions on the technique; whole session drove §7 into a meta-question (now §10 Applied): coding harnesses (Claude Code/Cursor/Codex) do NOT encode the refactoring doctrine in their injected system prompts — those carry operational/tool-use hygiene, not SWE methodology (verified vs Claude Code's own visible instructions); three-layer model = system prompt (mostly no) · post-training (soft disposition, degrades under vague/large asks) · project instructions = the deterministic lever he controls (CLAUDE.md/.cursor/rules/AGENTS.md). **NEW SIGNAL: engagement tilts to the systems-of-work / agent-governance layer**, not the SWE technique he owns. Artifact: had me author a user-level Claude Code `refactor` skill (~/.claude/skills/refactor/, cross-project); Cursor .cursor/rules equivalent to follow, v33 2026-07-26 reading #11 eBPF/`sched_ext` + redefining the SI second — Story 1 became a LIVE HARDWARE DEBUG of his Meteor Lake ThinkPad (thermal throttle correctly localized by exemplary empirical method; the mis-*ranked* remedy — "migrate to a cooler core" is the weakest knob; real levers thermald → PL1 cap → FPS cap → repaste); a career reading now works as a LAUNCHPAD FOR REAL WORK, v32 2026-07-25 hobby econ E03 §2 interest rates — the mis-*located* variant (government can't decree Treasury yields, but the instinct relocates onto issuance composition → the 2024 ATI "stealth QE" debate; inversion is a FORECAST not pressure), v31 2026-07-24 M12 Ch2 §4 multimodal/representation → Ch2 COMPLETE — the projector-as-universal-adapter; independently re-derived CALM + LangBridge; representation/multimodal architecture is a peer-level generative axis (NOT the audio application-consumer read), v30 2026-07-22 reading #10 diffusion-LLMs (career) + private-fusion (hobby) — UNUSUAL: both halves became deep discussions; he proposed the right serving-economics himself (diffusion = single-user/low-batch win, HBM→FLOPs, load×SLO crossover) + an original dual-mode AR+diffusion idea → confirms **AI architecture *design* is a peer-level generative axis**; fusion rare-earth question = the v24 physical-magnitude-rank pattern again (re-ranked tritium ≫ HTS-fab ≫ RE-refining ≫ ore); reading-track dating rule set here (filename/header = CREATION date, finalize date in footer only), v29 2026-07-21 hobby econ E03 §1 money & bank credit → opens Module E03 — generative macro-synthesis (multiplier-as-ceiling, loan-demand throttle, US–China symbiosis; corrected: China's export-M2 was sterilized, r→0 ≠ unlimited borrowing), v28 2026-07-15 M12 Ch2 §3 audio/TTS (application-vs-understanding split), v27 2026-07-12 M01 Ch4 §3 (I/O dominates latency) → Ch4 core complete, v26 2026-07-10 reading interp/Vera-Rubin,
v25 2026-07-07 hobby econ E02 §4 → Macro E02 complete, and v24 2026-07-07 M01 Ch4 §2 I/O multiplexing, are archived
in the history log; their durable signal is distilled into the sections below.)

Earlier entries (**v23 → initial calibration**, 2026-06-08 … 2026-07-06) are archived in
[`learner-profile-history.md`](learner-profile-history.md), the append-only change log. Their durable
signal is already distilled into the sections below (skill map, gaps, preferences, per-track progress);
read the history only for the chronological "how we got here" trail.

## Background
- PhD in applied physics; **10 yrs materials / failure analysis in magnetic-disk (HDD recording-media)
  manufacturing** — *corrected by him 2026-08-11; earlier entries in this file and in the reading/course
  archive say "semiconductor manufacturing", which is **wrong**. Treat every pre-2026-08-11 "his
  semiconductor world / his old fab" reference as meaning **thin-film magnetic media**, not silicon wafer
  fab.* The distinction is load-bearing for analogies:
  - **What he actually owns:** sputtered thin-film stacks, **granular microstructure** (grain size *and its
    distribution*, grain-boundary segregants, intergranular exchange decoupling), crystallographic texture
    and seed/underlayers, sub-nm overcoats and interfaces, and the surface/defect metrology that goes with
    it (AFM/MFM, TEM, XRD, magnetometry). **He thinks in distributions and yield statistics over a
    polycrystalline film, not in single-crystal device physics.**
  - **What he does NOT own:** silicon front-end process (implant/dopant chemistry, silicide, gate-stack
    ALD, lithography/patterning), transistor device physics as a daily tool.
  - **The three bridges that do transfer** (validated 2026-08-11 on the 2D-transistor reading): (1) *the
    microstructure sets the device statistics, not the mean* — grain boundaries and point defects as the
    yield-limiting variable; (2) *the scaling trilemma* — HDD's SNR ↔ thermal stability ↔ writability
    (superparamagnetic limit) is structurally the same shape as short-channel-control ↔ body thickness ↔
    mobility, and both are escaped by **changing the material/mechanism** rather than pushing harder;
    (3) *HAMR as the insertion precedent* — a ~15–20-year materials-and-interfaces program where the
    binding constraint was one component's reliability, not the headline physics. Use these instead of
    silicon-fab framings.
- ~1 year as an AI Engineer (building web apps + data pipelines). Strong analyst, fast learner.
- Works primarily by "vibe coding" with AI agents (Cursor, Claude). **Goal is to read & understand
  code with AI help, not to hand-write it.**
- Time budget: ~2–3 hrs/day on upskilling.

## Goals
- Become a full-stack developer **and architect**.
- Understand all model types (LLM, image, multimodal, audio) and apply them in agentic frameworks.
- Stay current on latest tech / tool stacks.
- (Low priority, added 2026-10-22) Understand the **design philosophy** of the major programming languages, their pros and cons, and how to choose one for a task — not their syntax or packages. Scheduled as M16 / Phase 7 in `courses/plan.md`, after the current plan.

## Calibrated skill map

**Strengths:**
- Python — comfortable, idiomatic enough (Pydantic, SQLAlchemy, asyncio).
- Pragmatic distributed-systems patterns — event-driven orchestration, advisory locks, idempotency,
  retries — applied successfully in his projects.
- AI/LLM integration (practitioner) — multi-provider (Gemini/Vertex, SEA-LION, OpenAI-compatible/
  OpenRouter), structured JSON output, a deliberately framework-less "graph-lite" pipeline,
  multilingual translation, guardrails (SEA-Guard), Langfuse tracing.
- **LLM inference serving / deployment (hands-on, surfaced 2026-06-14)** — has run models on **vLLM**
  (tuned `gpu_memory_utilization`) and **llama.cpp** (CPU/GPU layer offloading via `-ngl`). Operates these
  but wanted the *mechanisms* behind the rules-of-thumb (got: PagedAttention internal-vs-external
  fragmentation, KV-pool sizing & derating, sequential bandwidth-bound offload). Pair the serving track
  (M07/M08/M13) with this real experience; he learns it fastest anchored to a knob he's actually turned.
- **LLM theory & architecture — a genuine STRENGTH, not a gap (recalibrated 2026-06-10 from two of his
  own technical decks).** He understands transformers, attention math (QKV, the O(n²) quadratic cost,
  the explicit KV-cache VRAM scaling), tokenization, embeddings, and training-vs-inference *cold* — and
  goes far beyond: efficient-attention lineage (prompt/semantic compression → sparse attention/BigBird →
  linear attention via the kernel trick & associativity → linear-attention-as-RNN/RetNet → Titans
  test-time-memory with surprise/forget gates, MAC/MAG variants); and frontier training internals (MLA
  low-rank KV compression, DeepSeekMoE auxiliary-loss-free load balancing with bias-only top-k, MTP,
  FP8 mixed-precision with FP32 master weights, block-wise quantization with power-of-2 scalers, RLHF /
  rule-based-reward RL, R1-Zero/R1 pipeline, distillation). He reads and *critiques frontier papers*
  (DeepSeek V3/R1, Titans, RetNet) and reasons about them at the level of a strong ML engineer. **Do NOT
  teach him LLM fundamentals — pitch the AI-algorithm track at frontier/paper-critique level or skip it.**
  **BUT (his own words, 2026-06-10): the strength is LLM-specific.** Real **gap in other model types —
  image/diffusion, audio, video, TTS** — has not read papers on them. This is the genuine AI gap and
  serves his stated goal ("understand all model types"). → **M12 Ch2 (Beyond text) is the AI thread to
  keep and teach properly**, pitched at his level (frontier, architecture-deep, physics lens welcome).
  M12 Ch1 (how LLMs work) = SKIP/known. **Refined 2026-07-15 (v28): separate *understanding* from *use*.**
  The conceptual bodies (image §1, video §2, audio §3) land well and go **untouched** — the *understanding*
  gap is closing. But for models he'll **apply rather than build** — **audio especially, his own words
  ("more likely to work on the application side")** — he wants **application-side model *selection***: ranked
  SOTA-plus-open toolkits keyed on the **dominant lever + honest limits + license gate + self-host (RTX 4070)
  feasibility**, NOT internals. This is the opposite of his LLM stance (peer-level paper-critiquing builder).
  Pitch use-oriented non-text material accordingly; flag currency (these models churn monthly).
  **Refined again 2026-07-24 (v31): the understanding-vs-use split is MODALITY-SPECIFIC, not general to non-text.**
  On **audio** he's an application-consumer (above); but on **representation / multimodal *architecture*** (CLIP,
  contrastive learning, the projector, VLM fusion — M12 Ch2 §4) he is squarely the **peer-level builder** — he
  independently re-derived two real published architectures in one session (CALM-style cross-model representation
  reuse; **LangBridge**-style cross-lingual encoder injection). So: for non-text *understanding/architecture*, teach
  at frontier/paper level and let him generalise (he spontaneously reaches "X is a modality"); reserve the
  lever/limit/license *selection* treatment for the *use*-oriented slices (audio tools, embedding-model choice for RAG).
- SQL — basic-solid; parameterized queries.

**Gaps (consistent across BOTH repos = real signal):**
1. **Code decomposition / modularity** — recurring monolithic files (`process_no_waiting.py` 2,434 LoC;
   `ArenaPage.jsx` 3,270 LoC). *(Refined 2026-08-04, M04 Ch2 §2–§3: the gap is **applying** decomposition at scale /
   under time pressure, **not knowing** it — the whole Ch2 doctrine (cohesion/depth, refactoring moves, dependency
   direction) drew **zero questions**; the monoliths were built fast, not from ignorance. Teach the remaining
   SWE-technique material higher/faster and lead with the novel angle.)*
2. **Testing discipline** — sparse/absent, especially in solo work; no CI test gates in arena.
3. **Type safety** — loose `Dict[str, Any]` in Python; **zero TypeScript** in frontend.
4. **Frontend / JavaScript fundamentals** — beginner-to-mid; can vibe React hooks/router/context but
   lacks browser/DOM/JS-core mental models; DRY violations (duplicated app code across two SPAs).
5. **LLM reliability & evaluation** — basic JSON-parse fallback; no eval framework; thin prompt-reliability strategy.
6. **Observability depth** — basic logging in solo work.
7. **CS fundamentals depth** — ~50% LeetCode medium; DS&A + C basics; likely gaps in OS/concurrency
   theory, networking internals, deeper storage/consistency theory. He *wants* these from first principles.

**CLOUD — CORRECTED (his own words, overrides the code survey):** cloud is NOT a prior strength.
**Zero cloud experience before this job**; learned AWS/GCP just-in-time as projects required. Has an
average grasp of the *specific components he's used* but no picture beyond them. Explicitly wants
cloud fundamentals from scratch + a real **AWS vs GCP vs Azure** comparison. (The earlier "cloud
strong" read came from project code that was likely heavily AI-assisted.)

**Cyber security** — explicitly requested as its own training track (not just deploy hygiene).

**Important caveat (repos):** `aquarium-main` is a team repo with pre-existing strong CI/conventions,
so its surrounding maturity is NOT all his; `arena-concept-experiment` (mostly solo) is the cleaner
signal of independent capability. Both repos are **actively maintained and may be heavily refactored**
— treat their current code as illustrative, not fixed. He may directly implement improvements the
learning surfaces.

## Learning preferences (kickoff 2026-06-08, incl. follow-up feedback)
- **Deep, low-level foundations matter to him** — likes to understand how things work underneath
  (e.g. OS internals & Linux/macOS/Windows differences; relational vs graph DB design, efficiency,
  security). Front-load fundamentals.
- **Balanced interleave** across CS / software-engineering / AI (not one scope at a time).
- **Concept-first, light coding** — build mental models, learn to read/judge code; hands-on optional.
- **Comparative framing** preferred where technologies compete (OSes, DB types, cloud providers, frameworks).
- He's happy for the agent to set the learning sequence; he'll redirect mid-way as interests shift.
- **He engages hardest at the *systems-of-work / agent-governance* layer** *(added 2026-07-30, M04 Ch2 §2)* — for
  SWE-technique material he already owns (e.g. refactoring), the live question for him is not the technique but **how AI
  agents are actually steered/constrained**: what's in a harness's injected system prompt vs post-training vs *his own*
  project instructions, and how to **encode a discipline as a `CLAUDE.md` / `.cursor/rules` / `AGENTS.md` rule or a
  reusable skill** so agents follow it by default. Extends the v28 read ("engages hardest when abstract material meets a
  system he wants to build/use") up to the agent-tooling meta-layer; fits his **architect goal + ops strength**.
  **Teach-forward:** pair a SWE-technique section with its agent-tooling angle (how to make an agent apply it reliably).
- **For a domain he is NEW TO, give a credibility-RANKED map — not a survey.** *(Added 2026-08-03, v36, from the quantum-computing
  thread on reading #12; generalises the v28 audio-model-selection rule.)* When he says "I am not familiar with X," he is not asking
  for an introduction to X — he is asking **what X is actually for and whether the claims are real.** What works: sort the
  application areas into **tiers by strength of evidence**, state plainly which tier the marketing money sits in, **name the vendor
  incentive** behind a forecast, and give the honest scoreboard of what has actually been demonstrated. What does not work: an
  even-handed survey that treats every claimed application as equally likely. Note the two-layer case this revealed: a domain can be
  **novice as a *technology* while native as *physics*** — pitch the economics and the engineering trade-offs, not the underlying
  science he already owns.
- **On industry/strategy topics he returns a THESIS, not a question — triage it, don't teach it.** *(Added 2026-08-11,
  v40, reading #13.)* On mechanism questions he asks and integrates; on *where-is-this-going* topics he arrives with a
  complete multi-claim model and wants it graded. What works: **restate his thesis verbatim as a steelman first**, then go
  claim by claim — which holds as stated, which is **two claims wearing one coat** (split them), which **fails** and what
  survives of it, and which two claims he split are actually **one variable** (re-fuse them). Never re-teach the parts he
  has right; the value is entirely in the triage and in naming the shape of each error. **The corrective move now has three
  shapes** (extends the v36 refinement): **RE-RANK** a mis-ordered pair of magnitudes, **DECOUPLE** two claims bundled into
  one sentence, **RE-FUSE** one variable he has split in two.
- **He audits the VOCABULARY, not only the argument — never leave a qualitative term without its UNITS.** *(Added
  2026-09-17, v54, hobby econ E06 §2.)* The v52 point-by-point audit was aimed at *claims*; this one was aimed at a
  *word*. The body called dividends "sticky"; he came back with **"what is sticky? The absolute return per share? Or
  ratio? If ratio, what is the denominator? As price is fluctuating."** That is the same reflex one level lower, and it
  is now the reliable one: **three of five questions in that session were literally "name the denominator."** What
  works: state the **unit** whenever a term is qualitative or a claim is a ratio (sticky *in dollars per share*; a
  multiple *of what, forward or trailing, versus which comparable*), and prefer a stated unit to a hedge. What does not
  work: a term like "sticky" / "expensive" / "efficient" / "liquid" left to be inferred — he will stop and ask, and the
  answer usually turns out to be load-bearing rather than pedantic.
- **Capacity and cost questions: answer with a ranked table of ceilings, then say which ceiling each fix moves.**
  *(Added 2026-09-28, v57, M02 Ch4 §2.)* "How many users can we support?" has no single number — the answer is the
  lowest of several limits, with units, and every recommendation changes which one binds. He follows up by asking what
  the fix costs: **give real, dated list prices** (the AWS Price List API works from this machine), never recalled
  ones. When his own proposed design is right, **say yes plainly** and put the value in its conditions and its next
  ceiling.
- **When he brings HIS OWN POSITION rather than a framework, answer the position — including the part he did not
  ask about.** *(Added 2026-09-17, v54.)* He opened E06 §2's session with his actual portfolio ("I am only Singapore tax
  resident… mainly ETFs") and tested the body's claims against it. The value was not in confirming what he had right
  (he was right about Singapore) but in the adjacent fact his question could not have reached — **withholding deducted
  at source, and US estate tax, neither of which appears on a statement.** And **when he is right, say so plainly and
  then hand him the MAGNITUDE he did not have**: his "the index return is underestimated, right?" was correct, and the
  payoff was the number — the STI read **+0.4% on price against +95% total return** over the same seventeen years.
- **Name the data structure under every operator, and teach an algorithm by tracing it before costing it.** *(Added
  2026-10-16, v64, M03 Ch1 §3.)* "Bitmap heap scan" used throughout without saying what a bitmap is drew *"What is
  bitmap?"*; three one-sentence join descriptions drew *"I need detailed explanation"*. What worked: a four-row toy input
  traced through each algorithm with pseudocode, then the cost shape read off the trace. After a section on how a system
  decides, expect him to ask **where the controls are** — answer as a ladder ordered by what each control gives up.
- **Say which constants are derived and which are chosen — he will ask.** *(Added 2026-10-24, v65, M03 Ch1 §4.)* Shown
  $k = 366$ and $f = 282$, he asked whether they are fixed or tuned to the storage device. Answer the derivation first
  (page size, entry size, fill factor), name the one parameter a human chooses and at what level (compile time, per
  server), and when his hardware intuition is right in theory, give the model that says so before explaining why
  practice departs from it. Also: a term glossed in one vocabulary line (`VACUUM`) is not bound once a later mechanism
  depends on it — the v58 rule in the course track.
- **Every label in a comparison figure must be resolvable at the figure.** *(Added 2026-10-29, v67, M03 Ch2 §1.)* He
  reads figures as primary evidence and asked what Figure 4's "REPEATABLE READ + retry" bar was, although two sentences
  of prose explained it further down. A method named in a bar label — especially one only previewed from a later
  section — needs a definition in the caption or a key beside the figure, and a compound label (`X + retry`) must say
  what each part contributes. Measuring the answer before writing it also caught a body error ("takes no lock").
  **It recurred in a TABLE** *(v72, 2026-11-19, M03 Ch2 §4)*: Table 7's row "outbox + relay" was defined ~30 lines
  below the table, and that row label was his only question. Before shipping, scan every figure AND table label for a
  term first defined below it; introduce the design before the table and define it in the caption.
  **And in a table CELL** *(v73, 2026-11-19, M03 Ch3 §1)*: Table 13's verdict "probably nothing new" left him guessing
  what "new" referred to. A verdict cell must name the action ("keep PostgreSQL — add no store") and say when it flips.
- **Bind every symbol before you use it — he will not read past one he cannot resolve.** *(Added 2026-09-22, v55, hobby econ E06 §3.)* v54 established that he audits *vocabulary* ("sticky" in what units?). This session generalises it and is the stronger form: across six interventions he **challenged no conclusion at all** and stopped every single time at a **token used before it was defined** — a noun inside an expanded abbreviation (*call*, hiding inside "yield to call"), a notation taught only by example ("99-16+"), a list of named-but-unexplained conventions (ACT/ACT, 30/360, ACT/360), a variable that priced everything without provenance ($y$), an asserted limitation with no demonstration (the parallel shift), and a chart series he literally could not see. **He reads like a debugger: an unbound symbol halts execution.** What works: define the noun at FIRST USE even when it is the expansion of an abbreviation (rule 9 one level down); give the **rule**, not just a worked value; when naming a set of conventions, show what choosing differently does to the number; say where a variable COMES FROM (observed or computed); and for any asserted limitation, show one case with its magnitude. What does not work: a true statement he cannot check — **it reads exactly like a true statement he can**, which is why these survive drafting. **Calibration that follows from it: his friction is NOT conceptual.** He absorbed duration-as-centre-of-mass, the credit inversion, negative convexity and LDI without a word. Spend the marginal effort on surface — notation, conventions, definitions, legible figures — not on more depth.
- **The halt trigger is the term he must ACT on, not the term he first meets — and a persistent profit demands a ledger.** *(Added 2026-10-02, v58, hobby econ E06 §4; refines the v55 bullet above.)* Two findings. **(1)** *arbitrage* was used from §2.3 onward, and he read past it through three further sections, asking what it meant only once he had **constructed a trade of his own** and needed to decide whether it qualified. So v55's "bind every symbol" is right but its timing was wrong: a term may sit unbound while it is **scenery**, and it halts the read the moment it becomes **load-bearing for something he is doing**. A glossary does not satisfy this; it requires asking which terms the reader will have to USE, and binding those properly — including inside the self-check questions, which is where this section's *fully hedged* failed. **(2)** He runs a **conservation check on any persistent profit**: shown that hedging a foreign bill returns the domestic rate, he immediately removed the hedge and asked what the difference buys, then asked **who is on the losing side**. The instinct is correct and should be met head-on, because finance answers it in three incompatible ways — **a transfer between parties, a risk premium paid across time, or a policy subsidy borne by people who never traded** — and with no counterparty to find he will otherwise read the profit as impossible or as fraud. **What works: name which of the three it is, in the same breath as the profit.** **It holds in the course track too** *(v59, M03 Ch1 §1)*: "an unindexed foreign-key column" left the table unbound, and he stopped to ask which end — for any rule about a relationship, name the END it applies to.
- **Supply what he cannot derive — the account, the hidden premise, and the MAGNITUDE — because he will derive the rest himself.** *(Added 2026-10-08, v60, hobby econ E07 §1; the third step of the v55 → v58 → v60 progression recorded in the two bullets above.)* He has stopped halting at gaps and started **filling them and bringing the fill for adjudication**. Both questions in this session were the same move: the material gave one side of a two-sided mechanism, he **ran the identity the section had just stated**, derived the other side, and asked whether he was right. He was, both times. **Three consequences for how to write for him.** **(a) State constraints exactly, because he will run them** — a loose statement produces a confident wrong answer rather than a question. **(b) Expect him to reconstruct an omitted half correctly**, so the material's value is no longer the half itself but the part that is not derivable: *which* account the other entry landed in, and *which premise he held fixed without noticing* (his 'equity is flat' was true for the case in front of him and false one case over). **(c) Size every mechanism.** When he proposes a correct cause, the useful answer is never 'yes' — it is 'yes, and it accounts for roughly this much of it, against this alternative, and here is the case where it dominates instead.' **A mechanism being real and a mechanism being the cause are different claims, and the distance between them is arithmetic.** This is the same service v58 found was owed on the carry trade, so treat it as standing.
- **Say where each number lives and whether it is audited — he audits the instrument, not just the reading.** *(Added 2026-10-10, v62, hobby econ E07 §2; the fourth step of the v55 → v58 → v60 → v62 progression recorded in the bullets above.)* He has moved from halting at gaps, to running a conservation check, to deriving the omitted half, to **asking what the reporting system is PERMITTED to say and AT WHAT RESOLUTION.** Both questions in this session were of that kind: *may a company choose which line a discount lands on?* (it may not) and *does per-product data exist at all?* (revenue coarsely, profit essentially never). **Two consequences for how to write for him.** **(a) Teaching what a line means is no longer enough — name the note it lives in, and flag MD&A or commentary versus audited statement**, because the two have different standing and he will ask which he is holding. **(b) State a method's ceiling at the moment you teach the method.** §3 derived a margin gap between two companies so convincingly that the natural next move is to do it per product — which no filing supports — and the section left him to discover the floor himself. **A technique taught without its limits is a technique he will over-extend, confidently.**
- **Do not read a quiet session as a grade — record it, name what would distinguish the causes, and change nothing.** *(Added 2026-10-14, v63, hobby econ E07 §3; the first zero-question read in the log.)* Silence has three causes that look identical from inside the session: the material anticipated the questions, the read was lighter than usual, or **the material was pitched below where a question would form** — and the third is the dangerous one, because a section that asserts rather than argues produces agreement, which is not understanding. **Three rules follow.** **(a) Never patch a section on the basis of silence.** Every useful Applied section so far was driven by something specific he said; inventing an omission to fix is guessing dressed as diligence. **(b) Make the silence testable forward.** Name the claims the next section puts weight on, with their failure signatures, so a gap surfaces in the next read instead of compounding. **(c) If two quiet reads happen in a row, make the material more arguable** — state the contested cases as contested instead of resolving them in the prose — since that is the only one of the three causes the material can act on. **Applied 2026-10-27 (v66):** E07 §4 was the second quiet read, so E07 §5 closes every content section with a *Contested* box (both sides with numbers, where the section lands and when it would be wrong), asks position-taking self-checks, and asks him for disagreements. **(d) If a third quiet read follows an arguable section, ask him directly how he is reading** — a process question, not a self-assessment. **Applied 2026-11-08 (v69):** E07 §5 was that third read (no question, no disagreement with any of seven *Contested* boxes). The question was asked in the finalize session, and E07 §5 §11 Table 10 maps the possible answers to E08's shape. **(e) A fourth cause, added v69: he may read reference-heavy sections AS A MAP** — keep that a trap exists and where it is, look up the rest on demand (his own words in v68). Under that reading silence is the expected output, not a miss. **RESOLVED 2026-11-08 by his direct answer:** he reads closely in one sitting and asks when in doubt, so **a quiet read means understood and agreed. Do not treat silence as a signal to act on any more, and do not tune material to provoke questions.** Keep the Contested boxes; make self-checks computed problems, not positions.
- **Bilingual (English + Chinese).** Reads economy/business news and reports in Chinese as well as English.
  Material stays in English but should **gloss key concepts/terms in Chinese**, giving **both Mainland (大陆,
  简体) and Taiwan (台灣, 繁體)** forms and flagging genuine terminology differences (not just script). Rule
  recorded in [`authoring-conventions.md`](authoring-conventions.md) §5. *(Added 2026-06-20, Econ E01 §3.)*

## Learning progress (course track)
- **2026-12-04 — M03 Ch3 §4 (distribution: replication, partitioning, CAP and PACELC) ✅ finalized → Ch3 COMPLETE**
  (prepared 2026-12-01). One question, from his job: what the multi-zone settings of his production databases are →
  **§11 Applied**: RDS's four deployment options in §2's terms (Table 12); Multi-AZ costs 2.9–5.7 ms per disk write against
  0.56 ms single-AZ at equal load in production (Figure 5, Table 13); reading, enabling and the limits of Multi-AZ. The
  check found one of his two products was single-AZ, against his belief. **Durable signal:** he transfers each section
  to the systems he runs — give infrastructure sections a 'read your own configuration' step. **Next:** M03 Ch4 §1.
- **2026-12-01 — M03 Ch3 §3 (graph databases: Neo4j and PostgreSQL recursive queries) ✅ finalized** (prepared
  2026-11-20). One question → **§11 Applied**: Neo4j's fixed cost per call and whether every graph database pays it.
  Measured (Table 8): 0.20 ms warm from Python, two-thirds of it the pure-Python driver; Memgraph 0.15, FalkorDB
  0.075, Apache AGE 0.042, PostgreSQL 0.044 ms. The first run's 0.34 ms was a cold JVM: body and Figure 2 corrected
  from a warm re-run (PostgreSQL faster at 1–2 hops, tied at 3). **Durable signal:** he generalises — asks whether a
  measured number belongs to the product or the category; attribute every quoted cost to its layer.
  **Next:** M03 Ch3 §4 (distribution: replication, partitioning, CAP/PACELC).
- **2026-11-20 — M03 Ch3 §2 (document stores: MongoDB and PostgreSQL JSONB) ✅ finalized** (prepared 2026-11-19).
  No questions — body unchanged, no Applied section. **Next:** M03 Ch3 §3 (graph databases).
- **2026-11-19 — M03 Ch3 §1 (key-value stores: Redis and DynamoDB) ✅ finalized** (prepared the same day). Three
  questions → **§12 Applied**: Firestore vs DynamoDB (Table 14 — same serverless role, document vs key-value model;
  Standard edition rejects unindexed queries, Enterprise scans); Table 13's last row reworded to "keep PostgreSQL"
  with its exceptions (batching, DB CPU, expensive non-PK lookups); Tables 15–16 = public Redis/DynamoDB use cases
  and the five symptoms that PostgreSQL-only has hit a limit. **Durable signal:** he has not yet needed NoSQL and is
  right to be sceptical; justify any added store by a measured limit or a named public case, never by fashion.
  **Next:** M03 Ch3 §2 (document stores).
- **2026-11-19 — M03 Ch2 §4 (concurrency patterns) ✅ finalized → Ch2 COMPLETE.** One question: what Table 7's
  "outbox + relay" means → **§9 Applied**: outbox vs relay, one job each; measured one-order trace with a relay crash
  (Table 11, Figure 7): duplicate with the same `event_id`, removed by the inbox; operations (dead relay = delay, not
  loss). Body fix: the design is introduced before Table 7. **Next:** M03 Ch3 §1.
- **2026-11-09 — M03 Ch2 §3 (MVCC and locks in PostgreSQL) ✅ finalized.** Two questions on §1's hint bits and one
  on RDS upgrades → **§12 Applied**: why the bits are not set at `INSERT` (outcome unknown) or `COMMIT` (Table 12,
  Figure 7: commit 0.5–2.9 ms flat from 1 to 5M rows, 40% of the table already evicted at commit); who else sets them
  (Table 13: `VACUUM`, `CREATE INDEX`, autovacuum, and `COPY … FREEZE` rows born hinted and frozen); RDS minor vs major
  vs blue/green (Table 14) and why `pg_upgrade` leaves row headers alone. Chat answer on Multi-AZ minor upgrades
  corrected against AWS docs. **Next:** M03 Ch2 §4 concurrency patterns.
- **2026-11-02 — M03 Ch2 §2 (isolation levels, reproduced) ✅ finalized.** No question on the body. He said the matrix is
  hard to memorise but the traps and the engine differences are worth knowing, then asked for the three production
  backends he works on to be checked for isolation risks (done as a separate read-only audit; results went to his work
  tracker). → **§12 Applied**, written as patterns with no names (public repo): keep three mechanisms, not the matrix;
  four questions for code that writes (Table 7); the audit's findings (Table 8 — the serious ones were transaction
  boundaries and jobs running twice, not the level); `TRUNCATE` under REPEATABLE READ reads an empty table (Table 9);
  a swallowed error inside psycopg 3's `conn.transaction()` rolls back silently. **Next:** M03 Ch2 §3 MVCC and locks.
- **2026-10-29 — M03 Ch2 §1 (what a transaction guarantees) ✅ finalized — opens M03 Ch2.** One question → **§11
  Applied**: what Figure 4's "REPEATABLE READ + retry" is — the broken read-then-write code at a stricter level plus a
  client retry loop; a two-session trace (Table 7: both levels wait on the row lock, READ COMMITTED overwrites,
  REPEATABLE READ raises SQLSTATE 40001, first-updater-wins, retry must re-read); the retry limit swept 1→1000 (Figure 5:
  committed + failed = 16,000 always); retry distribution (Table 8: median 0, p99 140, max 938 — starvation on a hot
  row); when to prefer `n = n + 1`, `FOR UPDATE`, or optimistic + retry. Body fix: REPEATABLE READ "takes no lock when it
  reads". **Next:** M03 Ch2 §2 isolation levels, reproduced.
- **2026-10-24 — M03 Ch1 §4 (the B-tree index) ✅ finalized — M03 Ch1 COMPLETE.** Two questions → **§14 Applied**: what
  `VACUUM` is (MVCC garbage collection; four jobs; measured Table 7 — frees but does not shrink, heap vs index reuse,
  one open transaction blocks cleanup; autovacuum threshold incl. the PostgreSQL 18 cap); and how $k$ and $f$ are set
  (derived from page and entry size, Table 8 measured incl. the 70% internal fill) and whether HDD vs SSD should differ
  (Gray & Graefe's model, Figure 4: yes in theory, flat curves and cached upper levels in practice; the device-specific
  knob is `random_page_cost`). **Next:** M03 Ch2 §1 transactions.
- **2026-10-16 — M03 Ch1 §3 (how a query is planned and executed) ✅ finalized.** Four questions → **§12 Applied**:
  what a bitmap is (bitmap heap scan, BitmapOr, lossy pages; not a stored bitmap index); the three join algorithms traced
  step by step on a toy input; how far the section transfers to MySQL, SQL Server, Oracle, SQLite and columnar engines
  (vendor-doc-checked table); and steering the plan — a five-level ladder from statistics to plan pinning, including
  `pg_hint_plan` on RDS and PostgreSQL 19's new `pg_plan_advice`. Calibration: bind every operator to its data structure;
  teach algorithms by trace first; he asks where the controls are. **Next:** Ch1 §4 B-tree (closes Ch1).
- **2026-10-09 — M03 Ch1 §2 (normalization — tables that cannot contradict themselves) ✅ finalized.** One question:
  a cache is another fix for expensive normalized reads — what are the selection criteria? → **§12 Applied**: no result
  cache inside PostgreSQL (pages only; MySQL removed its query cache in 8.0); materialized view vs application cache vs
  HTTP cache; eight ordered criteria (fix the query first, staleness, shared vs per-key, hit rate, recompute cost,
  invalidating write paths, SQL over the result, cold start); per-read-path choices. Calibration: two named
  alternatives → answer as an ordered decision procedure plus a per-case table. **Next:** Ch1 §3 query planning.
- **2026-10-05 — M03 Ch1 §1 (the relational model — relations, keys, constraints and the algebra under SQL) ✅
  finalized — opens M03.** One question, on §9's checklist: which table does the foreign-key index go on, and what is
  an index physically? → **§12 Applied**: the **child** (the parent's side is already a key); heap vs B-tree; measured
  on PostgreSQL 18 (10M battles: FK trigger 2,859 ms → 0.26 ms); plus a body correction — "a cascade locks a table" is
  Oracle, not PostgreSQL. Calibration: v55's *bind the referent* holds in CS too — name which END of a relationship a
  rule applies to; answer "what is actually happening" with the structure and one real measurement. **Next:** Ch1 §2
  normalization.
- **2026-09-28 — M02 Ch4 §2 (running a real-time system — connection fleets, fan-out, delivery guarantees) ✅
  finalized → CLOSES Ch4 and MODULE M02** (Ch1 request lifecycle · Ch2 HTTP · Ch3 TLS · Ch4 real-time). Body drew no
  questions; the session ran the whole section against the arena as a **five-question design review he drove
  himself** (capacity → Redis? → his own redesign → capacity of that → RDS config and price → "record it, I may revise
  arena accordingly"). Findings: today's ceiling is **~70–80 concurrent streams** (Postgres connections on
  `db.t3.micro`, one per Lambda container, no RDS Proxy), tens sustained, because **every token runs a SQL lookup**
  plus a new boto3 client and a blocking post; Redis helps only as the token *log*, not as a cache; **his redesign —
  short polling over a stored chunk log, no push — is correct and the best fit** (three planes collapse to the log,
  resume free, ~100× less DB load), but alone it still stops at ~60–70 streams; **`t4g.small` Multi-AZ + RDS Proxy
  (USD 41 → 101/month, real Singapore list prices)** moves the ceiling to ~500 (the shared usage-plan throttle).
  **§13f of the section is the ordered arena revision plan — the reference to use when he revises the arena.**
  **Calibration: first time his proposed design was RIGHT (v56's was wrong) — Ch4 §1 §12's thesis came back from him
  as an original design; the architect goal is live (capacity + trade-off + price in one thread). Teach-forward: say
  yes plainly, then supply the conditions and the next ceiling; answer capacity as a ranked table of ceilings;
  price with real, dated numbers.** **Next:** M02 is done — rotate per the plan's Phase 2 (M01 Ch5 OS landscape,
  M03 Ch1 relational model, or M13 Ch1 building with LLMs).
- **2026-09-27 — M02 Ch4 §1 (pushing data to the client — polling, long-polling, SSE, WebSockets) ✅ finalized
  → opens Ch4, the last chapter of M02.** Body drew no questions on any mechanism. **A new session shape, and the
  cleanest yet: he brought a symptom from his own production system PLUS a proposed fix, and asked for a yes/no
  verdict** — *"my Arena is using WebSockets to stream the model responses, is SSE a better option? … if user
  refresh the page during streaming, they lose the previous tokens."* Answer: **no**, and three things made it
  valuable. **(1) He found an over-promise in the material by APPLYING it.** §4's *"reconnection-with-resume is
  built into the protocol"* is true and reads as more: **`Last-Event-ID` resumes a dropped CONNECTION, not a
  reloaded PAGE**, and beneath that **no transport can replay what the server never stored** — SSE standardizes the
  protocol half of resume and is silent on the storage half. §4, §7's table and §9 were corrected. **Note the
  detection mode: v55's gaps were found by READING; this one by applying a true sentence to a real system and
  watching it not fit** — a claim can pass every render check and self-check and still over-promise. **(2) His own
  problem statement held a diagnosis he had not claimed** — *"they can only see the full response when streaming is
  done"* means the FINISHED response is already persisted and only the PARTIAL one is not, which shrinks the fix
  dramatically. **(3) A second failure he had not named:** on refresh the client reconnects with a new
  `connectionId` while the producer holds the old one, so it posts into a dead connection for the rest of the turn
  — **the turn is orphaned from the moment of reload, not merely gapped during it** (now a §9 failure mode).
  §12 also carries the fix on his existing transport (**make the store the stream, demote the connection to a
  notification channel**) and the constraint that makes switching a migration not a swap (**API Gateway does not
  stream Lambda responses** — that is a Function URL capability). **The generalization: resumability is a property
  of what the server STORES, not of how the bytes TRAVEL.** **Calibration: reinforces the applied-systems axis at
  full stretch — the arena is a live anchor and should be used as one. Teach-forward, two moves: (a) when he
  proposes a solution, mine HIS OWN problem statement for unused evidence before answering; (b) when a question
  bundles two variables (transport choice vs ability to resume), separate them explicitly — the yes/no he asked
  for is the wrong shape of answer, and saying so is the teaching.** Full detail in `courses/plan.md` M02 Ch4 row.
  **Next inside M02:** §2 — running a real-time system (connection fleets, fan-out, delivery guarantees,
  backpressure), which now opens on §12's storage-not-transport finding.
- **2026-08-20 — M02 Ch2 §1 (HTTP semantics — methods, status codes & the idempotency contract) ✅ finalized.**
  Pitched high per v41 (he ships HTTP daily): HTTP as a **uniform interface** (statelessness → horizontal scale; the
  three governing properties **safe · idempotent · cacheable**); **idempotency deeply** — the ambiguous timeout, and
  the **idempotency-key** turning a non-idempotent POST into effectively-once (his at-least-once + idempotent-handler
  pattern, HTTP-spelled); status codes as a **retry protocol** (4xx don't-retry, 5xx/timeout backoff, 429 Retry-After);
  method-choice + failure-mode checklist. Body untouched; **§10 Applied = three real-world threads, all sparked by his
  AWS practice** (v41 pattern at full stretch): **(10a)** HTTP-API-vs-REST-API as a category error + Richardson
  Maturity Model (most real "REST" = L2 = this section) + **the AWS API Gateway "REST API" vs "HTTP API" product-tier
  naming collision** was the actual source of his confusion; **(10b)** why the browser enforces the CORS OPTIONS
  preflight — **CORS protects the user's sessions on OTHER sites, not your server** (curl exempt: no ambient
  authority/no victim); simple-vs-preflight gates new+irreversible capabilities before any side effect; **(10c)** the
  client-trust boundary — **he re-derived from first principles** that a malicious browser has no guard *by design*
  because CORS never protected the server → **never trust the client; the boundary is the server**; the technical
  "verify a genuine browser" = **remote attestation** (native mobile; WEI rejected for the open web) — **looped back to
  reading #13**. **Calibration: reinforces v41 and extends the generative-in-his-domain read to security/systems-trust
  — he reaches the governing principle himself; value = name it + pin the threat model + close the loop.** Whole
  client-trust arc queued as an Applied thread for **M10 (security)**. 2 Mermaid (visually verified); no `$` math;
  render-trap greps clean. Full detail in `courses/plan.md` M02 Ch2 row. **Next inside M02:** §2 (caching & conditional
  requests), then §3 (content negotiation + HTTP/1.1→2→3); or Ch3 TLS / Ch4 real-time.
- **2026-08-12 — M02 Ch1 §1 (how a request travels) ✅ finalized → opens Module M02 (Networking).** Scope rotation
  after two SWE-decomposition sections. Reads one `https://` call as a **sequence of round-trips** — the direct payoff
  of M01 Ch4 §3 (DNS → IP/NAT → speed-of-light floor → TCP handshake → TLS 1.3 → QUIC/HTTP-3 → a latency budget). Body
  went untouched, **but he engaged HARD** (unlike the zero-question SWE-doctrine sections) because the IPv4/IPv6/NAT
  paragraph became a real AWS decision — **§11 Applied, the IPv6 thread he drove**: adoption ~45–50% split by side of
  the connection; AWS's 1 Feb 2024 public-IPv4 charge as scarcity-pricing; why v6 hasn't won (no backward-compat + NAT
  + chicken-and-egg → permanent dual-stack); the pure-IPv6 answer = backend YES / public ingress NO (dual-stack edge) /
  egress needs NAT64+DNS64 for v4-only third-party APIs. **Calibration: reinforces the applied-systems/ops strength +
  v28 (engages when material meets a system he builds/uses); the OPPOSITE POLE from v37** — SWE technique he owns → no
  questions; infra/systems with a real cost/ops decision → deep engagement. **Teach-forward: for infra/systems
  (M02/M08/DevOps) lead with the real-world cost/ops decision; his AWS/serving practice is the live anchor.** (No
  physics/materials analogy used — consistent with the v40 HDD-not-fab correction.) Full detail in `courses/plan.md`
  M02 Ch1 row. **Next inside M02:** Ch2 HTTP · Ch3 TLS · Ch4 real-time (closest to his WebSocket work); or rotate.
- **2026-08-04 — M04 Ch2 §3 (boundaries between modules & files) ✅ finalized → Ch2 (Decomposition) COMPLETE** (§1 the
  metric · §2 the moves · §3 the boundaries). Body went **untouched — no questions** (as with §2). The codebase-scale
  zoom-out: module/package boundaries + public-API-at-package-scale; **package-by-feature vs -by-layer** (screaming
  architecture; change-locality test; Rails-by-layer vs Django-app); **the new concern = dependency DIRECTION** — the
  **Acyclic Dependencies Principle** (cycles as poison; Python circular-import as the tell; break by extract-shared-down
  or invert-with-interface) + **Stable Dependencies / Dependency Inversion** (`infra → domain`; ports & adapters /
  hexagonal; Clean Architecture's dependency rule; injected-`Protocol` repo); **§5 seams-become-module-edges** (§1's
  depth + §2's seam + §3's boundary = one narrow interface); scale failure modes (`utils` hub, fat barrels, big ball of
  mud, **distributed monolith**, shotgun surgery); **§7 AI-agent-context angle** (boundaries shrink an agent's context;
  cycles blow it up; encode rules in `CLAUDE.md` / import-linter). 3 Mermaid diagrams; render-trap greps clean.
  **Calibration (reinforces v34): two SWE-decomposition sections in a row with ZERO questions → the doctrine is at/below
  his working level; his gap is applying it at scale / under time pressure, not knowing it.** **Teach-forward: pitch
  remaining SWE-technique higher / faster and lead with the novel angle** (unmet failure modes or the agent-governance
  layer). Full detail in `courses/plan.md` M04 Ch2 row. **Rotating scope → M02 Ch1 (How a request travels), being
  prepared this session** — cashes M01 Ch4's latency/round-trip work.
- **2026-07-30 — M04 Ch2 §2 (refactoring a monolith, in moves) ✅ finalized** (body prepared 2026-07-24). The *mechanics*
  that cash §1's *metric*: behaviour-preserving change; **Kent Beck's Two Hats**; the **green-per-step loop** (one named
  move → test → green=commit / red=undo, never fix-forward); the **safety net & working without one** (Feathers' *"legacy
  code is code without tests,"* **characterization/pinning tests** + **seams**); the **move catalog** mapped to §1 symptoms
  (Extract Function, **Split Phase** = separate pure core from effects, Replace-shared-state-with-return, …); **Sprout/Wrap**;
  the **Big-Rewrite trap** (Netscape) vs the **Strangler Fig**; a worked `process_order` → pure-core + thin-runner; §7 =
  refactoring-with-an-AI-agent. **He agreed with strategy + technique, no questions on the mechanics** — the session drove
  **§7 one layer deeper into a meta-question about the tooling** (now **§10 Applied**): *do coding harnesses (Claude Code /
  Cursor / Codex) enforce this in the system prompts they inject?* Answer built with him: **no — harness system prompts carry
  operational / tool-use hygiene, not SWE methodology** (verified against Claude Code's own visible instructions this
  session); the **three-layer model** — *system prompt (mostly no) · post-training (soft disposition, degrades under vague or
  large asks) · project instructions = the deterministic lever he controls* (`CLAUDE.md` / `.cursor/rules` / `AGENTS.md`).
  **NEW durable signal — his interest tilts to the systems-of-work / agent-governance layer** (see Learning preferences),
  NOT the SWE technique he already owns. **Session artifact:** he had me author a **user-level (cross-project) Claude Code
  `refactor` skill** (`~/.claude/skills/refactor/`) operationalizing the section for the agent-as-actor (Two Hats,
  green-per-step, pin-first, refuse the unverifiable refactor + the rewrite, review-mode "does behaviour change anywhere?";
  SKILL.md + `references/moves.md` + `references/legacy-without-tests.md`, triggers distinct from `/simplify` &
  `/code-review`); Cursor `.cursor/rules` equivalent to be built by a Cursor agent later (his plan). Body no edits; 3 Mermaid
  diagrams; render-trap greps clean. Full detail in `courses/plan.md` M04 Ch2 row. **Next:** M04 Ch2 §3 (module/file
  boundaries) — being prepared this session.
- **2026-07-24 — M12 Ch2 §4 (multimodal & representation) ✅ finalized → Ch2 "Beyond text" COMPLETE** (image ✅ video ✅
  audio ✅ multimodal ✅). Capstone unifying §1–§3 under one idea — *everything becomes an embedding; generation = decode,
  understanding/search = align.* Body (representation-is-destiny → embedding geometry/anisotropy → **CLIP** contrastive
  learning + the N×N similarity matrix + InfoNCE/temperature + free in-batch negatives → SigLIP + failure modes: modality
  gap, bag-of-words relation-blindness, resolution blindness → the **dual-encoder-vs-VLM fork** → **VLM anatomy** (frozen
  CLIP/SigLIP → projector → LLM; LLaVA vs Flamingo; native fusion; resolution as an $O(L^{2})$ knob) → ImageBind/CLAP/
  ColPali → §8 embedding-model **selection cheatsheet** for RAG; 3 matplotlib figs + 3 Mermaid) pitched high and went
  **untouched** — he drove straight into the **§6 projector** and **independently re-derived two real published
  architectures**: CALM-style cross-model representation reuse and **LangBridge**-style cross-lingual encoder injection.
  **§9 Applied, 3 threads:** (9a) *projector = universal adapter* — his "one LLM can consume another's encoder via a
  trained projector" is correct + named (model stitching / BLIP-2 Q-Former / CALM / relative-representations / vec2vec /
  Platonic Rep Hypothesis); the fix he took = **"align" = align-for-*comparison* (CLIP metric space) vs
  adapt-for-*consumption* (projector = learned change-of-basis into the consumer's space)**; bounds (only reformats
  present info; connector power ∝ space-distance; reuse *contextual output* not the input embedding table). (9b) *patch
  grid* (ViT grid vs pooled vector; fig3 resolution knob). (9c) *his LRL-reasoning idea = independent re-derivation of
  **LangBridge*** — direction/architecture right, objective wrong (not CLIP: contrastive loses token content + needs the
  parallel data an LRL lacks → content-preserving soft-translation, English-only, zero-shot); grounded in the
  English-pivot finding; his leap = the title *Languages are Modalities*. **Calibration — IMPORTANT refinement of v28:**
  the understanding-vs-use / application-consumer read is **modality-specific to audio, NOT general to non-text** — on
  **representation/multimodal *architecture* he is the peer-level builder**; corrections were all **mechanism-level, never
  directional**; **NEW signal — he spontaneously reaches the "X is a modality" abstraction.** Teach-forward: hand him the
  mechanism, let him generalise, add value by **naming + locating in the literature + bounding with failure modes**. Live
  anchors: **multilingual/SEA-LION** work + **cost/serving** lens. Trailer for **M13 (embeddings/RAG) & M14
  (composition/agentic)**. Full detail in `courses/plan.md` M12 Ch2 row. **Next:** M12 Ch3 (choosing a model — light) or
  rotate (M01 Ch5 / M02 / M04 Ch2 §2).
- **2026-07-15 — M12 Ch2 §3 (audio, speech & TTS) ✅ finalized.** Third section of the non-text AI thread (image ✅ video ✅ audio ✅;
  §4 multimodal remains). Body (representation problem → classic TTS cascade → neural codecs/RVQ → codec-LM/AudioLM/VALL-E →
  flow-matching TTS → ASR/SSL/Whisper → native full-duplex; 2 matplotlib figs + 3 Mermaid) pitched high and went **untouched** — he
  affirmed it works **as a reference** and redirected the session to **application-side model selection**. I web-researched a **SOTA+open
  audio model-selection cheatsheet by use case** (merged as **§9**, 2026-07 currency, license + RTX-4070 self-host flags, decision-tree
  diagram) and consulted on **three real use cases** (§12 Applied): **(a)** phone conference-recording cleanup — decompose into
  noise/reverb/bandwidth, **reverb is the ceiling**, hosted (Adobe/ElevenLabs) vs local (Resemble Enhance/DeepFilterNet); **(b)** the
  **cocktail-party** problem — keeper **competing speech ≠ noise → spatial capture (directionality/beamforming/get-closer) is the lever,
  not an algorithm**; real-time (hardware > beamforming > target-speaker-extraction → streaming ASR; "no magic," a conversation-boost
  earbud may beat a phone pipeline) vs offline (separation → diarization → **LLM groups speakers into conversations by turn-taking +
  topic**), with honest "packed room is beyond reliable capability" limits; **(c)** **V-log music** — the **VLM-writes-the-brief →
  music-gen** pattern (ElevenLabs Music v2 cleared / ACE-Step local; licensing + Content-ID gate; editor auto-beat-sync; royalty-free
  as the pragmatic alt). **NEW durable signal — for non-text models, separate *understanding* from *use*: audio is an APPLICATION domain
  for him** (consumer/integrator), NOT the paper-critiquing builder he is on LLM internals. On selection questions he wants **ranked,
  current, honest toolkits — dominant-lever + limits + license + self-host feasibility — not internals**; the value he acknowledged was
  the **reframes** (noise-vs-competing-speech; spatial-capture-as-lever; VLM→brief→generate), not model enumeration. **Teach-forward: for
  use-oriented non-text tracks, lead with lever/limit/license, pair SOTA-hosted with best-open, flag currency.** Process note: the
  cheatsheet research fanned out via a subagent that spawned children; the parent returned a placeholder, so I pulled the children's
  **verified** results directly (they caught license traps + 2026 successors) and web-verified volatile facts. Full detail in
  `courses/plan.md` M12 Ch2 row. **Next:** §4 multimodal & representation (CLIP/VLMs, embeddings), or rotate.
- **2026-07-12 — M01 Ch4 §3 (why I/O dominates latency) ✅ finalized → core of Ch4 COMPLETE** (optional §4 zero-copy remains). The capstone of
  Ch4's core: the round-trip as the unit of latency; **latency ≠ throughput** bridged by **Little's Law** ($L = \lambda W$); the critical path;
  the **four levers** (fewer trips · overlap · move closer · hide); **tail-at-scale** (Dean & Barroso, $1 - p^{N}$); latency- vs bandwidth-bound +
  the bandwidth-delay product. Body (prepared 07-07) went **untouched**. **§9 Applied was driven by a real production latency investigation he
  ran** on a low-traffic serverless service (AWS Lambda + always-on RDS) and brought to Q&A — used as a field test of the whole section:
  **(9.1)** *the latency is the round-trips* — a new matplotlib fig breaks a ~3.6 s cold request into container-init / init_db-bootstrap /
  DB-connect / cert-fetch vs a **42 ms query (~1%)**, making §1/§7 visceral; **(9.2) Little's Law inverted** — a cold start is the **low-$\lambda$
  corner** (λ so low the platform reclaims idle containers), a "warmer" = **injecting synthetic $\lambda$**, and $N_{\text{warm}} \approx
  \lambda_{\text{peak}} \times W$ *sizes* the warm pool (a fan-out spike briefly needs $> 1$, so a one-container warmer under-serves); **(9.3) the
  four levers in prod** — persistent-connection reuse & module-cached certs = Lever 1 (amortize the handshake), **static file in object storage =
  Lever 3 taken to its limit** (remove the trip), background prefetch = Lever 4, and fan-out over cold containers **amplifies the tail** (§5);
  **(9.4) latency ≠ throughput decides architecture** — cold-start latency **self-heals as traffic rises**, so the Lambda→server migration
  trigger is **cost/utilization, not "popular."** **NEW durable signal — he does serious production ops/latency investigations** (log-only
  CloudWatch diagnosis, before/after validation, honest revert of a net-negative fix) and **independently arrived at the right fixes** (warmer,
  static-S3, persistent connection); **applied distributed-systems / cloud-ops is a confirmed STRENGTH.** **Calibration (reinforces the v20–v26
  rule on the applied-systems axis):** generative and well-calibrated here — my value was **mapping his fixes to the lever checklist + naming two
  gaps he hadn't framed**: the warmer's **single-container / fan-out-concurrency limit**, and the **latency-vs-cost axis confusion** in his
  migration plan (latency self-heals; cost is the real trigger; **Fargate > raw-EC2** for a lean non-profit team; **connection pooling > a bigger
  RDS instance** as the first DB lever). **Teach-forward: bring his real production systems into the material as applied cases** — steelman +
  *locate/name*, don't correct. Folded the opening Q — **why "Little's Law"** (John D. C. Little, 1961 proof) — into §2. Full detail in
  `courses/plan.md`. **Next:** optional Ch4 §4 (zero-copy) to fully close Ch4; or open **M02 Networking**; or rotate to M04 Ch2 §2 / M12 Ch2 §3.
- **2026-07-07 — M01 Ch4 §2 (blocking/non-blocking I/O & multiplexing) ✅ finalized.** The payoff of §1; cashes Ch3 §2's
  "the loop's one blocking call is `epoll_wait`" + §9a's readiness/completion split. **Body (pitched high) went untouched:**
  the two phases of any I/O (wait/copy) → the five I/O models (blocking · non-blocking · multiplexing · signal-driven ·
  async), synchronous-vs-async as the load-bearing line; thread-per-connection vs the event loop (costs from Ch2 overcommit
  + §1 ladder + Ch3 GIL); the **C10k problem**; the `select`→`poll`→`epoll` scaling mechanism ($O(n)$ rescan vs
  $O(\text{ready})$ via a kernel-kept interest list + a ready list maintained by per-fd callbacks; `FD_SETSIZE` wall; LT-vs-ET
  footgun); `io_uring`/IOCP as the **completion** model (shared SQ/CQ rings) closing the §9a loop. **§9 — one deep thread into
  the io_uring completion model**, built from his **factory + two-warehouse analogy** (SQ=inbox, CQ=outbox; + a work-order
  ticket = `user_data`). **Two well-ranked predictions:** (a) *"SQ→CQ probably not FIFO"* → correct (out-of-order completion;
  execution ordering needs `IOSQE_IO_LINK`); (b) *"user needs an orchestrator to sort & deliver to the target client"* →
  correct once "sort" was read as **sortation/routing = a demultiplex** (read the echoed `user_data` tag → wake the right
  waiter; $O(1)$ pointer-deref, = a hardware demux / network switch). **One genuine refinement (a decoupling, not a re-rank):**
  the completion **dispatcher is intrinsic to the model**, **orthogonal** to the **zero-syscall** knob (`SQPOLL` = a kernel
  thread watching the ring = a busy-core-for-syscalls *derating* trade). **Callbacks:** IOCP `OVERLAPPED`+key ≡ `user_data`
  (§9a, cross-OS); **NVMe/NIC descriptor rings + Command Identifier echoed on completion** → io_uring mirrors hardware queues
  (his semiconductor lens); the dispatcher already exists in asyncio (`user_data`≈`Task`) and at his app layer (`request_id`
  matching in the eval fan-out). **Calibration — IMPORTANT refinement of v21/v23:** the mis-rank tendency is specific to
  ranking **competing physical magnitudes** (fragmentation vs bandwidth), **not** to **mechanism reasoned via a
  systems/logistics analogy** — a strength; here on a mechanistic detail he was **well-calibrated**, and part of my first-pass
  "re-rank" was me *fighting his word "sort," not his idea* (logged for honest pattern-reading). **Teach-forward:** hand him an
  analogy and let him run it; add value by *naming* (sortation = demux) + *decoupling bundled concepts* (dispatcher ⟂
  zero-syscall), not by correcting. Full detail in `courses/plan.md`. **Next:** Ch4 §3 (why I/O dominates latency); or Ch4 §4
  (zero-copy/`sendfile`/page cache, if added); or rotate to M04 Ch2 §2 / M12 Ch2 §3.
- **2026-07-06 — M01 Ch4 §1 (the kernel boundary & the system call) ✅ finalized → opens Ch4 (I/O, syscalls & the
  kernel boundary).** The bottom-up finale of M01; cashes Ch3 §2's IOUs (`epoll_wait`/`selector.select` = *syscalls*; a
  blocking `read` parks the thread *in the kernel* → why the GIL is free across I/O). **Body (pitched high) went untouched:**
  user vs kernel mode (mode-switch ≠ context-switch; kernel = privileged library in every address space, not a process); the
  syscall as a guarded trap (`rax`/`rdi`… ABI, one fixed `LSTAR` entry, `sys_call_table`, argument validation, `sysret`,
  `errno`) vs a function call; the cost ladder (fn ≪ syscall ≪ context switch) with a real log-scale latency figure + the two
  rules (batch crossings · park don't spin); Meltdown→KPTI (Ch1 §3 callback); libc wrappers + vDSO; a real captured `strace`;
  `mmap`/`llama.cpp`; interrupts vs faults vs syscalls. **He asked nothing about the body — he drove two comparative
  *portability* threads past the material** (§9): **(9a)** *are syscalls the same on Windows/Linux?* → keeper **separate the
  hardware from the contract** — the trap mechanism/cost are hardware-universal (even Meltdown has a Windows twin, KVA Shadow),
  but the **stable-ABI location** differs: Linux freezes it *at the syscall*, Windows one layer up in `ntdll`/`kernel32`
  (syscall numbers private, shift per build); plus `epoll` readiness/reactor vs Windows **IOCP** completion/proactor (asyncio
  picks `Selector`- vs `Proactor`-EventLoop; `io_uring` converging). **(9b)** *x86 vs ARM; why won't x86 Windows apps run on ARM
  Windows?* → keeper **the ISA is the binary's mother tongue**: different ISA = different bytes → native impossible; CISC/RISC
  nuance (micro-ops; fixed-vs-variable decode → power; 31 vs 16 regs); the sleeper = **strong x86-TSO vs weak-ARM memory
  ordering** → races that "worked" on x86 break on Graviton (**Ch3 §3 hardware-floor callback**); emulation (Prism/Rosetta)
  bridges **user-mode only** and breaks at ring-0 drivers / perf / mixing ISAs in one process; tied to his **Graviton/Lambda/
  Docker multi-arch** + **Python arch-neutral bytecode** (Ch1 §1). **Calibration (reinforces v21/v22):** conceptual/systems →
  **well-calibrated, not mis-ranked**; these were *open exploratory questions*, so the teaching value was **structure + naming +
  wiring to owned material**, not dominant-cause re-ranking. **NEW durable signal:** he **reflexively probes a mechanism's
  generality** ("is this Linux-only?") — so **teach the universal principle first, then flag what's platform/arch-specific**
  (acted on: added a §1 portability callout). **Teach-forward:** his AWS cross-arch practice (Graviton/Lambda/Docker) is a live
  anchor for CPU/OS-portability material; this session is a **Ch1 §3 / Ch1 §5 trailer** — reopen the x86/ARM weak-memory hazard
  at M01 Ch5. Full body/diagram/Q&A detail in `courses/plan.md`. **Next:** Ch4 §2 (blocking/non-blocking, `epoll`/`io_uring`,
  C10k) — direct continuation; or Ch4 §3 (I/O dominates latency); or rotate to M04 Ch2 §2 / M12 Ch2 §3.
- **2026-06-25 — M12 Ch2 §2 (video generation & world models) ✅ finalized.** Second section of the AI
  thread (non-text models), pitched at his frontier level. Body untouched; the whole Q&A was **one analogy
  refined twice** — *"DDPM→FM fewer sampling steps ≈ SGD→Adam faster convergence?"* The re-rank (now a §4
  callout + §10 Applied): the **shared enemy is real** (both = first-order steps along a path whose step size
  is capped by **curvature/conditioning** → fewer steps ⇐ less curvature) **but two different levers** — Adam
  is a *smarter mover on a fixed path* (≈ a better ODE sampler, DDIM/DPM-Solver; higher-order ↔ momentum/
  Newton), whereas FM is a *straighter path that lets a dumb Euler solver win* (≈ **preconditioning / natural
  gradient**; rectification's straight paths = OT geodesics, so "straighten via OT" ↔ "natural gradient" is
  exact). FM is **not a better optimizer — it reconditions the problem**. Also corrected the earlier fused
  framing (training-over-$\theta$ vs sampling-over-$\mathbf{z}$; FM *matches* a prescribed route, doesn't
  *search* it). **Teach-forward:** non-text generative models land best **through his optimization/ML lens**
  (the Euler-step≈gradient-step, solver-swap≈optimizer-swap, FM≈preconditioning bridge landed instantly),
  not only the physics lens. **Tooling:** verified the math on the live GitHub blob with Playwright and fixed
  two real render bugs (`\,`/`\;`/`\!` → `\thinspace`/`\quad`; discovered `\thickspace`/`\medspace` aren't in
  GitHub's MathJax) — conventions rule 4 corrected. Next in M12 Ch2: §3 audio/speech/TTS · §4 multimodal
  (CLIP/VLMs, embeddings).
- **2026-06-18 — M04 Ch2 §1 (cohesion, coupling & module depth) ✅ finalized.** First decomposition
  section; rotated here off a run of M01 days. Body teaches the *metric* for a good boundary: decomposition
  ≠ smaller files → complexity (change amplification / cognitive load / unknown-unknowns) → cohesion ladder
  → coupling ladder + the **decomposition U-curve** (total = within-module ↓ + between-module ↑; the valley
  is set by cohesion/coupling, not line count) → **module depth** ($\approx$ functionality/interface) as the
  unifier → info hiding & leaky abstractions → far-wall failure modes. **He drove it with a real design
  problem** (now §11 Applied): a pipeline of independent steps split into files **by technical kind**
  (waiting/non-waiting) — he correctly sensed one-file-per-function "isn't much better." Re-rank he took:
  that's **logical cohesion** (= package-by-layer); the layout conflated *what a step does* (→ file
  organization) with *whether it waits* (→ interface + runner). He proposed a `process_interface.py` +
  `process_logic/` split; I pressure-tested it (C-header `.h/.c` split = Python anti-pattern: duplicated
  signatures + interface-severed-from-body = shallow boundary) → keeper **"an interface file is not a list
  of signatures"** (the shared thing is the `Step` contract + the `PIPELINE` catalog; bodies grouped by
  cohesion in `steps/`), and the bonus that once I/O-ness is in the type, the runner can **fan out the
  independent I/O steps** (the long-flagged sequential-await→`gather` audit item, surfacing unprompted). He
  agreed the refined layout was "much better." **Same confirmed pattern as the concept sessions, now on a
  SWE-design axis:** he proposes a plausible design, integrates the re-rank instantly once the dominant
  principle is named — so teach the SWE track by giving him designs to critique and pressure-testing his
  proposals, not by stating rules. **MAJOR process calibration (durable, all tracks — `agent-docs/authoring-
  conventions.md` rule 3):** the two repos were level-calibration, **not** the course's goal → teach
  *comprehensively*; stop over-citing repos / line counts; his Q&A snippets are *questions, not
  endorsements*; and **lead with real-world canonical good/bad examples + failure modes he hasn't met**
  (his explicit ask). Acted on immediately — §1 was re-anchored to Unix I/O, Go `io.Reader`, Java stream
  wrappers, ORM N+1 / TCP leaks, Y2K, and the Segment / Prime Video / Spring / FizzBuzzEnterpriseEdition
  over-decomposition cases. **How to teach forward:** comprehensive coverage at his (already-high) level,
  real-world exemplars over invented ones, repo mentions sparing. Next inside Ch2: §2 refactoring-in-moves
  or §3 module/file boundaries; or rotate to **M12 Ch2 §2 video models** (his strongest critique mode).
- **2026-06-26 — M01 Ch3 §3 (synchronization & races) ✅ finalized → Ch3 (Concurrency) COMPLETE.** The third leg;
  fuses §1 ("the GIL only hid the *cheap* races; free-threading makes them yours") + §2 ("the world only changes at an
  `await`") into one theory: a bug lives wherever a broken **invariant** is observable by another flow → make that window
  mutually exclusive (locks/primitives), break a Coffman condition to kill deadlock, or — the senior move — **remove the
  shared mutable state entirely** (queues/actors/immutability). Body (pitched high: `x+=1`=3 bytecodes; data-race vs
  race-condition; the one-question async test *lock iff an `await` is inside the critical section*; the primitive toolkit
  + the `Condition` `while`-loop; deadlock as Coffman's four + lock-ordering; message-passing/back-pressure; the memory-
  barrier floor) went **untouched**. **No questions — he read it and returned a design synthesis** (now §11 Applied):
  (1) *linear pipeline = no race* (one flow of control); (2) **immutable state makes a concurrent graph race-free by
  construction** — he reached the section's senior conclusion **unprompted** (no write to shared memory → the entire
  §1–§5 lock apparatus is unnecessary), the concurrency payoff of the **Ch1 §2 §1** append-only pipeline he'd already
  designed; (3) hasn't needed threads (I/O-bound → async). The one edge I **named** (not re-ranked): the **fan-in/join**
  is the residual care point — combine *functionally* (return-and-reduce, never $N$ edges appending into one shared
  mutable sink) and coordinate with **structured concurrency** (`gather`/`TaskGroup`), not a lock; unbounded fan-out →
  back-pressure. **Signal:** on systems-design he's **well-calibrated** — needs *naming*, not dominant-cause re-ranking
  (see v21 header); reuse the immutable-graph-pipeline instinct in **M07 / M14 Ch2**. Full body/diagram detail in
  `courses/plan.md`. **Next:** Ch4 (I/O & kernel), or rotate to M04 Ch2 §2 / M12 Ch2 §3 (optional Ch3 §4 producer/
  consumer parked until a concurrent-graph pipeline needs it — his own "revisit if needed").
- **2026-06-25 — M01 Ch3 §2 (async, deeply: event loop · coroutine/Future/Task · structured concurrency · cancellation)
  ✅ finalized.** One level under §1, cashing his 06-16 `gather`-timeout keeper into its mechanism. Body (the event-loop
  tick with `_ready` deque + `_scheduled` heap + one blocking `selector.select`; coroutine ≠ Future ≠ Task; the
  spawning-primitives table keyed on sibling-on-error; `TaskGroup`/`ExceptionGroup`; **cancellation = an exception
  *injected* at the parked `await`, `CancelledError`∈BaseException → must re-raise**) held at his level and went
  untouched. **Session = one sharp thread** (check-Q 8.5: `asyncio.timeout` wrapped around a non-yielding `while True`
  CPU loop): he predicted **"the timeout never fires"** and — **notably, named the *dominant* reason, not his usual
  mis-rank** — which we sharpened into two independent reasons (the loop is wedged so the timer can't run; *and* there's
  no `await` for the cancel to land on). Keeper: *a timeout protects a hanging `await` (silence/I/O), never a non-yielding
  CPU loop — that needs `run_in_executor` → a process pool.* **Signal:** first cleanly *well-ranked-first-try*
  concurrency hypothesis — the systems-calibration trend (v21). Full detail in `courses/plan.md`. (Next inside Ch3 was
  §3 — now done.)
- **2026-06-16 — M01 Ch3 §1 (concurrency vs parallelism, the three models, the GIL) ✅ finalized.** First section of Ch3, written
  deliberately to *build on* his existing keystones (Ch1 §2 async-stack model; Ch2 §2 refcounting→GIL) instead of re-teaching them — the body
  went **untouched**, confirming the pitch was right, and he spent the whole session **applying** §1–§4 to a concrete **LLM-eval pipeline**.
  Three Q&A threads (now §9 Applied in the section file): **(1) "what's the mechanism behind the `openai` library's batch inference?"** →
  untangled **"batch" = three mechanisms at three layers** (client async fan-out / the Batch API job / server-side continuous batching); his case
  is client fan-out = §1–§4 (I/O-bound, high fan-out → asyncio, GIL released on the await), and he took the re-rank that **the ceiling is the
  provider rate limit, not the GIL** (06-09 reading callback) — plus the tie to his 06-15 continuous-batching reading (*client supplies
  concurrency; server converts it to GPU efficiency*). **(2) the `asyncio.gather` failure mode** — his **scheduler** model was spot-on
  (ready-FIFO deque, a task runs until it awaits a pending future then yields, I/O completion re-enqueued FIFO), but his **failure** model
  **fused two opposite hangs**: he asserted "the thread hangs" when a response never comes, but in fact a task **parked on I/O** doesn't block
  the loop or the other 999 tasks — only `gather`'s **join barrier** waits, and the completed results are recoverable inside their Task objects;
  the *genuinely* loop-freezing case is a **blocking call** with no await (§4 footgun, lives in his parse/aggregate steps). The keeper he took:
  **`return_exceptions=True` handles *errors*, but only a *timeout* handles *silence*** — so for "response never comes" the dominant fix is the
  timeout (= his Ousterhout **"define the error out of existence"**), composed with semaphore-bounded fan-out + idempotent retry + `as_completed`
  partial-harvest. **(3) parse/aggregate CPU steps** — strategic instinct correct (negligible vs the network I/O, Amdahl), but his split
  *math→C-library, parsing→multiprocessing* was inconsistent; re-ranked to **one lever — push the hot loop into C, not thread-vs-process** — and
  the nuance that breaks "it's C so no concurrency needed": **"C library" ≠ "GIL released"** (numpy releases → real parallelism; json/orjson/
  pydantic *hold* the GIL because they build Python objects → fast but single-threaded; lxml releases). Decision rule for eval: not "is parse
  CPU-bound?" but "is a single parse long enough to stall the loop?" → inline if fast, ProcessPool (mind the pickle tax) only if heavy.
  **Signals:** (a) **applied concurrency/async is a confirmed strength** — he reasons fluently about the event loop, fan-out, and reaches for the
  right robustness primitives (bounded concurrency, idempotent retry, partial harvest) once the mechanism is named, consistent with his
  distributed-systems patterns. (b) **Same hypothesis pattern as v10/v11, now also on a *failure-model* axis** — the scheduler mechanics he had
  exactly right; the *failure ranking* is where he needed the re-frame ("thread hangs" → "only the join barrier waits"). Teaching value =
  naming the dominant mechanism and re-ranking; he integrates instantly. (c) He **anchors abstract material to a real system he's building** (the
  eval pipeline) — teach concurrency/SWE through his own pipelines. (d) Minor gap closed with correct meta-instinct: thought `json` was pure
  Python (it's C-accelerated) — "never cared, never my bottleneck," which is the right call. (e) Clean track-economy again ("we can finalize
  here"). **How to teach forward:** keep giving him the mechanism then a failure scenario to mis-rank — he converges on the precise distinction
  by attacking it. Ch3 §2 (async deeply: cancellation, TaskGroup) directly cashes thread (2); but it's a *fourth* straight M01 day, so the
  interleave pull to **M04 (SWE decomposition)** or **M12 (video models)** is now strong — offer the rotation at the next boundary.
- **2026-06-14 — M01 Ch2 §3 (out of memory: virtual memory, paging, OOM killer, the GPU/VRAM wall) ✅ finalized
  → Ch2 (Memory) COMPLETE.** The body (address-space-vs-RAM, overcommit, the four OOM signatures, leak-vs-too-much,
  the VRAM budget) went **untouched** — he absorbed it and spent the whole session pulling the *why* out of three
  **LLM-serving** rules-of-thumb from his own ops experience. Three threads (now §11): **(1) PagedAttention** — he
  hypothesized a contiguous KV-cache is bad because it's "too huge → no contiguous VRAM chunk" (**external
  fragmentation**). Corrected: that's the *smallest* of three wastes; the dominant one is **internal fragmentation
  from forced over-reservation** — contiguity + dynamic growth to an unknown length ⇒ you must reserve `max_seq_len`
  up front (prior systems use only ~20–40% of KV memory); fixed-size blocks eliminate external frag *by construction*;
  and he'd missed the **copy-on-write block-sharing** dimension entirely. §1 paging mapping confirmed. **(2) vLLM
  `gpu_memory_utilization`** — he'd been told 0.80–0.85 "just experience" and guessed the reason was "paging isn't
  free." Corrected (an **axis error**): paging cost is compute/latency paid *inside* the pool, not VRAM; the ratio is
  a **ceiling**, and the `(1−ratio)` slice is a **safety margin against an under-estimated, *variable* peak** (batch
  composition, CUDA graphs, fragmentation, NCCL, other tenants) — exceed it and, with **no GPU swap**, you get a
  `CUDA OOM` *crash*. He took the **derating** framing (run below max rating for margin against a variable peak —
  his semiconductor world) immediately. **(3) llama.cpp `-ngl` offload** — he'd observed "low offload ratio ≈
  tolerable" and asked three sharp questions; answers: offloaded blocks are **purely CPU** (compute follows weights);
  GPU/CPU run **sequentially** (transformer dependency chain → additive latency; decode is **bandwidth-bound** so a
  CPU layer is ~10–40× a GPU layer → mild at low ratio, sharp **knee** at high); cross-bus traffic is tiny because
  **weights are pinned per device and only ~8 KB of activations cross PCIe** (move the small thing, not the big
  thing) — with a decode-vs-prefill caveat he logged. **Payoff:** all three collapsed to one principle he can reuse —
  ***don't move, duplicate, or over-reserve the big thing***; PagedAttention / derating / offloading are the OS
  memory playbook (§1–§7) re-skinned for serving. **Signals:** (a) **NEW — real LLM inference-serving/deployment
  experience** (vLLM + llama.cpp ops), a practitioner strength on the *serving/optimization* side; moved into the
  skill map. Anchor M07/M08/M13 serving content to knobs he's actually turned. (b) **Consistent hypothesis pattern,
  now a confirmed teaching lever:** his guesses reliably capture a *real secondary effect* but **mis-rank it against
  the dominant cause** (external-vs-internal frag; paging-cost-vs-margin) — same shape as the macro-strong/micro-needs-
  calibration read from 06-12. The teaching value is *naming the dominant mechanism and re-ranking*; he integrates the
  correction instantly. (c) **Hardware/bandwidth reasoning is fluent** (PCIe vs RAM vs VRAM bandwidth, bandwidth-bound
  decode) — the GPU/AI-hardware strength again. (d) He **probes the mechanism behind a rule-of-thumb** ("just
  experience" is unsatisfying to him) — give him the *why*, not the *what*. (e) Good track-economy: clean "finalize
  here" at the natural stop. **How to teach him going forward:** let him state the plausible hypothesis, then re-rank
  it against the dominant cause with the precise mechanism — and reach for **physics/semiconductor analogies**
  (derating landed instantly) to lock concepts.
- **2026-06-13 — M01 Ch2 §2 (garbage collection: refcounting + cycle collector + the GIL) ✅ finalized.** Body
  (refcounting, cycles, generational collector, refcounting-is-why-the-GIL-exists, PEP 703/683 free-threading) was
  at/above his level — he absorbed it fast; the session was **his signature pressure-test mode now aimed at the GC**,
  and notably **grounded in concrete code and a real production leak** rather than theory. Two threads (now §10):
  **(1) Resource-vs-object lifetime.** He stress-tested the section's "use `with`, never the GC" rule by appending an
  open file object to a list *inside* its `with` block, then asked the sharp version: **from the GC's point of view,
  what's the difference between `with open()` and manual `f = open(); ...; f.close()`?** He drove to the precise
  answer himself: **no GC difference** (both leave `f` bound, both freed identically by refcounting; `with` is not a
  scope and not `del`), the difference is **exception-safety in resource-land, not memory-land**, and the real reframe
  — **"closing is a resource operation, freeing is a memory operation, and the GC only does the second"** (resource
  lifetime ⊥ object lifetime). Resolved the rule as **"1-or-2, never 3"** (3 = lean on `__del__`/GC to close the fd).
  **(2) A fab war story (genuinely new signal — real production memory-debugging experience):** years ago a
  colleague's custom image-processing script crashed after ~10 images (leak); he fixed it with a per-iteration
  `gc.collect()` and asked for a better way *without touching the function.* Keepers he took: **`gc.collect()` working
  is itself a diagnosis — it proves the leak is *cyclic*** (a strong-ref leak wouldn't respond); the **count-vs-bytes
  threshold blindness** explains the "~10 images" crash (few-but-huge objects never trip the 700 object-count
  threshold); and **process isolation** (`maxtasksperchild=1`; gunicorn/Celery `max_requests` pattern) is *strictly
  stronger* than `gc.collect()` because it survives non-cyclic/C-level leaks too — **"`gc.collect()` cleans up a leak;
  process isolation outlives it."** **Signals:** (a) **verify-don't-trust meta-skill again** — he pressure-tested the
  *material's own prescription* ("never the GC") with a counterexample snippet until the precise scope of the rule
  fell out (same instinct as catching the small-int-cache bug on 06-12, and the article-vs-skeleton contradiction).
  (b) **Strong systems/OS intuition confirmed** — he reached for process isolation as the robust containment pattern
  essentially unprompted; the GIL↔refcounting connection landed immediately (consistent with the 06-09 concurrency
  strength). (c) **He brings real production debugging history** (fab image-processing) and learns best when the
  abstraction is brought into contact with a concrete bug he's actually hit — anchor GC/OS/perf material to his
  shipped systems. (d) Good track-economy again: finalized cleanly at the natural stopping point. **How to teach:
  keep giving him the rule, then a snippet that seems to violate it** — he converges on the precise distinction by
  attacking the boundary, faster than from the statement alone.
- **2026-06-12 — M01 Ch2 §1 (address space: stack/heap & the Python object model) ✅ finalized.** Body
  (stack vs heap, names-are-pointers, mutability/aliasing) was at/below his level — he absorbed it fast and
  the session **turned into a software-DESIGN session**, which is the real signal. Arc: (1) sharp stack
  question (do frames vary in size — yes, per-function, compile-time-fixed in C except VLA/`alloca`). (2) He
  asserted, unprompted, that **passing mutable args through pipeline steps hurts readability/traceability** and
  proposed making the pipeline a **class with state on `self`, mutated via methods**. Good instinct (he's
  detecting a real smell) but **mis-attributed the cause** — I pushed back: moving state to `self` makes
  mutation *more* implicit (temporal coupling; "globals with smaller scope"; monolith risk = his own 2.4k-LoC
  gap). (3) He refined to a `PipeState` class with `read_state()`/`update_state(data)` — I named it a **shallow
  module** (Ousterhout, his 06-11 reading: generic `update_state(data)` guards no invariant = wide interface in
  disguise; `read_state()` returning the live object reopens aliasing). (4) Landed the keeper: **the axis is
  explicit-and-returned vs implicit-and-mutated, not arg-vs-self** → flow immutable state through explicit
  signatures, inject set-once deps on `self`, mutate nothing; a class earns mutable `self` only to protect a
  real invariant behind a semantic interface. Gave him a **best-practice pipeline skeleton** (frozen dataclass
  `State` + `Deps` DI + `Step` Protocol + uniform runner for one-place tracing/retry) — he asked to keep it in
  the material (now §10b). (5) **He then pushed the design all the way to a complex GRAPH pipeline (LangGraph-style)**
  and proposed — correctly, unprompted — that graph state needs **two parts**: stable data with a definite schema,
  and **dynamic "artifacts"** (loop steps stashing things; shapes that evolve with features, so a fixed schema keeps
  breaking). A genuinely good, framework-designer-level intuition. Resolving principle we landed (now §10d):
  **"open set of values, closed set of shapes — fix the grammar, not the vocabulary"** → don't pre-declare which
  artifacts exist, but type each one + stamp provenance + give the container a fixed interface (append-only store =
  a baked-in reducer; = LangGraph channels+reducers, but typed). **Signals:** (a) he *proactively* reasons about
  architecture at a high level — engaged, opinionated, iterates fast — and his *systems/architecture* intuition
  (two-part state, dynamic artifacts, graph loops) is a genuine STRENGTH; but the *local* decomposition mechanics
  are the gap (he reached twice for "encapsulate state in a class," the move that tends to *create* his monoliths;
  the explicit-immutable-dataflow alternative was new and landed). Net: strong at macro design, needs calibration
  at micro (module boundaries, interface depth, mutation discipline). Strong pull toward agentic/graph-pipeline
  architecture (his framework-less graph-lite work) → M14 Ch2/M07 will land well and should reuse THIS skeleton.
  (b) **Caught a real correctness bug in my
  example** (one-line `a=257;b=257;a is b` is True via compile-time constant dedup, not False) — his "verify,
  don't trust" instinct applied to *my* material; verified live with Python before fixing. (c) **`dataclass`/
  `typing.Protocol` are unfamiliar** — notable given his Python strength; he vibe-codes and hasn't needed them.
  → reading queued (below) + added to M05 Ch2 scope. (d) Good track-economy call again: "we can finalize here."
  **How to teach the SWE track:** give him designs to critique and *pressure-test his proposals* the way he
  pressure-tests concepts — he learns decomposition by having a plausible-but-flawed design taken apart, not by
  rules. Lean on Ousterhout vocabulary (deep/shallow modules, define-errors-out-of-existence) — it's now shared
  language. **M04 Ch2 (Decomposition) is the high-value next SWE stop** and should use *his* pipeline code.
- **2026-06-10 — M12 Ch2 §1 (diffusion & image generation) ✅ finalized.** First section of the
  recalibrated AI thread (non-text models). He'd already read the DDPM paper and built a physics-grounded
  mental model; the session was a *peer-level* Q&A. **What he had right (sharper than most explainers):**
  (1) "it's all about SNR; the model is a noise filter" — and SNR is literally the VDM parameterization;
  (2) **training needn't be sequential** — i.i.d. {noisy,clean} pairs at distributed SNR train the same
  model, which is exactly how DDPM trains (he saw through a common misconception); (3) few-steps→blur =
  posterior-mean / low-freq-first. **Two mechanisms he had wrong, then corrected:** (a) sampling is NOT
  "resonance amplifying signals present in the noise" → it's **annealed Langevin descent on a learned
  energy landscape** (seed selects the basin; content is *synthesized*, not amplified); (b) multi-step is
  NOT "noise added each step to pick up detail" → it's **integrating a curved trajectory** (he corrected
  this himself mid-session: deterministic ODE adds no noise; forcing factor is step-size/truncation error,
  not float precision; proof = distillation→1–4 steps). **Standout signal — his engineering instinct runs
  ahead of the papers he's read:** he independently re-derived CLIP-style image-text alignment, diffusion-
  feature reuse for discriminative tasks, and (for image editing) **masked inpainting + grounded
  segmentation** (SAM/GroundingDINO) *and* the agentic deterministic-editor loop — all production reality.
  **How to teach him (confirmed):** non-text models **through the physics he owns** (energy landscapes,
  annealing, SDE/ODE, spectra); let him stress-test a model until it breaks, then give the precise why.
  His architecture/systems intuition (reusable embedders, mask-based control, agent loops) is a strength
  to lean on. Next: §2 video (Sora/world-model critique = his strongest mode).
- **2026-06-10 — AI-knowledge recalibration from two of his own decks (`temp/context-window-titans.pdf`
  22 Apr 2025; `temp/deepseek-review.pdf` 18 Feb 2025).** He asked me to assess his LLM knowledge by
  reading them. Verdict: **his LLM theory is far ahead of where the plan assumed.** The draft M12 Ch1 §1
  (tokens/embeddings/attention/training-vs-inference) is *entirely below his level* — he teaches this
  material. **Context-window deck:** a rigorous survey of efficient attention — quadratic-cost VRAM math,
  sparse attention, the linear-attention kernel trick (associativity reorder), linear-attention-as-RNN
  (RetNet), and Titans (test-time neural memory, surprise/forget gates, MAC/MAG) — current to Jan 2025
  papers. **DeepSeek deck:** deep architecture (MLA, aux-loss-free MoE, MTP, FP8 mixed precision, block
  quantization) + a genuinely sharp *critical* analysis ("a mixture of achievements and lies"): separates
  the "low cost" (V3/pretraining) from "best performance" (R1/post-training) claim, identifies the hidden
  variable (high-quality CoT **data**, not the simple RL), spots the language-mixing/"aha-moment" tell,
  and ends with intellectual honesty ("I do NOT know" where he can't prove it). **Signals confirmed/new:**
  (1) LLM architecture/training is a real strength — move it OUT of the gap column. (2) His distinctive
  edge again: **hardware-grounded reasoning** (the H800-vs-H100 FP-throughput/NVLink constraint analysis —
  physics/semiconductor lens) and **skeptical "read between the lines" critical thinking** (the standout
  meta-skill). (3) **How he learns/consolidates: by building critical, frontier-level presentations** —
  so teach him by giving frontier material to *critique*, not fundamentals to absorb. **Action:** recalibrate
  the AI-algorithm track (M12–M14) to frontier/paper level or skip; redirect the freed energy to his real
  gaps (SWE decomposition/testing/types, CS internals, cloud, frontend, eval rigor). His own Osmani-mapping
  read already pointed here.
- **2026-06-10 — M04 Ch1 §1 (navigating an unfamiliar codebase) ✅ finalized.** He came in already
  using most of the strategies (three-altitude model, entry-point first, data-flow tracing, monolith
  navigation). Session added no new concepts — it *confirmed* existing practice and gave it names.
  **Gap confirmed: git as a reading and history tool** (`git log`, `git blame`, `git log -S`) — he
  knows it exists but does not reach for it habitually. Wants a concept + feature survey (not command
  memorization) → **git reading entry queued** for an upcoming reading day.
  Two real-world cases he shared, now in §11: (1) **environment leakage** — a colleague's pipeline
  broke on every machine but his because each step hardcoded its own path assumptions; he traced the
  artifact data-flow to find the divergence. Lesson: config/paths must be managed at one level above
  the steps that use them (twelve-factor principle). (2) **Understanding-driven refactoring** — when
  onboarded to a poorly documented eval repo, his first PR used Cursor to add docstrings/type hints
  as scaffolding *before* reading the code. Then found and fixed **copy-paste inheritance** (class A
  nominally inheriting class B but actually holding a silent copy of it). **New signal:** he uses AI
  agents deliberately as a reading/refactoring tool, not just a writing tool — a more mature
  workflow than most at his experience level. **Confirmed prior signal:** orient → trace similar
  example → fix → build is his natural sequence; disciplined and effective.
- **2026-06-09 — M01 Ch1 §3 (machine code & the CPU) ✅ finalized → Ch1 COMPLETE.** He said up front
  he *already understood most of the material* (machine code, memory hierarchy, pipelining, the clock
  wall, SIMD/GPU), so the session ran almost entirely on **his own questions one layer past the text**,
  all aimed at GPU/AI hardware: (1) on multi-core CPUs, what's private vs shared → got the full topology
  (registers + L1/L2 private, L3 shared) and was given **cache coherence/MESI + false sharing + coherence
  ≠ memory-ordering** as the bridge to Ch3. (2) **GPU memory hierarchy** — confirmed the same
  private→shared→VRAM skeleton and grasped the key inversion (GPU hides latency by *thread
  oversubscription + huge register file*, not caches; Shared Memory = software-managed scratchpad; ties
  to tiling/FlashAttention and memory-bound LLM inference). (3) **What CUDA is** — cleanly separated
  "CUDA core" (HW lane) from CUDA (software platform); took the PTX→SASS JIT as a §1 callback; understood
  the CUDA *software* moat and that alternatives (OpenCL/Vulkan/SYCL/Triton/HIP) run on NVIDIA but funnel
  through the NVIDIA driver/PTX. **Signal:** CPU/GPU hardware fundamentals are a genuine *strength*, not
  a gap — likely from the physics/semiconductor background (device layer is second nature; he wanted the
  *architecture* layer above it). His curiosity pulls consistently toward **AI/GPU hardware** — worth
  weighting M12 (model landscape) and GPU/accelerator content. **Process feedback he gave:** course
  References must carry **real, verified hyperlinks** (saved as a memory) — I now verify links before
  finalizing. **Pattern still holds:** learns by pushing a model one question past where it's been
  explained.
- **2026-06-09 — M01 Ch1 §2 (the call stack) ✅ finalized.** Covered frames, call/return, LIFO,
  reading tracebacks bottom-up, recursion/stack-overflow, CPython frame objects. He drove the session
  almost entirely into **async/await ↔ the stack** and **tail-call optimization** — both via sharp,
  build-up questions. Key things he worked out (and a couple of misconceptions corrected): (1) "one
  thread → one core" is right, but the cause is "a thread is one instruction stream," not the stack;
  GIL kicker landed. (2) Nailed `await` ≠ concurrency — *the* big one: two sequential `await`s are just
  blocking calls, concurrency needs `gather`/`create_task`; he initially expected the async version to
  be 2× faster. (3) Built the correct async-stack model himself ("two stacks" → corrected to *one live
  native stack + N parked heap continuations swapped by the event loop*; green-threads). (4) coroutine =
  single-use frame vs Task = reusable result box. (5) TCO: Python's no-TCO-by-design, Scheme/Erlang as
  the opposite pole, and the multiple-recursion limit (quicksort) → stack-to-heap escape (same move as
  async). **Pattern confirmed:** learns by incrementally pressure-testing a model with "is X valid? does
  Y hold?" code snippets until it breaks, then wants the precise why. Very strong systems reasoning.
  Likely worth auditing his arena turn-handling for sequential `await`s that should fan out concurrently.
- **2026-06-08 — M01 Ch1 §1 (execution model) ✅ finalized.** Covered compile vs interpret, CPython
  bytecode + VM, why Python is "slow" vs native libs, JIT. He grasped it quickly and *drove the session
  by connecting theory to his live AWS work* — ARM cross-arch builds, Lambda being polyglot / when a
  compiled language helps (I/O- vs CPU-bound), and cold-start latency. Strong systems intuition; learns
  best when concepts are anchored to his own production systems. Next: §2 (call stack).
- **How he learns (observed):** asks sharp, practical "why does my system do X" questions; prefers
  re-deriving principles over memorising; appreciates explicit cost/trade-off framing.

## Learning progress (hobby track)
*(The third track — for-interest subjects under `hobby/`, lighter 1–2 hr sections. Same study→Q&A→finalize flow.)*
> **Note (2026-09-17):** this list runs newest-first but was last appended at 2026-08-01. Sessions between
> then and now (E03 §4, Module E04, Module E05, E06 §1) are fully recorded in
> [`../hobby/economy-and-finance/plan.md`](../hobby/economy-and-finance/plan.md) and in
> [`learner-profile-history.md`](learner-profile-history.md); they were not backfilled here.

- **2026-11-28 — Economy & Finance · E08 §2 (common size, trends, and reading a whole annual report) ✅ finalized.** Body drafted 11-14, read 11-28. No questions — body unchanged, no Applied section (resolved v63 rule: quiet = understood and agreed). Next: **E08 §3 — valuation basics** (closes E08; prepared 11-28).
- **2026-11-14 — Economy & Finance · E08 §1 (ratio analysis) ✅ finalized — OPENS MODULE E08.** Body drafted 11-08, read 11-14 ("quite clear"). One question, labelled unrelated but really an extension of §3.2: **what negative equity means and what it means to shareholders.** §11 Applied answers it from filings (two routes — payouts vs losses — told apart by the FLOWS, not the balance-sheet labels; Starbucks is the counter-example to the label rule I first gave in chat). Next: **E08 §2 — common-size, trends, and reading a whole annual report** (prepared 11-14).
- **2026-11-08 — Economy & Finance · E07 §5 (the notes and the red flags) ✅ finalized — CLOSES MODULE E07.** Body drafted 10-27, read 11-08. **No questions and no disagreements — the third quiet read in a row, and the first after a section built to be argued with.** §11 Applied: no body patch; cause (3) weaker; a fourth cause (reading as a map, cf. v68); per rule (d) he was **asked directly how he reads** — answer: **closely, in one sitting, and agrees; asks when in doubt** — so E08 keeps the shape with computed self-checks. Table 11 names the §5 claims E08 §1 tests first. Next: **E08 §1 — ratio analysis** (opens E08).
- **2026-10-27 — Economy & Finance · E07 §4 (the cash flow statement) ✅ finalized.** Body drafted 10-14, read 10-27. **No questions — the second quiet read in a row**, which E07 §3 §10 had said in advance would be a pattern. §10 Applied keeps both v63 commitments: **no body patch on silence**, and **make the next section more arguable**. §3's forward test came back clean (weak evidence); causes (1) and (3) are still undistinguished, but (3) is the one the material can act on. **E07 §5 is therefore written with a *Contested* box per content section, position-taking self-checks, and open cases** (Super Micro; Amazon vs Meta on server lives). Table 8 names the §4 claims §5 stresses first; §10 asks for his disagreements. Next: **E07 §5 — notes & red flags** (closes E07).
- **2026-10-14 — Economy & Finance · E07 §3 (the balance sheet) ✅ finalized.** Body drafted 10-10, read 10-14. **No questions — the first zero-question read in the log**, and §10 Applied records it rather than grading it. The section was written directly against the v62 finding (every number placed as face, note or MD&A; every method's ceiling stated where the method was taught), so the questions that would have arrived are plausibly the ones those sentences pre-empted — **but that is indistinguishable from a lighter read, or from material pitched below where a question forms.** No body patch was made, on the principle that **patching on silence is guessing.** Instead **Table 10 names the three §3 claims §4 stresses first, with failure signatures** — working capital as the profit-to-cash gap, a balance sheet as a posable state, and depreciation as an allocation — so a gap surfaces visibly next time. Next: **E07 §4 — the cash flow statement**.
- **2026-10-10 — Economy & Finance · E07 §2 (the income statement) ✅ finalized.** Body drafted 10-08, read 10-10. **Two questions, both auditing the instrument rather than a reading taken from it — a fourth distinct session shape.** **(1)** Whether a 10% discount may be reported as revenue-at-list plus a cost. It may not: **a discount is a reduction of the transaction price, never a cost and never a marketing expense**, and the three possible presentations give **the same operating profit with gross margins of 22.2%, 20.0% and 33.3%** — which is exactly why the standard is prescriptive. **(2)** Whether per-product reporting is obligatory — **the question §3 should have asked itself**, since it derives a 40-point margin gap between two companies and thereby invites the same move one level down. **Revenue yes but coarsely ('groups of similar products'); profit essentially never, because segments are defined by what management looks at.** **Figure 6 shows Apple FY2025 carrying three resolutions whose axes never meet** — revenue at five product lines (audited), margin at two groupings and **unaudited** (Products 36.8% / Services 75.4%, Item 7), profit at five **geographic** segments — so **iPhone's margin and iPhone's profit exist in no filing anywhere**, and all 42,627m of R&D and G&A sits outside every segment. Microsoft is sharper still: Azure is disclosed only as *'grew 41%'* inside a 129,425m line. **Durable finding: state where a number lives, whether it is audited, and what a method's ceiling is at the moment you teach the method.** Next: **E07 §3 — the balance sheet**.
- **2026-10-08 — Economy & Finance · E07 §1 (the accounting equation & double-entry) ✅ finalized — OPENS MODULE E07.** Body drafted 10-02, read 10-08. **Two questions, both the same move, and a new session shape: he did not stop at a gap, he filled it and asked whether the fill was right.** **(1)** Reasoning from $A = L + E$, he worked out that the bank must be debiting an asset when it credits your deposit — and asked why the material only ever mentioned the credit. Correct: **Dr Cash/reserves, Cr Customer deposits**, and the letter says 'credited' only because *'your account'* names one account rather than the transaction. §3.2 now carries both halves and the rule that **debit and credit describe an ENTRY, never a transaction.** **(2)** He proposed a third route to negative book equity — depreciation writing an asset to zero while it still has resale value — which **§5.2 had supplied the principle for and §2.4 had not collected.** Real, named (historical cost plus asymmetric prudence), **and then measured: Starbucks returned 17.3bn more than it earned over 15 years against equity of −8.1bn, so distributions are the cause; his mechanism is an order of magnitude smaller and points the wrong way for leasehold improvements, while being enormous at McDonald's, where land is never depreciated.** **§10 Applied** carries both plus **Figure 6**. **Durable finding: he now reasons from the identities rather than the prose, so the material must state constraints exactly and must supply what he cannot derive — the specific account, the hidden premise, and the MAGNITUDE.** Also recorded: a self-correction, where an unfiltered SEC XBRL pull mixed quarterly facts into an annual series and nearly doubled a number. Next: **E07 §2 — the income statement**.
- **2026-10-02 — Economy & Finance · E06 §4 (FX, commodities & derivatives) ✅ finalized — CLOSES MODULE E06.** Body drafted 09-22, read 10-02. **Two session shapes in one read.** Four questions were v55's pattern unchanged — *fully hedged back to SGD* (used inside a self-check question that never defined it), *arbitrage* (load-bearing from §2.3 and never defined), an 86% netting reduction asserted with no mechanism, and AIG named in half a sentence. **The other two were new and are the ones to carry: he removed the hedge from §2.3's trade himself and asked what the unhedged version earns, then asked who loses on the other side of the yen carry trade.** That conservation reflex is right, and the honest answer is that the ledger balances three ways — the interest leg is not a transfer, the FX leg is zero-sum across *time* (the unwinds of 1998, 2008 and 5 Aug 2024), and the residual is Japanese financial repression, which only became real in *real* terms after 2022. **§10 Applied** carries all six plus a new **Figure 7** whose point is that the unhedged position's breakeven is exactly the forward rate. **Two durable findings: the halt trigger is first use he must ACT on, not first use; and E06 §3's *'fold it into the body now'* was a one-off — he reverted a mid-read commit and set the default to chat-only answers during a read, folded in at finalize.** Next: **E07 §1 — the accounting equation & double-entry**, opening the goal-3 half of the plan.
- **2026-09-22 — Economy & Finance · E06 §3 (bonds & fixed income) ✅ finalized.** Body drafted 09-17; read across 09-20→09-22. **He challenged no conclusion in it.** Every one of his six interventions stopped at a **token the material had used without defining** — *call* (expanded inside "yield to call" ~700 lines before it was defined), the tick quote "99-16+" (value given, rule withheld), the day-count conventions (named, never shown), where the market yield comes from (the variable that priced the whole section), the parallel-shift assumption (asserted, never demonstrated), and the green line in Figure 4 he could not see. **v54's *name the denominator* one level earlier: name the REFERENT.** At his instruction (*"fold it into the body now"*) the answers went into the body rather than into the Applied section, so §2.5, the call gloss, the tick rule, day-count Table 3, §3.5 and the redrawn Figure 4 all exist because of this read; **§12 is the index and the lesson**. **The sixth found a real defect, not a gap** — the explainer box in Figure 4 covered the entire forward hump, which had already propagated into a WRONG alt text (5.8% at year 19; the truth is 6.60% at year 16) written from the occluded render, and into a §5.1 that never read the figure's largest feature. **Teaching takeaways: asserting is not showing — a true sentence the reader cannot check reads exactly like one he can; and his friction is entirely on SURFACE (notation, conventions, definitions, legible figures), never on concepts.** Next: **E06 §4 — FX, commodities & derivatives**.
- **2026-09-17 — Economy & Finance · E06 §2 (stocks / equity) ✅ finalized.** Body (drafted 09-11) drew no
  questions; the whole session was **§10 Applied**, and it introduced a shape none of the previous ones had:
  **he brought his own portfolio instead of a framework** ("I am only Singapore tax resident, and I only invest
  through local banks, mainly ETFs") and ran five questions outward from it, ending at how he reads the financial
  press. **The session's signature is that three of the five are the same question — *name the denominator*** —
  and in four of five the missing denominator changed the sign or the magnitude of the answer: (a) his Singapore
  tax read was right, but **fund *domicile*, not the venue or the broker, sets the withholding rate and the US
  estate-tax exposure**; (b) **dividend capture fails precisely because Singapore's one-tier system removed the
  tax wedge** the trade would need — the same fact that was good news one question earlier; (c) he was **right
  that index curves understate returns, and by more than he guessed** (STI +0.4% price vs +95% total return over
  seventeen years); (d) he **audited the body's own vocabulary** — "sticky" in what units? — which forced the
  Lintner model out and upgraded two body claims (the yield trap as a *corollary* of stickiness; buybacks as the
  deliberately non-sticky valve); (e) how to read a bare multiple. **Teaching takeaways: the audit reflex now
  reaches my WORD CHOICE, not just my arguments — state the units of every qualitative term; and when he is
  right, confirm it plainly and supply the magnitude he lacks.** Next: **E06 §3 — bonds & fixed income**.
- **2026-08-01 — Economy & Finance · E03 §3 (monetary policy — the standard Fed model) ✅ finalized → Module E03 nearly
  complete** (§1 ✅ §2 ✅ §3 ✅; only §4 MAS remains). The module **centrepiece** (longest E03 section). Body (drafted 07-25):
  what a central bank is *for* (dual/single/currency mandates; independence = operational); **the one lever** — the reserve
  market, scarce-reserves/OMO vs the post-2008 **floor system** (administer **IORB** = a price not a quantity; balance sheet
  & rate decoupled); **the reaction function** (inflation targeting + the Taylor rule + the Taylor principle = move nominal
  >1:1 so the *real* rate bites); **transmission** (5 channels → demand → Phillips; long & variable lags); **the ZLB
  toolkit** (QE lowers *long* yields not M2 — the §1 punchline; forward guidance/negative rates/YCC/QT); **limits** +
  2021–26 record. 4 matplotlib figs + 2 mermaid; bilingual glossary. Went **untouched**; the session was a **four-step
  outward chain from one seed question — *how does the Fed actually create/drain reserves?*** → **§10 Applied:** **(10a)**
  reserves are a **closed system** (Fed sets the total, banks are price-takers — "hot potato"; QT = passive run-off);
  **(10b) IORB** = interest on balances they *already hold* (reserves ARE Fed deposits), floors the rate by arbitrage +
  ON RRP sub-floor + FHLB non-eligibility; **(10c)** reserves = a **bank-only settlement layer** customers never touch
  (cash = the one exit; customer lending creates deposits not reserve outflow, §1); **(10d)** QE = **secondary-market** →
  private seller not govt gets the money (anti-monetary-financing firewall), and the **allocative insight (his, correct)** =
  why the Fed buys *neutral* Treasuries → the bond-free version is the **MAS FX model (§4)**. **Calibration:** the signature
  **"mis-*located*" pattern four times in one session** — right instinct, wrong locus, integrated instantly; value =
  correct-premise + name-structure + *validate his correct allocative insight* + forward-hook. He built his own chain to the
  module finale. Math grep+Playwright clean. **Next:** E03 §4 (MAS) closes the module, then E04 (fiscal) or rotate.
- **2026-07-25 — Economy & Finance · E03 §2 (interest rates & the time value of money) ✅ finalized → Module E03
  half-built** (§1 money ✅, §2 rates ✅; §3 Fed model & §4 MAS remain). Body (drafted 07-21): interest = the *price of
  time*; the **TVM master formula** run both ways ($FV=PV(1+r)^n$ compounding + Rule of 72; $PV=FV/(1+r)^n$ discounting —
  the discount rate = the argued-over number, Stern-vs-Nordhaus callback; perpetuity/Gordon; **NPV**); **real vs nominal
  / Fisher** + TIPS breakeven; **no single rate** (risk-free + term/credit/liquidity premia); the **yield curve**
  (expectations + term premium; **inversion → recession**, the E02 §4 §6 leading indicator + 2022–24 case); **bonds
  price↔yield inverse + duration** (finishes the SVB story). 6 matplotlib figs + mermaid one-pager. Went **untouched**;
  the session was a **three-step outward chain from one seed question — *who sets US Treasury yields, government or Fed?***
  → **§10 Applied:** **(10a)** three actors — Treasury *issues* (price-taker at auctions), market *prices* (long = exp
  avg short + term premium), Fed sets only the overnight rate → inversion = Fed-vs-market; **(10b)** his hypothesis
  *could the government manufacture an inversion to pressure the Fed?* — **premise wrong** (govt auctions, doesn't set
  yields) **but instinct found the real lever: issuance composition** → 2024 **Activist Treasury Issuance ("stealth QE")**
  (Miran-Roubini), corrected as self-defeating (lowering long yields *is* easing; false signal the Fed reads through; bill
  rollover cost) — real pressure = jawboning/dove-appointments/fiscal-dominance (E02 §3 §11); footnote **YCC** = central
  bank not govt (Fed 1942–51, BoJ); **(10c)** keystone reframe — inversion is a **forecast, not pressure**;
  money-weighted positioning, not public opinion; a **recession forecast** via the market predicting the Fed's **reaction
  function**; grain of truth but **expectation ≠ control** (2022–23 "higher for longer," market priced cuts that never
  came). **Calibration:** the **signature pattern in its "mis-*located*" variant** — right intuition (state *can* affect
  the curve), wrong mechanism (decree vs issuance), integrated the re-location instantly; value = correcting the premise
  + naming the real lever + swapping pressure→forecast + live 2024–26 detail, not re-teaching. Reinforces the standing
  econ-sparring rule (v29). Clean finalize, no body edits; math Playwright-verified. **Next:** E03 §3 (the Fed model —
  rate-setting, inflation targeting, QE, transmission; §10c's reaction function tees it up), or §4 (MAS), or rotate.
- **2026-07-21 — Economy & Finance · E03 §1 (money & what banks create) ✅ finalized → opens Module E03
  (Money, Banking & Monetary Policy).** Body (drafted 07-07): money as a *ledger of promises* (3 jobs,
  double-coincidence), forms (commodity→representative→fiat, why fiat has value), the **nested aggregates**
  (M0⊂M1⊂M2, base is small), the money-multiplier story **and why it's backwards** (*loans create deposits*,
  BoE 2014; reserves follow lending; repayment destroys money), what *actually* limits lending (capital,
  loan-demand, liquidity — **not** reserves), the two-tier system + bank-run fragility (SVB). Went
  **untouched** — he read solo and brought a **self-directed 5-question chain** that walked outward to the
  global dollar system → **§10 Applied, 5 threads:** (a) multiplier as **ceiling not floor** (his own
  correct reading) + why r→0 doesn't unleash infinite credit (capital/creditworthiness bind); (b)
  **China M2 ≫ GDP** = velocity / M2-GDP ratio = financial *structure* (bank- vs market-based), not wealth;
  (c) **do US aggregates count dollars abroad?** cash yes / **eurodollars no** (institution-location rule);
  (d) **FX-reserves → Treasuries** = ~M2-neutral (money recycles; real effects = foreign M2 + US yields);
  (e) **export-led-growth synthesis** — I corrected the money→inflation step (China *sterilized*, money went
  to *assets*, CPI stayed low/deflationary) and named the **US–China symbiosis (Bretton Woods II /
  exorbitant privilege)**. **Calibration:** confirms the standing rule — on econ he's **generative &
  well-calibrated**; teach by steelman + *locate/name* + correct only the one wrong mechanical step, not
  re-teach. Clean finalize, no body edits. **Next:** E03 §2 (interest rates & TVM / yield curve), or rotate.
- **2026-07-07 — Economy & Finance · E02 §4 (the business cycle) ✅ finalized → Module E02 (Macroeconomics)
  COMPLETE.** Body (drafted 07-02; 4 matplotlib figs + mermaid one-pager + bilingual glossary): anatomy & NBER
  dating ("not a clock"), the **output gap** as the cycle's one state variable, **demand-vs-supply shocks**
  (AD–AS; demand moves P&Y together = fixable, supply moves them apart = stagflation), **propagation**
  (multiplier $1/(1-c)$, accelerator, confidence/coordination, **financial/debt-deflation/Minsky**, inventories)
  + a Frisch–Slutsky rocking-horse lens, the **expectations-augmented Phillips curve** (short-run trade-off,
  vertical long-run at $u^{\ast}$ — the §3 cliffhanger; E03 bridge), and **leading/coincident/lagging**
  indicators. **§10 = a three-thread live session HE drove** — the headline signal, and it advances the standing
  read: beyond being *well-calibrated* in conceptual/social-science, he now **generates his own correct
  extensions/counter-arguments and initiates the deep arc**; I add value by *naming/locating*, not re-ranking.
  **(10a)** he pushed the section's own damper/oscillator lens — "what is the economy's damping term?" —
  yielding automatic stabilizers (passive dashpot, shrinks the multiplier), buffers/consumption-smoothing
  (velocity damping; SG-reserves local lens), discretionary policy (a *laggy active* damper → rules-vs-discretion,
  Taylor rule → E03), and the twist **leverage = negative damping/Minsky** → macroprudential adds it back
  (price-flexibility = the *spring* not a damper). **(10b)** he brought the **live AI boom/bubble** debate in
  precise econ terms (both curves moving; hardware price-hike → investment → oversupply) — **AI-engineer domain
  fused with econ; his E01 §2 §10b semiconductor-cobweb resurfaced**; I web-researched mid-2026 data (hyperscaler
  capex, HBM shortage/glut risk, circular financing, GPU depreciation) → keystone *separate three questions*
  (demand-real / financial-bubble / hardware-overshoot), oversupply = **cobweb + accelerator + bullwhip**,
  circular financing = the 10a negative damping, ranked by layer, bottom line = real transition + capital-cycle
  correction + hardware glut (telecom-2000). **(10c)** he brought his **中国 pre-grad 马克思主义政治经济学** and
  proposed **two original, correct counter-arguments** to Marx's concentration→collapse thesis (wealth dissipation
  富不过三代; human-capital mobility/Musk); teaching move = **split Marx into Pillar A (capital-share crisis) vs
  Pillar B (permanent hereditary class)** — his arguments kill B (correctly) not A — plus **mechanism (right:
  underconsumption = *his own §2 §9b model* = Keynes/Piketty $r>g$) vs inevitability (wrong: investment channel,
  offset-able by the 10a dampers, failed immiseration prediction, multi-causal incl. stagflation, sticky-price
  coordination failure)** → Keynesian synthesis. **Landing (his, agreed): real concentration concern, no destiny
  either way — a policy choice variable. Teach-forward:** peer-level sparring (steelman → locate pillar/mechanism,
  don't correct); he initiates history-of-thought/political-economy depth; **bilingual Western↔Marxist econ
  bridging is load-bearing**; **lead econ with a live case + real-time web research** (confirmed again).
  **Process:** 2 new GitHub math-render traps found+fixed (escaped `\$` colliding with inline `$…$`; indented
  `$$`-in-list) → `authoring-conventions.md` rule 4. Next: **E03 §1 (money & bank credit)** — the
  endogenous/credit-money thread from §2 §9b.
- **2026-07-02 — Economy & Finance · E02 §3 (unemployment & the labour market) ✅ finalized.** Body (4 real
  matplotlib figs + a mermaid one-pager + bilingual glossary): the rate from its precise definition, the
  labour-force accounting, participation/U-6/duration, the four types & NAIRU, Okun's law as the bridge back
  to §1, wage rigidity from §2. **The session (now §11) is the headline signal:** from one buried mechanics
  question — *how is potential growth $g^{\ast}$ actually estimated?* — he pulled a single thread outward
  through the **entire monetary-policy chain**: $g^{\ast}$ is unobservable (methods + real-time-revision
  failure modes) → the **Fed's reaction function** (one lever, two targets; Taylor rule; his premise "both
  high → raise" corrected — high unemployment argues for *cutting*, and stagflation is a genuine conflict) →
  **central-bank independence** (time-inconsistency/inflation-bias, fiscal dominance, the credibility paradox,
  Burns/Nixon 1972) → **a live 2026 case he asked me to web-research** (Powell's chair term ended, **Kevin
  Warsh** — Trump's own pick — held rates 12–0 and flipped the dot plot to a hike bias with inflation past 4%;
  the "capture test" caveat). **Calibration:** in this conceptual/systems domain he is **well-calibrated, not
  mis-ranked** — the corrections he needed were *naming/nuancing* (which world am I in? which gap dominates?),
  not dominant-cause re-ranks. **He also wanted the abstraction grounded in live current events and explicitly
  asked for real-time research** — lead econ/policy sections toward a current case and offer to look it up.
  Next: **§4 — the business cycle** (closes Module E02; assembles cyclical unemployment + output gap + Okun +
  NAIRU↔Phillips, then bridges to E03 monetary policy).
- **2026-06-29 — Economy & Finance · E02 §2 (inflation & price indices) ✅ finalized.** Body (4 figs + one-
  pager): inflation as the rate-of-change of the price level, CPI/basket/Laspeyres, the index family
  (headline/core/PPI/PCE/deflator), real=nominal/index + Fisher, the upward biases, why ≈2%. **Session (§9)
  was two deep threads, both starting from a *moral* unease** — his strongest mode. (9a) "inflation punishes
  thrift" → he **relocated his own critique onto the right target** himself once the pieces were named (mild
  inflation taxes *idle cash* not saving; the real defects are distributional, plus externalities/growth-
  dependence/the discount rate). (9b) he **rebuilt the money-and-growth loop and a steady-state thought
  experiment from scratch**, effectively reinventing *endogenous/credit money* unprompted; needed only two
  corrections (debt-deferral/Minsky; the MPC demand-gap) + naming (Daly's steady-state, scale/distribution/
  allocation). **Confirms: reconstructs macro theory from first principles; teach at full depth.** Next: §3.
- **2026-06-26 — Economy & Finance · E02 §1 (GDP & measuring output) ✅ finalized — opens Module E02.** Body
  (4 figs + one-pager + bilingual glossary): GDP from its one-sentence definition, the three approaches via
  the circular flow, the $C+I+G+NX$ identity with a real cross-country composition plot, nominal vs real +
  deflator + PPP, the welfare critiques + GDP-vs-GNI. **Session (§9):** the built-then-resold-house edge case
  (only *new* production counts; wealth-stock vs GDP-flow); "GDP can be manipulated" calibrated into three
  tiers (rebasing/noise/fraud) unified by **Goodhart's law** + the reward-hacking ML lens; China's growth
  *target* is real not nominal; and **why "+3% can be a crisis for China yet +1% is fine for Singapore"** —
  the break-even/treadmill growth rate + declining potential (the §3 Okun cliffhanger). Fast integration of
  the re-frames; strong systems instinct. Next: §2 (inflation).
- **2026-06-20 — Economy & Finance · E01 §3 (elasticity, surplus & market failure) ✅ finalized.** Body taught
  with 6 real matplotlib curves (per his rule 2) + a bilingual 中文 (大陆/台灣) glossary (his new rule —
  see [[bilingual-chinese-glosses]] / conventions §5). Q&A was his signature **plausible-premise → re-rank**
  applied to **Singapore's sugar policy** (now §8 of the file): he reached for *externality* → re-ranked to
  **information/internality** (∴ the matched tool is *labelling*, not a *sugar tax*); his standout move was
  the **shift-vs-slope** insight — a label *shifts* the demand curve so it beats a tax that only *slides
  along* it precisely **when demand is price-inelastic** (he derived this himself, just needed the wording
  tightened). Also strong: read the **zero-sugar twin** as strategic firm behaviour (product-line versioning)
  and bubble tea as substitution; needed nudging on regressivity, ceteris-paribus (why prices *rose*), and
  not routing the P\*/Q\* *direction* through elasticity. **Calibration:** he learns best by taking a fresh
  concept straight to a **live real-world policy/market** and pressure-testing it — lead future econ sections
  toward a current case to dissect. Bilingual glossing now standard. Next: **§4 — firms, costs & competition.**
- **2026-06-17 — Economy & Finance · E01 §2 (supply, demand & how prices coordinate a market) ✅ finalized.**
  He'd seen S/D before → body easy, untouched; spent the session attacking the model's **foundational
  assumptions** (free market; equilibrium-actually-forms) in his signature plausible-premise→re-rank mode. The
  re-rank (now §10 of the file): **(10a)** *forces* (scarcity, MB/MC — universal) vs *solver* (price mechanism
  is one solver; central planning another) → a planned economy = §6 price-controls at scale, its shortages are
  S/D via a non-price channel, and *why* planning fails = the Hayek **calculation/knowledge problem** (= the §5
  price-as-dual-variable point); genuine residual = **market failure** (competitive assumptions). **(10b)**
  equilibrium = optimality *condition* not search *dynamics* (his own §1 distinction); info lag → **price
  dispersion** (search theory) or, with production lags, **cobweb non-convergence** — which he mapped instantly
  to the **semiconductor cycle**. **Headline for teaching this learner going forward (the v14 calibration):**
  he gave **three durable authoring rules for all tracks** (`agent-docs/authoring-conventions.md`) — (1) **use
  the physics/analogy lens sparingly**, only for genuinely hard ideas; full-Lagrange-for-S/D is overkill and he
  may not recall deep classroom tools; (2) **show real charts/plots** (prefer existing figures, or draw actual
  curves with dummy values) instead of text-only; (3) **always LaTeX for math**. Net: the lens lever is real but
  I'd been over-using it — dial it back, plot more, LaTeX everything. Tight track-economy ("just LaTeX the math,
  finalize"). Next: **§3 — elasticity, surplus & market failure** (his 10a objection lands right on it).
- **2026-06-16 — Economy & Finance · E01 §1 (how economists think: scarcity, opportunity cost, incentives,
  marginal thinking, trade-offs) ✅ finalized.** First hobby-track section. Body pitched through his
  physics/optimization lens (scarcity=constraint, opportunity cost=shadow price/Lagrange multiplier,
  MB=MC=derivative-to-zero, PPF=Pareto frontier, rational agent=spherical cow) and absorbed without challenge;
  he spent the session **attacking the core analogy** with two ML-import objections (captured in §11 of the
  file, summarized in the v13 header). Key takeaways for teaching this track: (a) the **physics/ML-analogy
  lever transfers cleanly to economics** — he reasons about a social science as a coupled optimization system
  and reached for **multi-agent RL / GANs** to model equilibria *unprompted*; (b) his **hypothesis→re-rank
  pattern is subject-independent** (same shape as the CS/serving sessions); (c) he wants the *mechanism behind
  the rule*, not the rule. **Spun off a new subject from this session — see below.**
- **NEW SUBJECT created 2026-06-16 — Game Theory & Strategic Interaction** (`hobby/game-theory/plan.md`, no
  sections yet). He asked for "game theory + related math." Judged it its own subject (not an econ add-on)
  because it **double-serves the econ hobby AND his AI career** (GANs/MARL = learning-in-games; mechanism
  design; Shapley value = SHAP). Plan is concept-first with the math woven in at his level (fixed-point
  theorems, LP/minimax duality, Bayesian games, replicator/learning dynamics). **Open question for him:**
  offered to **promote it to the main `courses/` track** if he wants rigor + demonstrables instead of hobby
  framing — he hasn't answered; default stays hobby. Watch for his AI-vs-econ priority to pick the sequence
  (an AI-fast path G01→G02→G07→G08→G09§2 is pre-drawn in the plan).

## Learning progress (reading track)
- **FORMAT (from 2026-07-02, `prompts/002` → `authoring-conventions.md` §6):** the reading track is **Nat-Geo /
  Discovery genre, NOT a course pre-teach** — latest tech / case studies / debates / currency, wider & deeper than any
  chapter. **Each day = 1 career topic + 1 hobby topic**, and **neither must map to a course chapter or subject**
  (career = any plausible positive-career-effect topic; hobby = anything genuinely interesting, my judgment). The old
  "one theme, two altitudes" structure is retired. Keep production values (why-this framing, real diagrams, verified
  links, LaTeX math, bilingual 中文 glossary).
- **2026-08-11 — reading #14 PREPARED, awaiting the session** (`upskill-readings/2026/08/11-the-unpatchable-bug-and-the-third-magnet.md`;
  created 2026-08-11) — (1) **prompt injection as a structural class, not a bug** (career; **cashes the defensive/appsec
  thread that #13 teed up**) — OWASP's LLM Top 10 v3 (4 Aug 2026) keeps it at `LLM01` for a third year while conceding
  that on raw incident counts it *"wouldn't even make the top 10"*; the framing is **the prepared statement has no LLM
  analogue** (control and data share one flat token stream); the lethal trifecta and Meta's Rule of Two; **detection
  provably fails** (61–72% detection → 0–10% under an adaptive attack; eight defences, eight bypassed); **CaMeL** as the
  boundary rebuilt (77% of AgentDojo with provable security vs 84% undefended); and the mirror image — **GTG-1002** and
  Check Point's nine-agency Mexican breach (1,088 prompts → 5,317 commands, about 400M records) as *agent-as-operator*.
  (2) **altermagnetism** (hobby; **the new magnetic/spintronic seam opened by his corrected HDD background**) — the July
  2026 Europhysics Prize for a third class of magnetic order; the rotation-not-translation symmetry argument permitting
  zero net magnetisation *with* spin-split bands; exchange-enhanced THz dynamics ($\sqrt{H_{A}H_{E}}$, the CuMnAs
  picosecond write); and the live **RuO₂** controversy — neutrons $0.05\thinspace\mu_{B}$ vs muons $4.8\times10^{-4}$ —
  resolving into **a thin-film strain-and-defect question, i.e. his own metrology world**. Cross-story frame is
  deliberately a **different shape from the last three readings** (which were all substrate-swap migrations): both are
  **taxonomy failures** — the classification had no slot for the case where all the action was. 2 ComfyUI illustrations +
  3 matplotlib figures + 3 Mermaid diagrams; all 33 links checked (3 bot-blocked domains swapped for verified
  equivalents); parser-level render-trap check caught and fixed one math-inside-bold leak.
- **Queued / next reading day:** open — pick two fresh topics (one career-benefit, one of-interest), keep diversifying;
  no specific item queued. *(Reading #14 consumed two of the three threads listed below — the appsec/prompt-injection one
  and the magnetic/spintronic one. **Still open: the agent-governance layer above MCP** (authorisation, dissent, human
  escalation) — his strongest engagement axis (v34), and #14's story 1 sharpens the question rather than answering it.
  Also still unused from the security track: **supply-chain attacks, SBOM/provenance**. The magnetic/spintronic hobby seam
  stays live beyond #14 — **HAMR's successors, MRAM/SOT-MRAM as a product, or magnetic materials as a quantum-simulation
  target.** Three standing hands-dirty follow-ups he'd enjoy: (a) a **developmental-interpretability** mini-repro — detect an induction-head/ICL phase transition on a small
  model (RTX 4070); (b) a **block-size-vs-reasoning-accuracy sweep on a small block-diffusion LM** (RTX 4070); (c) the
  **`scx_bpfland` / thermald / PL1-cap A/B** on his Meteor Lake ThinkPad (from reading #11; he's carrying this into a
  separate project).)*
- **2026-08-11 — reading #13 ✅ finalized** (`upskill-readings/2026/08/03-the-majority-machine-web-and-the-atom-thin-transistor.md`; created 2026-08-03, finalized 2026-08-11)
  — (1) **the majority-machine web** (career) — bots crossed to 57.5% of HTML requests on 3 June 2026; the crawl-for-referral
  bargain gone (38,066 pages per referral at the worst); `robots.txt` is a request not a lock, and blocking is self-harm
  (Zhao & Berman: about 7% of *human* traffic lost in six weeks); the replacement stack of Web Bot Auth identity,
  Content Signals policy, and `402`/x402 settlement, with the 15 Sep default flip; (2) **the atom-thin transistor** (hobby) —
  imec/ASML/TSMC complementary MoS₂/WSe₂ at 50 nm CPP on 300 mm, why silicon's sixth-power mobility collapse forces a
  channel-material change, and the honest ranking of contacts/doping/gate-stack/variability against the yield arithmetic.
  **Story 1 became the whole session as a four-claim thesis he authored** (see the v40 header for the full verdict set:
  the missing era 2.5; the detection-vs-blocking decoupling and the attestation-lost-politically relocation; the argmax
  correction with the eligibility-not-traffic salvage; the good-side/bad-side re-fusion; and the ads-are-right-but-the-
  barter-misses arithmetic). **Story 2 produced the bigger keeper: he corrected his background to HDD magnetic recording
  media, not silicon fab** — which re-aimed the whole hobby half onto the trilemma isomorphism, grains-per-feature, and
  HAMR-as-insertion-precedent, and decoupled my own ranked list into *good enough* (contacts) vs *manufacturable, and when*
  (grain-boundary variability).
- **IMAGES (from 2026-07-09, `authoring-conventions.md` §7):** the **ComfyUI** local image tool (Z-Image Turbo) is now in
  play for **path-4** illustrations (conceptual/metaphorical/atmospheric only — real figure → data plot → Mermaid →
  generated image precedence still holds; no real-specific subjects; no baked-in text). Applied across the reading track:
  **4 illustrations** in the two Discovery-register readings (07-02, 07-07); the **7 technical 06-xx readings deliberately
  skipped** (diagrams/code already carry them — an image there would be filler). The reading genre benefits most.
- **2026-08-03 — reading #12 ✅ finalized** (`upskill-readings/2026/07/27-the-crypto-migration-and-the-shrinking-codebreaker.md`; created 2026-07-27, finalized 2026-08-03)
  — Two feature stories, and the **first reading-track outing for the cyber-security track he asked for at kickoff**: (1) **the
  post-quantum cryptographic migration** (career) — hybrid X25519+ML-KEM-768 already carrying over two-thirds of browser traffic;
  the *signature* half still open (ML-DSA's 15 kB handshake wall → Let's Encrypt's **Merkle Tree Certificates**, 3 June 2026);
  **EO 14412** (22 June 2026) with 2030/2031 federal deadlines; SIKE as the "post-quantum ≠ proven" cautionary tale; the durable
  deliverable is **cryptographic agility / a CBOM**; (2) **the collapsing codebreaker estimate** (hobby) — a billion physical
  qubits (2012) → 20 M → under 1 M → under 100 k → **10,000 reconfigurable atoms** (Cain et al., 30 Mar 2026), five orders of
  magnitude driven by **theory, not hardware**. **Story 1 stayed a read.** **The whole session went to a question sitting
  *underneath* story 2** — ***"I am not familiar with quantum computing. What will be its real application beside hacking the
  password?"*** **NEW MODE: he stepped BACK from the material to ask the foundational what-is-this-for question** (the
  practitioner/architect instinct). **NEW DURABLE SIGNAL — a rare self-declared domain gap:** quantum computing **as a
  technology** is novice ground *while the underlying physics is native* (the sign problem, Hilbert-space dimension, DFT's
  multireference failure all landed unscaffolded) ⇒ **teach the technology and its economics, never the physics.** The answer
  that worked was a **credibility ranking, not a survey** — tier 1 simulation (the only structural case; FeMoco; **semiconductor
  defect/dopant chemistry as the target nearest his own decade of failure analysis**), tier 2 optimization (weakest evidence,
  most sales collateral), tier 3 quantum ML on classical data (category error; Tang's dequantization), plus **quantum sensing**
  as the mature non-computing quantum tech (**NV-centre magnetometry is already a real IC failure-analysis tool**). Keeper:
  ***quantum wins first against the method nobody uses (full CI), not the method everyone uses (CC/MP2/DFT)***.
  **Calibration — the signature pattern in a THIRD variant; the corrective move was a DECOUPLING, not a re-ranking:** his
  synthesis *"for now quantum isn't competing on anything classical computing is doing"* **fused** a TRUE practical claim (no
  production workload picks quantum today) with a FALSE structural one (quantum solves a *subset* of classically solvable
  problems — same race, different exponent), and splitting them is what shows **quantum chemistry enters the most crowded field
  in HPC, not an empty one**. ⇒ **Standing refinement: RE-RANK when he mis-orders magnitudes, DECOUPLE when he bundles two
  claims.** Also logged: the **classical-fights-back dynamic** (Sycamore 2019 → tensor networks; Tang), **and the counter-update
  that cuts against his "for now" — Quantum Echoes has so far SURVIVED** (an April 2026 tensor-network rebuttal concluded the
  opposite). Landing analogy from his own world: **a quantum computer is closer to a synchrotron beamline than to a server.**
  **Teach-forward (generalises v28): for ANY unfamiliar domain, give a credibility-ranked map with hype tiers separated and
  vendor incentives named — not a survey.** Process: one **new Mermaid diagram** (the four-tier credibility map) built on
  finalize because the ranking *was* the artifact; 7 Q&A sources added and verified; render-trap greps clean (**the footer
  math-in-italic trap bit again and was caught by the parser check, not the regex**).
- **2026-07-26 — reading #11 ✅ finalized** (`upskill-readings/2026/07/22-programmable-kernels-and-redefining-the-second.md`; created 2026-07-22, finalized 2026-07-26)
  — Two feature stories, a **deliberate step off the LLM-internals axis into systems + physics breadth**: (1) **eBPF / `sched_ext`**
  (career) — safe, verifier-checked, JIT-compiled programs injected into a running Linux kernel; the CPU scheduler now hot-swappable
  (Linux 6.12); (2) **redefining the SI second on optical atomic clocks** (hobby) — NIST Al+ ion clock at ~$5.5\times10^{-19}$, the
  ~2030 roadmap, leap-second abolition by 2035. **Story 2 stayed a read (his call: "no question on the second topic"); Story 1 became
  a LIVE HARDWARE DEBUG of his own Meteor Lake ThinkPad** — the most *applied* a reading has gotten, and a new signal that a career
  reading now functions as a **launchpad for real work** (he carried the fix into a separate project). **The thread:** can `sched_ext`
  fix a Wine game that lags whenever one core pegs 100%? **Reframe** = one-core-100%/others-idle is a **serial-bottleneck signature**,
  not a scheduling-imbalance one (no scheduler parallelizes serial work). **He localized it to *thermal* by exemplary empirical method**
  (Psensor >90 °C → dust-clean → 70–80 °C → lag dropped = a clean natural experiment), **confirmed by hardware introspection I ran**:
  per-core throttle counters ~2300 on exactly the two **favored 5.0 GHz P-cores**, zero elsewhere; **PL1 uncapped at 115 W** on a
  28 W-nominal chip → the **boost↔throttle oscillation IS the stutter**; `thermald` off. **Calibration — the SIGNATURE PATTERN again,
  now on a *systems/hardware* axis:** right **mechanism** (thermal throttle), but he **mis-ranked the *leverage* of the remedy** — his
  "migrate to a cooler core" is the *weakest* knob (laptop = shared cooling budget; cool cores are the slow cores; sustained load
  reheats in ~10 ms), the *same* mis-*ranking* shape as v24/v30 (physical magnitudes) and v32 (institutional mechanism), and he
  integrated the re-ranking instantly. **On systems/hardware he's a strong empirical debugger** (hypothesis-driven, real tools, controlled
  perturbation); my value = **hardware introspection (throttle counters, RAPL), NAMING the oscillation, the counter-intuitive
  cap-to-go-faster, and a measurement rig** (throttle-count delta + MangoHud A/B). Honest verdict handed back: `sched_ext` — the reading's
  own shiny tool — is **not** the fix here (can't add cooling; placement-only, a safe later experiment). **Teach-forward: steelman his
  hypothesis, confirm with real introspection, then RANK the magnitudes/leverage of candidate fixes** (ranking, not mechanism, is his
  recurring gap). Process: clean finalize; "What we worked out" added (Story 1 only); math unchanged, render-trap greps clean; 2 ComfyUI
  path-4 illustrations + 1 matplotlib clock-accuracy plot + 1 Mermaid diagram. Handoff note written to local `temp/` (gitignored).
- **2026-07-22 — reading #10 ✅ finalized** (`upskill-readings/2026/07/10-diffusion-llms-and-the-fusion-power-race.md`; created 2026-07-10, finalized 2026-07-22)
  — Two feature stories: (1) **diffusion language models** (career) — non-autoregressive, parallel-block text generation
  (Gemini Diffusion, Inception Mercury, open-weights DiffusionGemma); (2) **the private fusion race** (hobby) — HTS/REBCO
  compact tokamaks (SPARC/CFS), the $P \propto B^{4}$ law, and the AI-datacenter power deals funding it. **UNUSUAL: both
  stories became deep discussions** (hobby/physics story normally just a read) — a new signal that on Discovery-register
  topics he now spars on *both* halves. **Career (AI) side — generative and correct, his core domain:** he **proposed the
  right serving-economics answer himself** — *diffusion's speed is a single-user / low-batch win, not multi-user-efficient*
  (roofline: a single diffusion request already sits near the compute roof, so it **pre-spends the FLOP headroom AR banks for
  concurrency**; memory-light/no-KV-cache but FLOP-heavy → the binding constraint flips HBM→FLOPs; real choice = a crossover
  in the load×latency-SLO plane) — and generated an **original, field-aligned architecture idea** (one dual-mode AR+diffusion
  model; **diffuse the thinking tokens, AR the answer**), which is feasible (AR = masked diffusion with a 1-token LTR schedule;
  **BD3-LM / Eso-LM / DiffuLLaMA** already interpolate). My value = **naming (roofline), locating the catch** (dependency
  mismatch — diffusion parallelizes weakest exactly where reasoning is most serial → *diffuse breadth not the chain*, use
  semi-AR blocks for CoT + AR answer; RL-credit-assignment + CoT-faithfulness wrinkles, the latter an **07-07 interp callback**),
  and **bringing live 2026 research**. **Calibration — reinforces the standing rule on his strongest axis:** on LLM
  internals/architecture/serving he is a **peer-level generative sparring partner**, not mis-ranked. **Fusion side — the
  physical-magnitude-ranking pattern recurred (the v24 refinement):** his rare-earth-export-control question flagged a **real
  secondary exposure** (yttrium+gadolinium *are* on China's April-2025 list) but the implicit ranking needed correcting — I
  **located the magnitude** (~100 kg RE/plant, a micron-thin film ≈ a couple of wind turbines) and **re-ranked the real wall**
  (**tritium ≫ tape-fab throughput ≫ RE-refining ≫ raw ore**); softened because he *asked* rather than asserted. Second fusion
  thread (MCF vs laser-ICF): framed as **"two different games"** (ICF won the science — NIF, only ignition, 8.6 MJ/gain 4.13;
  MCF leads commercially — FIA 62% magnetic-family; ITER lapped by privates). **NEW durable signals:** (1) reading-track
  **hobby/physics stories now also become sparring sessions**; (2) confirmed **peer-level on AI *architecture design*** (generates
  novel, correct directions); (3) new **hands-dirty follow-up = a block-size-vs-reasoning-accuracy sweep on a small
  block-diffusion LM (RTX 4070)** — *"how much serial-ness does reasoning need?"* — joins the standing devinterp/LLC mini-repro.
  **Teach-forward: pair his LLM-serving/architecture domain with live 2026 papers; steelman + locate/name; on
  physical-magnitude / supply-chain questions, *rank the magnitudes*.** Full record in the reading's "What we worked out"
  section. **Process — reading-track dating rule (his correction):** filename + header = **creation** date (07-10); finalize
  date (07-22) only in the footer + this log (as with reading #9: file `07-…`, finalized 07-10). GitHub math
  render-trap greps clean; 2 ComfyUI path-4 illustrations + 1 matplotlib $B^{4}$ plot + 1 Mermaid AR-vs-diffusion diagram.
  *(2 ComfyUI illustrations: a typewriter streaming glowing marks vs a block resolving from noise; a plasma torus in a magnet ring.)*
- **2026-07-10 — reading #9 ✅ finalized** (`upskill-readings/2026/07/07-reading-ai-minds-and-the-cosmic-movie.md`)
  — Two feature stories: (1) **mechanistic interpretability / "the MRI for AI"** (career) — features, sparse autoencoders,
  Golden Gate Claude, circuit tracing; (2) **the Vera C. Rubin Observatory / LSST** (hobby) — 3.2-gigapixel camera, the
  20 TB/night firehose, the dark-matter link to Vera Rubin. **Story 2 was a read (no discussion); Story 1 he drove into a
  full training-methodology thesis** off his **model-eval-team** background. **Thesis (final sharpened form):** train an LLM
  like teaching a kid — **phase transitions should be CLOSED-LOOP, gated on readiness (eval + interp), not OPEN-LOOP token
  budgets**; **NOT** loss-replacement (loss stays for pretraining — he was firm). **Calibration — the v20–v25 rule again:
  systems/conceptual → well-calibrated + generative; he corrected me twice** (I over-read it as "replace loss," then "just
  data scheduling") and sharpened it to a **control-theory reframe**. Value added = **naming/locating:** the **RL precedent**
  (his exam-gate is already real in post-training — automatic curricula = **Vygotsky ZPD**; RLVR = grading-by-test); the
  **three pretraining blockers** (LR-horizon coupling → **WSD**; eval noise → **interp as leading+smoother indicator**,
  LLC/induction-heads, **Goodhart-milder because gate ≠ differentiable target**; compute-predictability = ops); the
  **failure modes** (fine-grained curriculum ≈ shuffling at scale; the sample-efficiency gap ⇒ **learner not syllabus**,
  BabyLM); and the **open question he surfaced** — the **remediation policy on a failed gate**. Full record in the reading's
  "What we worked out" section (with devinterp/LLC/MDA follow-up links). **Teach-forward: peer-level sparring partner on AI
  training/methodology — steelman + locate, bring live research.** *(2 ComfyUI path-4 illustrations added — the AI-mind
  metaphor + a generic observatory dome.)*
- **2026-07-02 — reading #8 ✅ finalized** (`upskill-readings/2026/07/02-undersea-cables-and-argentinas-inflation-war.md`)
  — **first reading under the new format.** Two feature stories: (1) **undersea cables** (career) — the physical internet
  & the 2023–25 grey-zone sabotage front line; (2) **Milei's Argentina** (hobby) — the disinflation shock. *(A first
  draft this day was a networking RTT/HTTP **pre-teach**; scrapped as wrong-genre per `prompts/002`.)* He **drove both
  with a thesis** — treats readings as sparring, not passive intake. **Calibration — one clean instance of each half of
  the v21 split in one session:** *Story 1 (Starlink-vs-cables, physical/systems)* — well-calibrated on the
  systems/economics moves (cheap launch = the real lever; distributed resilience; seabed-sabotage asymmetry — credited),
  **mis-ranked the physics** ("phased array + laser → same bandwidth, no interference → free scaling"): re-ranked to
  **spatial reuse of a shared, finite spectrum** capped by diffraction $\theta \approx \lambda/D$ + orbital geometry
  (sub-linear) vs fiber's **linear private-waveguide** scaling, plus the **demand-geometry crux** (satellite capacity is
  spread over area; demand + cables are concentrated → **dense areas are satellites' *hardest* case**, inverting his
  "grow into dense markets" intuition) → landed **tiered system: fiber core + LEO edge/latency overlay, not
  replacement**; integrated instantly on naming. *Story 2 (Milei, social-science)* — **well-calibrated** (per v20/v21): a
  coherent pro-reform thesis (**malinvestment / flight-from-cash**; **attribution** — structural uncompetitiveness
  predates Milei, ~70 yrs of import-substitution; the **53%→~32% poverty rebound** supporting "pain front-loaded") that
  **largely holds** and needed **naming/nuance, not a re-rank**: the **real-exchange-rate anchor** (*confidence ≠
  competitiveness*), **trade is USD-invoiced** so hyperinflation didn't stop trade (the `cepo` did → **lifting it is the
  real win**), and the synthesis **two export sectors on two clocks** (commodities never stopped & are rate-exposed now;
  manufactured/new exports need the stability precondition — his sequencing applies *there*). **He refined his own
  argument mid-thread** (the trade-under-hyperinflation sequencing point) — peer-level. Only over-rank: "the lost demand
  was all fake" — some was genuine immiseration (real-wage collapse). **Teach-forward (re-confirmed):** physical/
  mechanistic → let him hypothesize, then re-rank to the dominant mechanism; systems/social-science → full depth, lead
  with naming/nuance. **Process:** he caught a mis-cited link (a generic **BBC topics feed** labeled as an Argentina
  page) → a citation must resolve to *fixed, on-topic content*, not a rolling feed (HTTP 200 ≠ valid citation); swapped
  to a dated Semafor article. Standing instruction confirmed this session: **always commit & push material (drafts
  included).**
- **2026-06-15 — fifth reading entry ✅ finalized** (`upskill-readings/2026/06/15-llm-inference-serving.md`):
  LLM inference serving — (1) continuous batching (Anyscale); (2) prefill/decode: chunked prefill (Sarathi-Serve)
  vs disaggregation (DistServe). Deliberately adjacent to the 06-14 course session (LLM-serving **memory**) to add
  the **scheduling** axis while fresh. He engaged it the same way as v10 — re-derived the engine from his own vLLM
  ops priors rather than the text, sharp-hypothesis mode. **Three threads (now the "What we worked out" record in
  the file):** (1) *"decode is bandwidth-bound → optimize by using more bandwidth"* — premise right, conclusion
  flipped: bandwidth is **already saturated**, so the lever is **tokens-per-byte-moved**; split into aggregate
  throughput (batching amortizes the *fixed, shared* weight traffic; KV traffic is per-sequence & unshared → the
  wall) vs per-request TPOT (quantization / GQA / speculative decoding shrink bytes-per-token). (2) *continuous
  batching vs PagedAttention* — his separation instinct was right; two wordings corrected: unit is **sequences in
  one batch** (goal = no idle slots, not constant count), and **PagedAttention ends over-*reservation*, it does NOT
  oversubscribe/overcommit VRAM** (the "avg≪max bet" lives at the scheduler-admission layer, hedged by preemption);
  he then asked the right follow-up — *does the preemption net degrade perf?* → yes: recompute/swap, rare=tax,
  chronic=**thrashing** (= yesterday's OS page-thrash one layer up); preemptions in the vLLM log = over-admitted.
  (3) **the headline he reached himself:** *if disaggregation under-utilizes each GPU, how can it beat Sarathi?* →
  it's a **trade-off, not strictly better** — he correctly saw colocation's higher HW utilization and only needed
  the hidden premise named: **objective is goodput-under-SLO, not unit-utilization**; disaggregation spends
  utilization to buy zero-interference + per-phase-optimal parallelism + independent scaling (cost: KV transfer
  over the interconnect); regime rule = few-GPU/loose-SLO→chunk, many-GPU/tight-SLO→disaggregate. **Signals:**
  (a) **LLM-serving internals confirmed a strength on BOTH axes now** (memory v10 + scheduling v11). (b) Same
  hypothesis-pattern as v10 — real-effect premise, needs the dominant frame named — but **his self-correction of
  wording mid-thread** ("by sequences I mean…", "by oversubscribe I mean…") shows the micro-precision gap closing.
  (c) roofline / arithmetic-intensity / PCIe-vs-HBM reasoning is fluent and reusable. (d) clean track-economy:
  "it is a trade-off, not better, understood. We can finalize here." **Teach forward:** keep letting him state the
  plausible hypothesis, then re-rank against the dominant mechanism; he integrates instantly.
- **2026-06-12 — fourth reading entry ✅ finalized** (`upskill-readings/2026/06/12-dataclasses-and-protocols.md`):
  Python `dataclass` + `typing.Protocol` — the pair he flagged unfamiliar in the same-day M01 Ch2 §1 pipeline-skeleton
  session, picked up immediately to consolidate while fresh. **Closed the gap cleanly.** The session was almost
  entirely a **mechanics pressure-test in his signature mode** — sharp yes/no hypotheses about flag combinations
  until the model broke, then the precise why. Keepers he landed: (1) the article's "a slots class may not have
  default values" is true only for *manual* `__slots__` (class-var vs slot-descriptor name collision); `slots=True`
  (3.10+) was added to kill exactly that footgun — *he caught the apparent contradiction with my skeleton and made
  me resolve it* (verify-don't-trust again, now on Python mechanics). (2) **`frozen` and `slots` are orthogonal —
  semantics vs storage**: `frozen` bans *all* writes (reassign AND add, via `__setattr__`); `slots` removes `__dict__`
  so it blocks *unknown names while still allowing reassignment* — the mutable-but-fixed-schema case frozen can't
  express. (3) once `frozen=True`, **`slots=True` is droppable with no correctness harm** — pure perf/memory knob
  (he reasoned his way to this himself). (4) instance method-attachment is blocked, and instance-assigned functions
  aren't bound methods anyway (descriptor protocol fires only on class-stored functions). (5) **Protocol conformance
  is checked *statically* by default** (mypy/pyright verify signatures+types); `@runtime_checkable`+`isinstance` is a
  shallow escape hatch (name-presence only, no signatures; `issubclass` breaks on data members). Clean split he
  adopted: **Protocol = static contract, Pydantic = runtime validation, opposite ends on purpose.** **Signals:**
  (a) two of his opening hypotheses were *half-wrong* ("frozen lets me add fields, only slots blocks"; "only slots
  catches typos") and corrected without friction — his **macro/systems intuition is strong but local Python-semantics
  precision is the gap** (consistent with the 06-12 course-session read: strong at design altitude, needs calibration
  at micro-mechanics). (b) verify-don't-trust meta-skill showed up again — he flagged the article-vs-skeleton
  contradiction unprompted. (c) good track-economy again: "we can finalize here," "no need to change the plan."
  (d) `dataclass`/`Protocol` now move OUT of the unfamiliar column — he has a precise frozen/slots/defaults/methods
  model and the static-vs-runtime Protocol philosophy. Solid primer for **M05 Ch2** (he declined to pull Pydantic
  forward; it stays a section there + M13 Ch1/Ch4 for the LLM-output angle).
- **2026-06-11 — third reading entry ✅ finalized** (`upskill-readings/2026/06/11-git-archaeology-and-software-design.md`):
  (1) Git as a code-*reading*/history tool (Tekin pickaxe article + Julia Evans *Inside .git*) — the
  entry queued from M04 Ch1 §1; (2) Ousterhout *A Philosophy of Software Design* (deep modules /
  complexity) — his #1 gap. **Reading #1 — the standout thread (he drove it):** he quickly went past
  "git log searches history" to *"can I just delegate `find when & why this code was added, whether
  it's still needed, and is it safe to remove` to an agent?"* — and we worked out the keeper principle:
  **that compound question is four sub-questions on different epistemic ground, and git history only
  covers the past two.** Git records the *past* (when/why = ground truth, agent reads it well); "still
  needed / safe to remove" is a *present-dependency-graph + future-runtime* question git is silent on,
  and the agent answers all four in the **same confident voice**. Two traps he locked in: (a) the
  **fabricated "why"** when commit hygiene is bad — agent invents intent from the diff; *defence: demand
  the quoted commit/PR*; (b) **"safe to remove" = proving a universal negative** — grep/agent can't,
  esp. in Python (dynamic `getattr` dispatch, decorator/framework entry points, external cross-repo
  consumers); absence of evidence ≠ evidence of absence. **Discharge = falsify, not accept:** full test
  suite + type checker for static callers, then **deprecation telemetry / canary in prod** for the
  dynamic/external ones ("zero *observed* calls > zero *greppable* calls" — his physics "run the
  experiment, don't trust the model" instinct again). His refined claim: *rely on agents for archaeology
  (when + recorded why); never accept "safe to remove" without falsifying it* — a clean **composer split**
  (agent owns retrieval, he owns the universal-negative safety judgment). **Signal:** his "know when to
  distrust AI" reasoning is sharp and *specific* — he can name exactly which sub-claim is unverifiable
  and why; this is his strongest meta-skill showing up again, now applied to agent delegation. Lands in
  his real gaps (testing, observability) as the *remedy*. **Reading #2 — a metacognition signal:** he
  recognised mid-read that the Ousterhout material overlaps the course track and asked whether he must
  finish it. **Correct, well-calibrated call — chose to skim-not-master**; logged as a deliberate *primer
  for M04 Ch2 (Decomposition)* + M07. Three keepers he's carrying now: **deep-not-just-small** (the
  monolith fix is *deeper* modules, not merely more files — the bit most get wrong), **strategic-vs-tactical**
  (agent = tactical tornado by default; the strategic ~15% is his job — same shape as the "safe to remove"
  lesson), **"define errors out of existence"** (design the error away > handle it → bridge to M05 types +
  his LLM-reliability gap). **Process note:** he's now comfortable *stopping a reading early* when the course
  will cover it — good track-economy judgment; reading track is exposure/priming, course track is mastery.
- **2026-06-10 — second reading entry ✅ finalized** (`upskill-readings/2026/06/10-gpu-performance-and-the-ai-era-engineer.md`):
  (1) Horace He *Making Deep Learning Go Brrrr From First Principles* (compute/memory/overhead regimes,
  arithmetic intensity, operator fusion); (2) Addy Osmani *The Next Two Years of Software Engineering*.
  **Reading #1 — the standout signal:** he understood the article fast (operator fusion was the one new
  piece) and immediately **reframed the whole time/speed framework onto the energy/power/heat axis** —
  unprompted, his physics + semiconductor-failure-analysis lens. He worked the full picture: data
  movement dominates energy even more than time (~600–1000× DRAM-vs-FLOP), the regimes remap (compute-
  bound = most energy-efficient; memory-bound decode = wasteful; overhead-bound = doubly bad via leakage),
  and — the genuinely sharp insight — **"time is the `max`, energy is the `sum`": overlap hides time but
  not joules, so the roofline can mislead on power.** Took the three energy-only levers (static/leakage +
  race-to-idle; the V²f cubic wall → slow-and-wide → why GPU beats CPU on perf/watt; precision as a
  quadratic compute + linear movement win) and the thermal feedback loop (leakage↑ with T → throttle →
  perf, spatial hotspots in memory/interconnect = his old failure-analysis world). **Confirms & sharpens
  the prior signal:** GPU/AI-hardware is a real strength, and the *distinctive lens he brings* is
  **energy/thermal/device physics** — he learns systems best by re-deriving them through the physics he
  already owns. Flagged follow-ups: on-package HBM as an energy-per-bit (wire-length→capacitance) move;
  energy-per-token back-of-envelope. **Reading #2:** he used it to check whether his **course plan**
  follows the article's advice — it does, almost point-for-point (M07/M08/M09/M10 = Osmani's complementary-
  skills list; M04–M06 = the "know when to distrust AI" verification skill; M14 = composer/orchestrator).
  Two takeaways recorded: the alignment is **convergent not copied** (plan predates his reading it →
  corroboration), and **he's *ahead* on the composer/agent-orchestration shift** (already builds framework-
  less agent pipelines — consistent with the 06-09 applied-context-engineering signal; a real edge to lean
  into). **Honest watch-item surfaced & accepted:** the "distrust AI" skill is a *doing*-skill that cashes
  out in his weakest areas (testing/types/reading diffs); the plan front-loads *understand* and back-loads
  *build/demonstrate* to Phase 6 — lever if it feels too theoretical is to pull real-code (arena/aquarium)
  application forward. **Mild metacognitive note:** he sought some reassurance the path is correct (asked
  twice if the courses match the recommendation) — worth periodically affirming the plan is on-track.
- **2026-06-09 — first reading entry ✅ finalized** (`upskill-readings/2026/06/09-async-concurrency-and-agent-context.md`):
  (1) Python concurrency — async/await vs threading; (2) Anthropic *context engineering for agents*. He
  drove both into strong Q&A. **Async/eval thread:** correctly reasoned that for CPU-bound work threads
  beat async (async freezes the loop) but **initially stopped short of the GIL point** — needed the
  correction that threads don't parallelize CPU either (GIL serializes; fix = processes / native libs
  that drop the GIL / GPU); took the `run_in_executor(process_pool)` hybrid well. Also held a
  **misconception that async clients get server-side optimization** — corrected: server can't tell, wire
  requests identical, throughput ceiling is the rate limit not the client model. **Context-engineering
  thread (his strongest contribution):** independently re-derived the Anthropic framework from his own
  coding-agent practice — plan-first (= system-prompt-at-right-altitude), repo structure/READMEs/`docs/`
  (= retrieval index + JIT retrieval), grep-vs-embeddings retrieval, and compaction strategies. His
  Claude-Code-vs-Cursor observations were accurate; correct intuition that Cursor's faster retrieval is
  architectural (embeddings outside the model loop) and that its instant compaction is amortised/avoided.
  **Signals:** systems reasoning on concurrency/GIL is now strong and confirmed (consistent with §2);
  **emerging real strength in *applied* context engineering / agent-ergonomics** — thinks about how to
  set agents up to succeed (plans, structure, docs). Possible follow-ups he flagged: Cursor-vs-Claude
  retrieval/compaction internals; an arena audit for sequential `await`s that should fan out.
- **Active production concern surfaced:** `arena-concept-experiment` (just launched, low traffic) has
  **Lambda cold-start latency** hurting first-load UX (esp. leaderboard) — improvement plan written to
  his local `temp/arena-cold-start-latency-plan.md` (gitignored). May implement later. Suspected
  secondary cause to verify: dev RDS auto-pause.

## Pointers
- Change history (archived `vN` session notes): [`learner-profile-history.md`](learner-profile-history.md)
- Course roadmap & progress: [`courses/plan.md`](../courses/plan.md)
- Daily reading track: `upskill-readings/{yyyy}/{mm}/`
- Project setup brief (read-only, human-authored): `prompts/000-project-setup.md`
