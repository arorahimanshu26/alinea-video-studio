# AN-A2-A / AN-A2-B storyboard (animation, Angle 2 Started after 40), v2

Status: v2, rebuilt from the reference reels (v1 was the generic dark-line draft). Building now; the 5 s opener test goes to Himanshu first.
30 s each, 1080×1920, 30 fps, H.264, HyperFrames. No voiceover (on-screen words only). Music and disclosures added in post by the editors (no on-screen disclosures, per Himanshu), except the source chip, which is part of the design.
Script: `scripts/data-angle-scripts.html`, Angle 2, 30s. Words used exactly except the one flagged change below. A and B identical from 7.5 s.
Skills, in order: `motion-doctrine` → `cut-the-curve` → `seam-craft` → `hyperframes-registry` (counters, rings, kinetic type, charts). Write `ledger.json`, stamp the seams, `seam-gate.mjs verify` must exit 0.

## What we took from each reference reel (watched in full, 17 Dec)

| Reel | Technique we use | Where |
|---|---|---|
| Dgm6jxOgfV2 (bart.explains.ai, "modern story arc") | Dark checker-grid ground; **source chip** top-right ("SOURCE / Facebook IQ, 2016"); **paper source card** with the figure highlighted in a marker swatch; **ring counter** around the stat; **progress scrubber with flags** along the bottom; a chart line that draws and re-draws | Whole film: ground, source chip, Empower card, 51/31 rings, progress bar |
| Dg-T_nhon82 (addictive.storytelling) | **Stacked headline**: line 1 black/white type, line 2 inverted in a solid pill; **word chip caption** with the key word highlighted inside its own pill; one recurring **carrier character** that walks the eye across every scene; one continuous world, never a hard slide change | Headlines on every beat; the age-line marker as the carrier |
| DfvBoXwovJx (lemo-opuscar explainer) | Huge number over blurred cards ("66 art styles"); **checklist card that ticks item by item** ("Claude Code is working"); stick-figure **people grid** (Nebraska/Boston) | "Nearly 1 in 4" as a 100-figure grid; the product beat as a ticking checklist |
| Dg73jJYA4TX (valerie_aims, 7 skills) | **Big price/number with a label pill above** ("like you paid / €1,000 / TO EDIT IT"); **card fan** of app screens; **sans + italic serif accent word** ("3 kinds of *skills*") | The $100 end beat; the Claude portfolio card fan; accent word per headline |
| DfdAvbfRQY5 (david_knowsai, 7 edits) | **Glass widgets**; **iOS-style toggles** switching on one by one; editorial highlight (yellow marker behind a word) | Toggles on the product beat ("Pick a portfolio / AI updates monthly / See what changed") |
| DfKl-EPM0oI (waitlist tutorial) | **Numbered step chips** (01, 02, 03) top-left; UI cards popping in beside the subject | Step chips on the 3 product steps |

What we are **not** taking: talking-head cut-outs and face masks (no presenter in this film), the pixel mascot (not on brand), third-party logos.

## Look (Alinea brand, reel structure)
- Ground #0B0B0B with a 96 px checker grid at 4 % white (Dgm6jx). One soft #8C60D2 glow behind the hero, travelling with it.
- Accent colour: brand purple #8C60D2 where the reel uses yellow; magenta #FF00EA only for "after 40" (40, 31%, 46). Marker swatch behind highlighted words: #A885E0.
- Headlines: Instrument Sans 800, 92 px, white, stacked: line 1 plain, line 2 inverted (ink type in a white pill, 18 px radius). One accent word per headline in Instrument Sans italic, #A885E0 (the serif-accent move from Dg73j, kept to brand fonts).
- Word chip caption at y 1180: current phrase in a white pill, key word in its own #8C60D2 pill. Words pop in 2–3 at a time, never typewriter.
- Source chip top-right at y 230 while any stat is visible: "SOURCE / Empower, 2025", 2 px #A885E0 outline, mono-style caps.
- Progress scrubber at y 1440: thin line, purple dot travelling 0→30 s, a flag dropping at each of the 3 peaks (replaces the "1 / 3" counter pill).
- Carrier: a small purple **age marker** (rounded tag reading the current age: 18 → 40 → 46) rides a horizontal age line through the whole film, like the walking character in Dg-T. Every seam hands it across.
- Safe zones: nothing below y 1500, nothing in the right 120 px. Brand fonts only (`brand/fonts/`).

