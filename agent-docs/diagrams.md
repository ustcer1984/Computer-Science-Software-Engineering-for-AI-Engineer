# Diagrams convention

> **Scope:** project-level — applies to **all tracks** (course, reading, hobby, and any future track).

## The principle (this is the part that matters)

**A diagram must display correctly in any plain viewer — GitHub, raw markdown, PDF/HTML
export — so always commit a rendered image (SVG/PNG), not just source that needs a live
engine to render.** That's the only hard requirement. *How* you produce the image is open.

## You choose the tool — Mermaid is allowed, not mandatory

- **Mermaid is fine** (and there's ready-made tooling for it below), but you are **not
  obliged to use Mermaid only.**
- **Other tools are welcome** — e.g. **draw.io / diagrams.net**, Excalidraw, Graphviz,
  PlantUML, matplotlib, a hand-built SVG, etc. Pick whatever renders the idea clearest.
- **You may also use an existing online diagram or image directly** — link or embed a
  suitable public image/diagram instead of authoring one, when that's the best fit.
  (For images that live remotely, prefer committing a local copy so the doc still renders
  if the source disappears; keep the original URL in a caption or comment for provenance.)
- **For non-diagram *illustrations* (conceptual/metaphorical/scene-setting art), you can also
  generate images locally** via the `comfyui-media` skill — but that's governed by its own rule:
  see [`authoring-conventions.md`](authoring-conventions.md) §7 (precedence, hard limits, provenance).
  This `diagrams.md` doc stays about *structural* diagrams and *data* figures.
  - **Generated images can't render text** — so to put crisp **labels, arrows, highlight boxes, or
    callouts** on a generated illustration, use the **two-layer workflow**: generate the text-free
    picture with ComfyUI, then draw the annotations on top with **matplotlib or PIL** (a deterministic
    overlay). Keep the **annotation script** beside the image as its source of truth (like a matplotlib
    figure's `.py`), alongside the generation prompt. This is also how you make an *annotated scene*
    (a generated backdrop carrying a precise labeled layer) when a plain Mermaid/matplotlib diagram
    would be too sterile. Recipe: `comfyui-media` skill → `references/annotate.md`.

Whatever the source, keep an **editable source of truth** beside the rendered image where
practical (the Mermaid/PlantUML/draw.io source in a collapsed `<details>` or a sibling
file), so the diagram stays diffable and editable.

## ALWAYS verify the rendered image visually

**After generating any diagram — Mermaid or otherwise — open the produced image and look
at it.** Render tools regularly emit images that *parse* fine but *look* wrong. Check for:

- **overlap** — nodes/edges/labels colliding or sitting on top of each other;
- **incorrect position / layout** — arrows crossing badly, clusters in the wrong place,
  truncated or cut-off content;
- **font too small / unreadable** — text that won't be legible at normal viewing size;
- **missing or blank elements** — e.g. a stripped `<foreignObject>` leaving a blank box.

Use the Read tool on the SVG/PNG (it renders images visually) to inspect it; if it looks
wrong, fix the source (simplify the graph, shorten labels, bump font size, switch tools)
and re-render until it's clean. **Do not commit a diagram you haven't looked at.**

> **Judge font size at GitHub's column width, not at the image's own size.** *(Owner, 2026-12-04, on
> M03 Ch4 §1: "Many figures have problem of small fonts.")* GitHub shows an image at its natural width
> but caps it at the ~880 px article column, so a wide figure is **shrunk** and its text shrinks with it
> (a 14-in matplotlib figure with 9-pt labels showed up at ~7 px; a wide `flowchart LR` likewise).
> Looking at the SVG on its own hides this. Rules:
> - **matplotlib:** total width ≤ 10.5 in (matplotlib SVG is in pt, so ≈ 1,000 px → shown at ~0.9×);
>   text **≈ 12 pt** (`rcParams`: `font.size`/titles/axis labels 12, ticks/legend 11.5; don't pass
>   per-call `fontsize`). That shows at ≈ body-text size (16 px). 14 pt was judged **too large** by the
>   owner the same day ("make them similar to the text body font size"); 9 pt at 14 in was too small. **Stack multi-panel figures vertically** (`subplots(n, 1)`) instead of side
>   by side. Put a long legend below the axes rather than over data.
> - **Mermaid:** prefer `flowchart TB` when an LR chain plus side nodes would exceed ~880 px; the
>   render script pins the natural width, so check it in the SVG's root `width=`.
> - **Check:** load the SVG in a page with an 880-px-wide body (`<img style="max-width:100%">`), next
>   to a line of 16-px text, screenshot, and compare. Labels should match body text: neither clearly smaller nor clearly larger.
> - **Scope:** applies to figures made from 2026-12-04 on. The owner said not to revise earlier
>   sections' figures (2026-12-04), so leave them as they are unless he asks.

> **Look at it in a BROWSER, not through cairosvg.** *(Found 2026-09-17 while preparing Econ E06 §3.)*
> The Read tool cannot display an SVG directly, so the obvious move is to convert it with `cairosvg`
> first — and for a **Mermaid** diagram that conversion is actively misleading. Mermaid renders with
> `htmlLabels: false`, which emits `<text>`/`<tspan>` at x-positions computed from **Chrome's** font
> metrics; cairosvg substitutes a different font, so every label overflows its box and the diagram looks
> catastrophically broken when the committed SVG is perfectly fine. The already-shipped E06 §2 one-pager
> "failed" this way before the real cause was found. **matplotlib SVGs convert fine** (they carry explicit
> glyph positioning), so cairosvg is still the quick path for data figures.
> **For Mermaid, screenshot the SVG in the real browser instead:**
> ```js
> // node shot.mjs <abs-path-to.svg> out.png   — Playwright is installed globally (see authoring-conventions §4)
> import { chromium } from '<npm root -g>/playwright/index.mjs';
> const [src, out] = process.argv.slice(2);
> const b = await chromium.launch();
> const p = await b.newPage({ viewport: { width: 1400, height: 1000 }, deviceScaleFactor: 2 });
> await p.goto('file://' + src); await p.waitForTimeout(600);
> await (await p.$('svg')).screenshot({ path: out }); await b.close();
> ```
> Then `Read` the PNG. The same Playwright session is what the rule-4 live-blob check uses, so it costs
> nothing extra.

---

## Mermaid path (one recommended option, with tooling)

**When you choose Mermaid: author in Mermaid but commit the rendered SVG.** Mermaid is
client-side rendered — it only shows up in viewers that ship a Mermaid JS engine
(Cursor/VS Code with an extension). It does **not** render in most plain markdown
viewers, in many PDF/HTML exports, and is unreliable on GitHub. So we keep the
Mermaid text as the editable source of truth **and** commit a pre-rendered SVG that
displays everywhere.

## What a diagram looks like in a doc

After rendering, each diagram is wrapped like this (managed by the script — don't
hand-edit the markers):

```
<!-- DIAGRAM:START -->
![Diagram 1](diagrams/<doc-basename>-1.svg)

<details>
<summary>Diagram source (Mermaid)</summary>

​```mermaid
flowchart LR
  A --> B
​```

</details>
<!-- DIAGRAM:END -->
```

- The **SVG** is what readers see in any viewer (GitHub, raw markdown, PDF export).
- The **Mermaid source** stays beside it in a collapsed `<details>` — diffable and
  editable. It is the source of truth.
- SVGs live in a `diagrams/` folder next to the doc, named `<doc-basename>-<N>.svg`.

## Workflow for agents

1. **Adding/editing a diagram:** just write or edit a ```` ```mermaid ```` block in
   the doc (a bare block, or the one inside an existing `<details>`). Don't write the
   `![...](.svg)` or the `DIAGRAM:START/END` markers by hand.
2. **Render:** run `npm run diagrams` (renders every doc under `courses/` and
   `upskill-readings/`) or target one file: `node scripts/render-diagrams.mjs <file.md>`.
   This is **idempotent** — it re-renders from the Mermaid source and rewrites the
   wrappers, so it's safe to run repeatedly.
3. **Look at the rendered SVG** (Read tool) and confirm it's clean — see "ALWAYS verify
   the rendered image visually" above. This step is **required**, not optional.
4. **Commit both** the updated `.md` and the generated `.svg` files.
5. **Structural check (optional / pre-commit):** `npm run diagrams:check` confirms every
   block is wrapped and every referenced SVG exists, without writing anything. Note this
   is only a *structural* check — it does **not** catch overlap/layout/font problems, which
   is why step 3 (looking at the image) is mandatory.

## Hard constraints (why the config is the way it is)

- **No `<foreignObject>` in output.** GitHub's markdown sanitizer strips it, leaving a
  blank image. `scripts/mermaid.config.json` sets `htmlLabels: false` to avoid it, and
  the render script *fails* if any SVG still contains `<foreignObject>`.
- **Mermaid must actually parse.** Mermaid's strict parser rejects some things lenient
  in-editor previews accept. Known gotchas already hit in this repo:
  - Gantt: `call` is a reserved keyword — don't name a task `call X` (use `fetch X` etc.).
  - quadrantChart: data points need bracketed coords — `"Label": [0.2, 0.8]`, not `0.2 0.8`.
- **The width must come from the ROOT `<svg>` tag — the "10-pixel speck" trap.**
  *(Found & fixed 2026-08-03 while finalizing reading #12.)* `mmdc` emits `width="100%"`, and
  `scripts/render-diagrams.mjs` pins that to the diagram's natural width so GitHub doesn't upscale
  narrow diagrams. It reads the width from the root `viewBox` — and Mermaid frequently emits a
  **non-zero viewBox origin**, either a float epsilon (`0 -0.000003814697265625 …`) or a real offset
  (`-50 -10 …`). An unanchored `/viewBox="0 0 …"/` therefore misses the root element and instead matches
  the first **arrowhead `<marker viewBox="0 0 10 10">`**, pinning the whole diagram to `width="10"`.
  The result is an **invisible 10×5 speck on GitHub** — while `npm run diagrams`, `diagrams:check`, a
  local `<img>` at explicit width, and even a cairosvg conversion all look perfectly fine. **Nine
  committed diagrams had silently shipped this way** across `courses/`, `hobby/` and a finalized
  reading. The regex is now anchored to `<svg` with any numeric origin, plus a `w > 20` floor that
  *throws* rather than writing a bogus width. **Detection, if you suspect it:** compare the root
  `width="…"` against the viewBox width, or — the check that actually catches it — load the *rendered
  GitHub blob* and read `naturalWidth` on the `<img>`; a `10x5` there means the speck.
- **Tooling:** `@mermaid-js/mermaid-cli` (`mmdc`) via Puppeteer. The render script reuses
  the system Chrome (`/usr/bin/google-chrome-stable` etc.) so the heavy Chromium download
  is skipped on `npm install`. Set `PUPPETEER_EXECUTABLE_PATH` to override the browser.

## Files

- `scripts/render-diagrams.mjs` — the renderer/rewriter.
- `scripts/mermaid.config.json` — Mermaid config (`htmlLabels: false`).
- `scripts/puppeteer.config.json` — Puppeteer args (`--no-sandbox`).
- `package.json` — `diagrams` and `diagrams:check` npm scripts.
