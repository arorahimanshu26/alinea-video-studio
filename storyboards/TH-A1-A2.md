# TH-A1-A/B (Quinn, Confusion) and TH-A2-A/B (Greg, Started after 40): edit brief

Status: footage generated and approved for expression (calm, serious; slight warmth only on product beat and CTA). Edit not started. Build after DS-A1 is finished. One session in this repo at a time.

## Raw footage (Focal, library=false; AI-generated likeness and voice of consenting employees)

| Clip | Focal media id | Length | Words |
|---|---|---|---|
| Quinn opener A | c3d6669d-ddc7-4c5d-a207-f2869a7df1de | 9.06 s | "Nearly four in ten Americans who don't own stock say they don't understand the stock market. So you open another tab. And another." |
| Quinn opener B | e27047e9-a6b5-465e-a796-a55a9cee7f22 | 11.07 s | "It's 11:40 PM. Third thread on index funds. Still no idea what to buy. You're not alone. Nearly four in ten who don't own stock say the same." |
| Quinn body + closer A | 10aecd9f-06a8-4252-ab97-c0d0c7132dbd | 26.08 s | body 0–19.7 s ("The number one reason ... what changed and why."), closer A from 19.76 s ("Four in ten say they don't get it. Start where every change comes with a why. Start with one hundred dollars.") |
| Quinn closer B | 14c2ef2f-82a2-4408-a1fa-9a05e5db6b5e | 7.07 s | "11:41 PM. One portfolio. Every change explained. Start with one hundred dollars." |
| Greg opener A | 66616684-c77e-4f11-a79b-b3b267c4c23a | 9.06 s | "Nearly one in four Americans didn't start investing until after forty. So if you're just starting now, you're not the exception." |
| Greg opener B | 421bb64d-61e4-486d-94cc-c010765beac4 | 11.07 s | "You're forty-six. You just opened your first investing account. Now what? You're not late. Nearly one in four Americans didn't start investing until after forty." |
| Greg body + closer A | 521011c9-f6e3-486d-8889-7940097db9ba | 30.08 s | body 0–23.95 s ("But here's the gap ... what changed and why."), closer A from 24.0 s ("One in four started after forty. Today can be your start. Start with one hundred dollars.") |
| Greg closer B | fe2dcb62-c77c-4d7f-96d8-a54810bad074 | 6.08 s | "You're forty-six. Day one: one portfolio, one hundred dollars." |

Assembly: **A** = opener A + body + closer A (one clip). **B** = opener B + body cut before closer A + closer B. Cut times above are from the ElevenLabs word timestamps; confirm with faster-whisper on the clip audio before cutting.

Audio: the clips carry Seedance's generated audio, made from the ElevenLabs voices (Quinn VO `JoRm7DO4qjHC3o1lDLfo`, Greg VO (AI) `KZrYjvrP6GKYQlBQflFt`, eleven_v4). Listen first. If the voice drifts from the ElevenLabs take or lip-sync is off, regenerate the same lines with the ElevenLabs connector and lay that audio over the picture. "Alinea" must sound "uh-lin-eya"; "AI" is the letters.

**Wording change on Greg's body (flag to Compliance):** he says "feel confident in their investing skills", not "feel confident they'll reach their goals". The Empower source measures confidence in investing skills; the goals wording is unsupported. Scripts doc needs the same fix.

Target length: tighten to about 30 s with jump cuts (remove breaths and pauses, 1.15× punch-in on every other cut, recipe in `prompts/edit-recipes.md`). Never cut inside a stat sentence.

## Edit (style cards: `styles/talking-head-ai.md`, reference ads IH858-05, IH812-03, IH788-01, IH817-03)

- Captions: TikTok Sans, white with black stroke, current word on #8C60D2, lower third, never over a stat card or label.
- Stat behind the head (rembg matte): Quinn "Nearly 4 in 10" on his stat line; Greg "Nearly 1 in 4". Always include "Nearly" (source is 38.6% / 23%).
- Glass stat cards beside the presenter: Quinn "44% say it's money"; Greg "51% vs 31%" rings with "Started at 18 or younger" / "Started at 40 or later" and "feel confident in their investing skills". Each with "Source: Philadelphia Fed, 2025" or "Source: Empower, 2025" while visible.
- Greg "You can start with the Claude portfolio": real Claude screen recording (Focal 651d91e4) **cropped to the portfolio header only** (no chart, no Allie summary figures).
- Product beat ("With Alinea, you pick a portfolio. Each month, AI updates it..."): real Holdings recording (Focal 4183579d from 1.10 s, status bar and stats strip cropped) in a screen card at 90% width over the presenter, plus callouts "Why each stock is held" and "AI updates the weights monthly".
- B openers: Quinn "11:40 PM" coded phone card (as DS-A1-B); Greg "46" tag beside him.
- Progress counter 1/3 → 3/3 (stat, gap, plan).
- Labels from 0 s, readable through at least 5 s: "Alinea Employee" and "AI Generated Content".
- End card: "Talking head (AI Quinn or Greg; Claude portfolio shown; $100)" variant from `disclosures/END-CARDS.md`, verbatim, at least 1 s.
- Run the QA list in CLAUDE.md, then Side-Kick on script and end card. Upload the four finals to Focal (library=false) and report links.

