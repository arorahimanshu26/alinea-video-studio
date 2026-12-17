# First-run prompt

Paste this into Claude Code the first time you open the repo:

> Read CLAUDE.md and README.md. Then set this repo up for video editing:
> 1. Explain what setup/install.sh and setup/skills.sh will install and why, and ask me before running each.
> 2. Run them, then check each tool runs: ffmpeg, node, python3, whisper (word-level timestamps), yt-dlp, npx hyperframes. On this Mac, test Apple Vision person segmentation on one frame; if it fails, use rembg.
> 3. Check the MCP connections I need: Focal, ElevenLabs, Runway, Higgsfield. List any that are missing.
> 4. Make a 3-second test render: the Alinea mark on ink #0B0B0B with "Alinea Video Studio" in Instrument Sans, 1080x1920, to renders/setup-test.mp4.
> 5. Tell me what works and what doesn't.

Then start round 1 with:

> Read briefs/round-1-data-angle-test.md. Start with step 0 (style cards), then deliverable DS-A1-A. Storyboard first.
