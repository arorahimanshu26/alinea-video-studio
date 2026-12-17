# Round 1: Data-Angle Test, opener A/B

Ten 30-second 9:16 videos testing one variable: the opener. **A** opens on the stat. **B** opens on a second-person scene and lands the stat by second 3–4. Within an angle, everything after the opener is identical (lines, visuals, music, product beat, end card), so results read as the opener alone.

Scripts: `scripts/data-angle-scripts.html` (compliance-reviewed; also in Google Docs). Substantiation: `scripts/substantiation.html`. Use the script words exactly.

Under-20s cuts come after round 1 is approved.

## Deliverables

| ID | Format | Angle | Opener | Presenter | Style card |
|---|---|---|---|---|---|
| DS-A1-A | Deepstash v2 | 1 Confusion | A | none | styles/deepstash-v2.md |
| DS-A1-B | Deepstash v2 | 1 Confusion | B | none | styles/deepstash-v2.md |
| DS-A2-A | Deepstash v2 | 2 Started after 40 | A | none | styles/deepstash-v2.md |
| DS-A2-B | Deepstash v2 | 2 Started after 40 | B | none | styles/deepstash-v2.md |
| TH-A1-A | Talking head | 1 Confusion | A | Quinn (AI) | styles/IH812-03.md (split screen) |
| TH-A1-B | Talking head | 1 Confusion | B | Quinn (AI) | styles/IH812-03.md |
| TH-A2-A | Talking head | 2 Started after 40 | A | Greg (AI) | styles/IH788-01.md (big stat text) |
| TH-A2-B | Talking head | 2 Started after 40 | B | Greg (AI) | styles/IH788-01.md |
| AN-A2-A | Animation | 2 Started after 40 | A | none | Built in claude.ai (Motion), not in this repo |
| AN-A2-B | Animation | 2 Started after 40 | B | none | Built in claude.ai (Motion), not in this repo |

Presenter assignment is a starting assumption: Quinn for Confusion, Greg for Started after 40. Swap if the user says so.

## Step 0: style cards

Run `copy-video-style` on each reference (download from Focal with the Focal MCP, 9:16 versions) and save a card to `styles/<code>.md`:

| Reference | Focal id (9:16) | Why |
|---|---|---|
| IH897-01 Deepstash | 3ba05310-7bcc-4f92-86b5-017b1b95bd4a | Baseline Deepstash: keep its reading pattern |
| IH812-03 Paparazzi Quinn | 63d2bb4b-60fa-4939-8881-b68b08f9f898 | Split screen: presenter top, app UI bottom |
| IH788-01 Quinn Playlist Pro | acceaa32-3c04-4aac-9033-f9183a4a9d03 | Big yellow stat text, phone-on-laptop UI, outfit-change re-hook |
| IH858-05 Quinn Claude Portfolio | 958122e8-d8c4-4f18-b819-9d87c181a194 | Desk setup, logo pop-ups, lifestyle cutaway |
| IH817-03 Jin $5/day | da0c8919-cec3-429d-80a7-363e9797c6ea | Green pixel number type, timeline overlays |

Then write `styles/deepstash-v2.md` from IH897-01's card plus the Deepstash v2 rules below, and show it to the user before DS-A1-A.

## Deepstash v2 (new format)

IH897-01 is a static text block over B-roll. v2 keeps the line-by-line reading but adds motion and depth:

- Lifestyle B-roll per opener (Focal first; Higgsfield for gaps, people and places only).
- The opener's stat word or number set large **behind** the person (person cut-out; recipe in `prompts/edit-recipes.md`).
- Script builds line by line in a frosted-glass card; only the current word is highlighted.
- Stats appear as glass stat cards with a source chip ("Source: Philadelphia Fed, 2025").
- Progress counter 1/3 → 3/3 for the three peaks.
- Product beat: real app screen card, 90% of frame width, rounded corners, soft shadow.
- Whip pans between beats (not zooms). Upbeat music bed.
- End card from `disclosures/END-CARDS.md`.

B-roll per opener: Confusion A, a person scrolling a phone at night; Confusion B, phone at 11:40 PM with stacked browser tabs then the person; Started after 40 A, a person in their 40s at a kitchen table; B, the same person opening an app on their phone.

## Talking head pipeline (Quinn, Greg)

Quinn and Greg are Alinea employees and have consented to AI-generated versions of their likeness and voice.

1. **Source footage** from Focal. Greg: raw takes "IH681_Script 1/3/4 … Greg" (e.g. 832df016-7951-4505-9b4c-585175747f25, 4f14fca4-72f6-4d64-94e0-bc227e28b51f). Quinn: no raw takes found by search; use clean to-camera stretches of IH858-05 / IH812-03 / IH788-01 with no overlays, or ask the user for raw takes.
2. **Voice:** ElevenLabs. Quinn uses his clone "Quinn VO"; Greg uses "Greg VO (AI)", an original designed voice (see styles/talking-head-ai.md). Add pronunciation rules: Alinea = "uh-lin-eya", AI = "A I". Generate one audio file per script line, then join.
3. **Video:** a new-setup still of the person (Runway generate_image), lip-synced with Runway seedance-2.5 (still as reference image + ElevenLabs audio), 9:16. See styles/talking-head-ai.md. **Test 5 seconds first** and show it before full generation.
4. **Edit pass** (HyperFrames), following the style card:
   - Word-level captions (Whisper timings), current word highlighted.
   - Opener A: stat as big on-screen type (IH788-01 yellow). Opener B: scene line as caption, stat card lands at 3–4s.
   - Angle 1: split screen, presenter top, real app UI bottom (IH812-03).
   - Text behind the head for the stat word; jump cuts on pauses over 0.22s with 1.15x punch-ins.
   - Real app screens for the product beat; end card.
5. **Labels on screen by second 5:** "Alinea Employee" and "AI Generated Content". End card: the talking-head variant in `disclosures/END-CARDS.md`.

## Done means

Each deliverable: storyboard approved, 5-second test approved, final MP4 in `renders/<ID>.mp4`, QA list in CLAUDE.md passed, stills reviewed, Side-Kick run on script and end card.
