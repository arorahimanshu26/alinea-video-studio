# Alinea Video Studio

This repo is where Claude Code builds Alinea's paid-social videos: Deepstash (text over B-roll), talking head, and animated explainers. Read this file at the start of every session. It sets the workflow, the brand, and the compliance rules every render must follow.

Alinea is an iOS investing app run by Alinea Advisory Services LLC, an SEC-registered investment adviser. Every ad is reviewed by Compliance in Hadrius before it runs. Nothing made here is "approved" or "compliant" until Compliance says so; say "drafted to the guidelines".

## Workflow (every video, every time)

1. **Read the brief** in `briefs/`. The script text in `scripts/` is the compliance-reviewed copy. Never reword a line on screen or in voiceover without flagging it.
2. **Read the style card** for the format in `styles/`. If a reference ad has no style card yet, run the `copy-video-style` skill on it first and save the card to `styles/`.
3. **Storyboard first.** Write a table, one row per beat: time, exact words, what is on screen, the tool or component. Do not render anything until the user approves it.
4. **5-second test.** Render the opener only (0–5s) and show it. Then build the full cut.
5. **Render** with HyperFrames (`npx hyperframes`). 1080×1920, 30 fps, H.264. Work in `work/<deliverable-id>/`; final files go to `renders/`.
6. **Self-check** against the QA list below, then **take timestamped feedback** ("at 0:06 move the caption up"), fix, re-render.
7. **Save what worked.** When the user approves a cut, update the style card in `styles/` with any new rule (sizes, timing, colours), so the next video starts from it.
8. **Compliance pass.** Run Alinea's Side-Kick skill (from the shared Claude skills on claude.ai; it is not vendored here) on the final script and end card before anything is uploaded to Focal.

## Brand

- **Fonts:** Instrument Sans (brand, in `brand/fonts/`). On-screen ad captions use **TikTok Sans** (white fill, black stroke) to match Alinea's in-house ads; get it with `npm pack @fontsource/tiktok-sans`. Never substitute a look-alike font.
- **Colours:** `brand/tokens/colors.css`. Brand purple `#8C60D2`, light purple `#A885E0`, magenta `#FF00EA`, ink `#0B0B0B`, white. Stat highlights in reference ads use yellow (IH788-01) or green pixel type (IH817-03); see the style cards.
- **Logo:** `brand/logos/` (mark black, mark white, SVG).
- **Pronunciation (voiceover):** "Alinea" = "uh-lin-eya". "AI" = the letters "A I".

## Footage sources

- **App screens:** Focal, folder "B-roll Import (Screens)" (`88dbd9b1-ccef-45c0-9093-4e924714db72`), via the Focal MCP. Real recordings only. Never generate or redraw app screens with AI. See `assets/SCREENS.md` for which clips are safe and which sections to cut.
- **Lifestyle B-roll:** Focal library first (search by description). Higgsfield only for gaps, and only people, places and objects, never app screens.
- **Talking head:** Quinn and Greg are Alinea employees and have consented to AI-generated versions of their likeness and voice. Source footage lives in Focal (search "Quinn", "Greg"). Voice: ElevenLabs. Lip-sync: Runway (or Higgsfield). Test 5 seconds before generating a full script.

## Compliance rules for every render

- **AI cadence:** playlists rebalance **monthly** (first Friday). Never say or show "weekly" for AI updates. A weekly *deposit* on a confirm screen is fine but needs its end-card line.
- **AI role:** AI sets the weights; Alinea is the adviser; no human review. Never write "Alinea oversees", "the team reviews", or "AI picks your stocks for you" outside the approved phrases. Never "Claude trades for you".
- **No performance:** no returns, gains, growth charts with axes, AUM strips or "Past 12 months" charts on screen. Crop or skip those sections of a recording.
- **No real tickers** in generated graphics (blur or use generic placeholders). Real holdings screens from Focal are allowed.
- **$100** is always an example. Never "$100 minimum".
- **Stats:** each stat shows its source on screen while visible (for example "Source: Empower, 2025"). Wording must match `scripts/substantiation.html` exactly.
- **Labels on screen, by second 5, readable, long enough to read:**
  - Alinea employee speaking about Alinea (Quinn, Greg): "Alinea Employee".
  - Any AI-generated or AI-altered video, image or voice (including AI versions of Quinn or Greg, and Higgsfield B-roll): "AI Generated Content".
- **End cards:** copy the right variant from `disclosures/END-CARDS.md`. Do not write your own.
- **Banned words:** "hypothetical", "guaranteed", "risk-free", "set it and forget it", "minimum" next to $100.

## QA before showing a render

- 1080×1920, 30 fps, duration matches the brief.
- Every on-screen word matches the script; no typos; captions never cover a stat or a label.
- Labels present and timed as above; end card is the correct variant and is up at least 1 second.
- App screens show no performance, no notifications, no third-party logos (macOS dock, Gmail, etc.).
- Fonts are the brand fonts; no fallback glyphs (check apostrophes and quotes).
- Audio: music under voice, no clipping; voiceover pronounces Alinea and AI correctly.
- Look at stills from 0s, the 5s mark, each stat, the product beat and the end card before reporting.

## Repo map

- `briefs/` what to make, deliverable by deliverable
- `scripts/` compliance-reviewed scripts and substantiation
- `styles/` style cards per format (from reference ads)
- `prompts/` reusable edit recipes (captions, text behind head, jump cuts, whip pans, screen cards)
- `disclosures/` end-card and label text
- `assets/` notes on Focal footage; raw media is downloaded to `media/` (git-ignored)
- `brand/` fonts, colours, logos
- `setup/` install scripts and the first-run prompt
- `work/`, `renders/`, `media/` git-ignored working folders

## Running in a Claude Code cloud session (Linux)

- `setup/install.sh` detects Linux: no Homebrew, no prompts, CPU-only Whisper, rembg instead of Apple Vision.
- The container is temporary and `renders/` is not in git. Upload every finished render to Focal (library=false) and give the user the link before the session ends.
- One session edits this repo at a time. `git pull` before starting.
- Animated explainers (Motion films) are built in claude.ai, not here.
