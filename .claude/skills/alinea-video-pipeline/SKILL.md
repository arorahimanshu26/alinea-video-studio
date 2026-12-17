---
name: alinea-video-pipeline
description: Build an Alinea paid-social video (Deepstash, talking head, animated explainer) in this repo from a brief, end to end: style card, storyboard, 5-second test, HyperFrames render, QA, feedback, save the style. Use for any "build deliverable X", "make the talking head", "render the Deepstash" request in this repo.
---

# Alinea video pipeline

Follow CLAUDE.md for brand, footage and compliance rules. This skill is the order of work.

## 1. Gather
- Read the brief row for the deliverable and its script lines in `scripts/data-angle-scripts.html`. Use the words exactly.
- Read the style card in `styles/`. If it doesn't exist, run `copy-video-style` on the reference first.
- Pull footage into `media/` with the Focal MCP: screens per `assets/SCREENS.md`, B-roll by search. For talking head, build the voice (ElevenLabs) and generate a 5-second lip-sync test (Runway or Higgsfield) before anything else.

## 2. Storyboard
Table: time, exact words, on screen, component (from `prompts/edit-recipes.md`), source clip and in/out points. Mark where each label, source chip and the end card sit. Stop and get approval.

## 3. Five-second test
Build `work/<ID>/` as a HyperFrames project, render 0–5s only, look at stills at 0s, 2s and 5s, then show it. Stop and get approval.

## 4. Full build
- One composition per beat; transitions per the style card (whip pans, not zooms, unless the card says otherwise).
- Captions from Whisper word timings; labels per CLAUDE.md; end card from `disclosures/END-CARDS.md`.
- Render 1080×1920, 30 fps, H.264, AAC 48 kHz, to `renders/<ID>.mp4`.

## 5. QA
Run the QA list in CLAUDE.md. Extract stills (ffmpeg `-ss` before `-i`) at 0s, 3s, 5s, each stat, the product beat and the end card, and look at them. Fix and re-render before showing.

## 6. Feedback loop
Take timestamped notes ("at 0:06, move the caption up"), apply, re-render only the affected beats where possible.

## 7. Save
When the user approves, add any new rule (size, timing, colour, position) to the style card and to `prompts/edit-recipes.md` if it's reusable. Note the deliverable as done in the brief.

## 8. Compliance handoff
Ask the user to run Side-Kick (shared claude.ai skill) on the final script and end card, or run it if it's installed. Never call a video approved or compliant.
