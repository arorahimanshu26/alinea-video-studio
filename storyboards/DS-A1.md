# DS-A1-A / DS-A1-B storyboard (Deepstash v2, Angle 1 Confusion)

Status: posted, not approved (user asked to proceed without waiting). 30 s, 1080×1920, 30 fps, H.264. No voiceover.
Script: `scripts/data-angle-scripts.html`, Angle 1, 30s. Words used exactly. Build: `builds/DS-A1/build.py` (one spec → both videos; 8 s onward is identical in A and B).
Footage: Higgsfield AI B-roll (people/places/objects only) → "AI Generated Content" label from 0 s to 27.3 s and the **Deepstash with any AI-generated B-roll** end card.
Text card: frosted glass (white 14 %, 24 px blur, 32 px radius), TikTok Sans 700 50 px white with 6 px black stroke, built line by line, current word on a #8C60D2 box. Whip pans (8 % slide, 6 frames, motion blur) at every footage cut.

## Opener A (stat first)
| Time | Exact words | On screen | Component | Source |
|---|---|---|---|---|
| 0–4 | "Nearly 4 in 10 Americans / who don't own stock say / they don't understand / the stock market." | s1: woman in bed at night, face lit by phone. "4 in 10" (Instrument Sans Condensed Bold 380 px, #A885E0) behind her head | Text behind person (rembg matte), glass card, source chip "Source: Philadelphia Fed, 2025", progress 1/3 | Higgsfield s1 |
| 4–8 | "So you open another tab. / And another." | s2: she sits up, laptop beside her, rubs forehead | Glass card | Higgsfield s2 |

## Opener B (scene first)
| Time | Exact words | On screen | Component | Source |
|---|---|---|---|---|
| 0–2 | "It's 11:40 PM. / Third thread on index funds. / Still no idea what to buy." (card runs 0–4) | Coded phone, clock "11:40 PM", three blank browser tabs stack (no words, no logos) | Coded graphic | coded |
| 2–4 | (card continues) | s1: woman in bed at night | Whip pan in | Higgsfield s1 |
| 4–8 | "You're not alone. / Nearly 4 in 10 who don't / own stock say the same." | s2 with "4 in 10" behind her head | Text behind person, source chip, progress 1/3 | Higgsfield s2 |

## Shared 8–30 s (identical in A and B)
| Time | Exact words | On screen | Component | Source |
|---|---|---|---|---|
| 8–13 | "The #1 reason people / don't invest? 44% say / it's money. So that's / two walls: money, / and understanding." | s3: man at kitchen table at night, laptop (screen away). Glass stat card "44% / say it's money" from 9.2 s | Stat card + source chip "Source: Philadelphia Fed, 2025", progress 2/3 | Higgsfield s3 |
| 13–19 | "Here's the part the / number leaves out: / more jargon doesn't fix it. / Knowing why does." | s3b: same man, side angle, chin on hand, thinking | Glass card, progress 3/3 | Higgsfield s3b |
| 19–25 | "With Alinea, you pick / a portfolio. Each month, / AI updates it and tells / you what changed and why." | s4 (calm morning, coffee) under a real screen card: Portfolio Holdings recording, "Why each stock is held" → "Current Investing Thesis" | Real screen card (850 px, 40 px radius), 0.5× speed | Focal 4183579d, from 1.10 s, status bar cropped (stats strip excluded) |
| 25–30 | A: "4 in 10 say they don't get it. / Start where every change / comes with a why. / Start with $100." (+ source chip) · B: "11:41 PM. One portfolio. / Every change explained. / Start with $100." | s4, then purple end card from 27.3 s under the text card | Glass card | Higgsfield s4 |
| 27.3–30 | End-card text (AI B-roll variant, verbatim) | Purple ground, Alinea mark, App Store badge, disclosure 22 px | End card | disclosures/END-CARDS.md |

## Decisions and open items
- Claude screen recording (651d91e4) **not used**: it shows a growth chart and daily return figures.
- No music bed: Higgsfield audio generation is not exposed in this session and other paid tools were not approved. Videos are silent; add music before launch.
- App Store badge: Apple's official artwork (via the MIT `store-badge` npm package). Alinea's in-house end cards also carry an Apple trademark line; END-CARDS.md does not. Ask Side-Kick.
- The product-beat thesis text mentions "relative underperformance" of a holding. No figures, but flag for Compliance.
- A opener: s1 frames her head in the centre, so a full cut-out hid "in" in "4 in 10". The matte is faded out above her hairline (y 560–625 px) so the stat sits in front of her hair and behind her face only. B is unchanged.
- Big "4 in 10" behind the person, and A's closing line, drop "Nearly" (source figure 38.6%). The script is the reviewed copy, but flag for Compliance.
- 22 s: the real holdings recording shows a holding's company logo clipped at the top edge next to "How it works". It is app content, not a third-party app logo, but flag for Compliance.

## Generated footage (Higgsfield Seedance 2.5, 720p 9:16, upscaled to 1080x1920 30 fps, audio dropped)
Canvas: https://higgsfield.ai/canvas/0fafcd5f-0754-4fd1-9a47-f36f2494fdd0 (224 credits). Each clip was checked frame by frame: no readable screens, text or logos.
Focal copies (library=false): s1 faab8339-3d85-411e-8aca-c64549e12466, s2 f8f9c272-1d7e-4a53-82bb-b46c35333310, s3 9418227c-0ce7-482e-bfb1-2fc2e2864c3f, s3b 99e5f1eb-3cd9-417c-b014-ffd5ea2d1002, s4 feff01bd-39e9-422c-94ff-fcaff00b4f3d.
Cut-outs: `builds/DS-A1/make_matte.sh` (rembg u2net_human_seg, VP9 with alpha).

## Renders (2026-12-17, 1080x1920, 30 fps, H.264, 30.0 s, silent; Focal library=false)
- DS-A1-A: https://app.focal.inc/spaces/996cfae3-7ae2-4cbe-907e-f203092b2240/library?file=38b0ea52-97d1-43e2-8b76-d7b90299c97c (5 s opener: fc872b95-0aa0-4657-af3b-e12e9a036039)
- DS-A1-B: https://app.focal.inc/spaces/996cfae3-7ae2-4cbe-907e-f203092b2240/library?file=2a6ec35c-3099-494a-9194-eb66345d7887 (5 s opener: 132bbf90-9eb8-4b94-82a8-c25f01b1fdc0)
- Not re-rendered for the "Nearly 4 in 10" rule (user instruction): the big behind-the-person "4 in 10" (A 0-4 s, B 4-8 s) and A's closing line "4 in 10 say they don't get it." lack "Nearly". Fix in the next revision.
- B at 6.5 s: her hand partly covers the "in" of "4 in 10" (still readable).