## Opener A (stat first), 0–7.5 s
| Time | Exact words | On screen | Motion | Seam out |
|---|---|---|---|---|
| 0–3.0 | "Nearly 1 in 4 Americans didn't start investing until after 40." | First frame composed (thumbnail): stacked headline "NEARLY **1 IN 4**" (line 2 in the pill). Below, a 10×10 grid of stick figures; 23 already lit purple when the frame opens (Dgm6jx "start at 70": no build from zero). Word chips carry the rest of the sentence; "after 40" chip in magenta. Source chip on. | Staged reveals: sentence chips in 3 groups; lit figures pulse once on "after 40" (a cause, not idle) | 3.0: zoom-through into one lit figure |
| 3.0–7.5 | "So if you're just starting now, you're not the exception." | Out of the figure, the age marker "40" drops onto the age line; the camera pulls back to show the line with the grid standing past 40. Headline "YOU'RE NOT / *THE EXCEPTION*". First flag drops on the scrubber. | Inverse zoom ARRIVAL, then stillness 0.4 s before "not the exception" | 7.5: cut-the-curve LEFT along the line |

## Opener B (scene first), 0–7.5 s
| Time | Exact words | On screen | Motion | Seam out |
|---|---|---|---|---|
| 0–3.0 | "You're 46. You just opened your first investing account. Now what?" | First frame composed: giant magenta **46** in a ring counter, age marker "46" on the line. Chips: "You're 46." → "You just opened your first investing account." → 0.5 s hold → "Now what?" in its own purple pill. | Staged reveals, stillness before "Now what?" | 3.0: inverse zoom (Z back), no x travel |
| 3.0–7.5 | "You're not late. Nearly 1 in 4 Americans didn't start investing until after 40." | Pull back: the 46 shrinks into the age marker; the 10×10 figure grid appears past the 40 tick, 23 lit. Headline "NEARLY **1 IN 4**". Source chip on. First flag drops. | Camera with intent, then figure cascade on "1 in 4" | 7.5: cut-the-curve LEFT |

## Shared, 7.5–30 s (identical in A and B)
| Time | Exact words | On screen | Motion | Seam out |
|---|---|---|---|---|
| 7.5–15.0 | "But here's the gap: 51% who started at 18 or younger feel confident in their investing skills. Only 31% who started at 40 or later do." | The **Empower paper card** slides in (Dgm6jx/Dg-T source card): "Empower · 2025 / Age you started investing", with the sentence typeset and "51%" / "31%" in marker swatches. Then two **ring counters** on the age line: 51% at the 18 tick (purple), 31% at the 40 tick (magenta), each ring filling as its number counts up. On "Only 31%" the 51 ring dims and the 31 pushes forward. Second flag drops. Source chip on. | Camera tracks right 18 → 40 along the line; 0.4 s stillness before "Only 31%" | 15.0: zoom-through into the 31 ring |
| 15.0–20.0 | "Look closer at the 31%. You can't get the years back. You can start with the Claude portfolio." | Inside the ring: the 18→40 stretch of line greys and drops away on "can't get the years back". On "the Claude portfolio" a **card fan** of real app screens rises (Dg73j): centre card = the real Claude portfolio header (Focal 651d91e4, cropped to logo and name, no chart, no figures). Headline "START WITH / *THE CLAUDE PORTFOLIO*". | Animated sequence: ring → fan morph (hand-authored) | 20.0: carrier: centre card docks into a phone frame |
| 20.0–26.0 | "With Alinea, you pick a portfolio. Each month, AI updates it and tells you what changed and why." | Phone frame plays the **real Holdings recording** (Focal 4183579d from 1.10 s, stats strip cropped). Beside it, step chips 01 / 02 / 03 (DfKl) with **iOS toggles switching on** one per phrase (Dfd): "Pick a portfolio" → "AI updates it monthly" → "See what changed and why". Age marker rides to 46. Third flag drops. | Sequenced UI life | 26.0: cut-the-curve LEFT |
| 26.0–30.0 | A: "1 in 4 started after 40. Today can be your start. Start with $100." · B: "You're 46. Day one: one portfolio, $100." then "Start with $100." | The age line ends at a magenta **TODAY** tick (A) / **46** (B). Label pill "START WITH" above a giant white **$100** (the Dg73j price layout), Alinea mark, official App Store badge. Scrubber completes. Hold ≥ 3 s. | Staged reveals, then a still hold | end |

## Flagged for Himanshu / Compliance
- **Wording change:** the script's 51/31 line says "feel confident they'll reach their goals". Empower's report measures confidence in **investing skills** (see the claim screenshots), and Greg's talking head already uses that. This film uses "feel confident in their investing skills". The substantiation doc needs the same fix.
- "Nearly" is always on screen with 1 in 4. The figure grid lights 23 of 100 (nearly 1 in 4); confirm 23 against the substantiation figure.
- AI cadence: "Each month" / "monthly" only. No performance: Claude header cropped, Holdings recording without the stats strip. Thesis text mentions "relative underperformance" (no figures): flag, as in DS-A1.
- "$100" is an example; never "minimum". End card and disclosures added in post. Run Side-Kick on the final script before upload.

## Deliverables
5 s opener test of A and B first (shared with Himanshu), then `renders/AN-A2-A.mp4`, `renders/AN-A2-B.mp4`, uploaded to Focal (library=false) and attached to Focal ticket 53b09d06-7891-43b1-a549-6d6fe878811a.