## Storyboard (posted 2026-12-17; built without waiting for approval, as asked)

Layout (all four): presenter full frame, 720p upscaled to 1080x1920; jump cuts on every pause > 0.22 s, alternate normal / 1.15x framing; nothing outside the platform safe area (288-1248 px down, 120-888 px across) except the end-card legal line and the product screen card's right edge (brief asks for 90% width; TikTok's icon rail overlaps it).
Labels "Alinea Employee" + "AI Generated Content" from 0 s to the end card. Progress 1/3 (stat) -> 2/3 (gap) -> 3/3 (plan). Captions: TikTok Sans 54 px, white with black stroke, current word on #8C60D2, 1040-1248 px. Stat line: presenter drops (Quinn 300 px, Greg 480 px; top filled with a darkened blur of the room) so the big stat sits behind the head and the head clips only the bottom of it. End card: talking-head variant, verbatim, from the CTA line to the end (>= 2.5 s). No music (none available); clip audio loudness-normalised to -16 LUFS.

### TH-A1-A (29.9 s speech + end card)
| Time | Words (caption) | On screen |
|---|---|---|
| 0.0-5.6 | Nearly 4 in 10 Americans who don't own stock say they don't understand the stock market. | low framing |
| 5.6-7.3 | So you open another tab. | normal framing |
| 7.3-8.1 | And another. | punch framing |
| 8.1-10.9 | The #1 reason people don't invest? | normal framing |
| 10.9-12.7 | 44% say it's money. | punch framing |
| 12.7-15.9 | So that's two walls: money, and understanding. | normal framing |
| 15.9-17.5 | Here's the part the number leaves out: | punch framing |
| 17.5-19.7 | more jargon doesn't fix it. Knowing why does. | normal framing |
| 19.7-22.7 | With Alinea, you pick a portfolio. | punch framing |
| 22.7-24.7 | Each month, AI updates it and tells you what changed and why. | normal framing |
| 24.7-26.0 | Nearly 4 in 10 say they don't get it. | punch framing |
| 26.0-28.0 | Start where every change comes with a why. | normal framing |
| 28.0-29.9 | Start with $100. | punch framing |

### TH-A1-B (32.3 s speech + end card)
| Time | Words (caption) | On screen |
|---|---|---|
| 0.0-1.7 | It's 11:40 PM. | normal framing |
| 1.7-3.4 | Third thread on index funds. | punch framing |
| 3.4-5.3 | Still no idea what to buy. | normal framing |
| 5.3-6.2 | You're not alone. | punch framing |
| 6.2-9.5 | Nearly 4 in 10 who don't own stock say the same. | low framing |
| 9.5-12.3 | The #1 reason people don't invest? | normal framing |
| 12.3-14.1 | 44% say it's money. | punch framing |
| 14.1-17.3 | So that's two walls: money, and understanding. | normal framing |
| 17.3-18.9 | Here's the part the number leaves out: | punch framing |
| 18.9-21.1 | more jargon doesn't fix it. Knowing why does. | normal framing |
| 21.1-24.1 | With Alinea, you pick a portfolio. | punch framing |
| 24.1-26.1 | Each month, AI updates it and tells you what changed and why. | normal framing |
| 26.1-27.8 | 11:41 PM. | punch framing |
| 27.8-29.0 | One portfolio. | normal framing |
| 29.0-30.6 | Every change explained. | punch framing |
| 30.6-32.3 | Start with $100. | normal framing |

### TH-A2-A (32.2 s speech + end card)
| Time | Words (caption) | On screen |
|---|---|---|
| 0.0-4.7 | Nearly 1 in 4 Americans didn't start investing until after 40. | low framing |
| 4.7-6.8 | So if you're just starting now, | normal framing |
| 6.8-7.8 | you're not the exception. | punch framing |
| 7.8-8.7 | But here's the gap: | normal framing |
| 8.7-13.9 | 51% who started at 18 or younger feel confident in their investing skills. | punch framing |
| 13.9-16.8 | Only 31% who started at 40 or later do. | normal framing |
| 16.8-18.5 | Look closer at the 31%. | punch framing |
| 18.5-19.7 | You can't get the years back. | normal framing |
| 19.7-21.6 | You can start with the Claude portfolio. | punch framing |
| 21.6-23.7 | With Alinea, you pick a portfolio. | normal framing |
| 23.7-27.3 | Each month, AI updates it and tells you what changed and why. | punch framing |
| 27.3-29.2 | Nearly 1 in 4 started after 40. | normal framing |
| 29.2-30.6 | Today can be your start. | punch framing |
| 30.6-32.2 | Start with $100. | normal framing |

