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