### TH-A2-B (32.4 s speech + end card)
| Time | Words (caption) | On screen |
|---|---|---|
| 0.0-1.3 | You're 46. | normal framing |
| 1.3-3.4 | You just opened your first investing account. | punch framing |
| 3.4-3.9 | Now what? | normal framing |
| 3.9-4.8 | You're not late. | punch framing |
| 4.8-8.8 | Nearly 1 in 4 Americans didn't start investing until after 40. | low framing |
| 8.8-9.6 | But here's the gap: | normal framing |
| 9.6-14.8 | 51% who started at 18 or younger feel confident in their investing skills. | punch framing |
| 14.8-17.7 | Only 31% who started at 40 or later do. | normal framing |
| 17.7-19.4 | Look closer at the 31%. | punch framing |
| 19.4-20.6 | You can't get the years back. | normal framing |
| 20.6-22.6 | You can start with the Claude portfolio. | punch framing |
| 22.6-24.6 | With Alinea, you pick a portfolio. | normal framing |
| 24.6-28.2 | Each month, AI updates it and tells you what changed and why. | punch framing |
| 28.2-29.5 | You're 46. | normal framing |
| 29.5-30.2 | Day one: | punch framing |
| 30.2-31.5 | one portfolio, | normal framing |
| 31.5-32.4 | $100. | punch framing |

Beat overlays: Quinn stat card "44% say it's money" + Philadelphia Fed chip on "44% say it's money" through "two walls"; Greg 51% / 31% rings ("Started at 18 or younger" / "Started at 40 or later", "feel confident in their investing skills", Empower chip) on the two gap lines; Greg "You can start with the Claude portfolio": Claude recording 651d91e4 cropped to y 95-380 px (header only; no chart, no Allie summary figures); product beat: Holdings recording 4183579d from 1.10 s at 90% width with callouts "Why each stock is held", "AI updates the weights monthly". B openers: Quinn coded phone "11:40 PM" with tabs stacking; Greg "46" tag.

### Flags
- Quinn body clip 10aecd9f: Focal's transcript is garbled (e.g. "Fluent ends, through AI, doesn't fix it") while his other three clips transcribe cleanly. Its pause pattern matches the ElevenLabs cut points (19.62-19.89 s vs 19.76 s), so it may be a transcription failure rather than voice drift. Not verified by ear or by a second recogniser yet; caption split of this clip is by pause pattern only.
- "Nearly" rule: Quinn closer A ("Four in ten say they don't get it") and Greg closer A ("One in four started after forty") are spoken without "nearly"; captions add it. The voice differs from the caption on those two lines.
- Greg's "feel confident in their investing skills" contradicts scripts/substantiation.html, which records Empower's wording as "feel confident they will reach their financial goals". The Empower page could not be fetched from this session. Compliance must settle which is right before launch.
- Holding logos (Microsoft, Google, Nvidia, Tesla etc.) appear on the real app screens, including the "How it works" chip in the Claude header.

### Renders (Focal, library=false, uploaded 2026-12-17)
| Deliverable | Full cut | 5 s opener |
|---|---|---|
| TH-A1-A (Quinn) | https://app.focal.inc/spaces/996cfae3-7ae2-4cbe-907e-f203092b2240/library?file=ea2e0ae3-ec6c-4689-af3c-683dd3f72fdb | https://app.focal.inc/spaces/996cfae3-7ae2-4cbe-907e-f203092b2240/library?file=bb31f1a2-0f27-451a-b031-db03f118747b |
| TH-A1-B (Quinn) | https://app.focal.inc/spaces/996cfae3-7ae2-4cbe-907e-f203092b2240/library?file=d6b008ed-bf23-4fb9-a390-305b9609bbfd | https://app.focal.inc/spaces/996cfae3-7ae2-4cbe-907e-f203092b2240/library?file=b802402f-f431-416a-8ea4-352d382b9253 |
| TH-A2-A (Greg) | https://app.focal.inc/spaces/996cfae3-7ae2-4cbe-907e-f203092b2240/library?file=fabc12bd-3895-404e-9445-794cc4205be1 | https://app.focal.inc/spaces/996cfae3-7ae2-4cbe-907e-f203092b2240/library?file=50e249ed-ed56-4b5c-9963-8bc7c7af47d3 |
| TH-A2-B (Greg) | https://app.focal.inc/spaces/996cfae3-7ae2-4cbe-907e-f203092b2240/library?file=00e7c9d4-6549-4f6a-b787-aa3e9aa670c8 | https://app.focal.inc/spaces/996cfae3-7ae2-4cbe-907e-f203092b2240/library?file=ab93c968-60ee-465e-99f6-c7b3701d68c8 |

Drafted to the guidelines; not reviewed by Compliance. Side-Kick not yet run.
