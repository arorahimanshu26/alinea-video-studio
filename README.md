# Alinea Video Studio

Claude Code workspace for Alinea's paid-social video production: Deepstash, talking head, and animated explainers, rendered in code with HyperFrames and checked against Alinea's compliance rules.

## One-time setup (Mac)

1. Install Claude Code: https://claude.com/product/claude-code
2. Clone this repo and open it:
   ```
   git clone <this repo> alinea-video-studio
   cd alinea-video-studio
   claude
   ```
3. Paste the prompt in `setup/FIRST_RUN_PROMPT.md`. Claude will check and install the tools (`setup/install.sh`) and the third-party skills (`setup/skills.sh`), asking before it runs anything.
4. Connect the MCP servers you use in claude.ai (Focal, ElevenLabs, Runway, Higgsfield) in Claude Code too: `claude mcp list` shows what is connected. Logged in with your claude.ai account, your claude.ai connectors are available in Claude Code.

## Tools

| Tool | Used for |
|---|---|
| HyperFrames (`npx hyperframes`, Apache 2.0) | Builds and renders every video from HTML |
| FFmpeg | Cuts, grades, audio, encoding |
| Whisper (word-level timestamps) | Caption timing and jump cuts |
| Apple Vision person segmentation (Mac) or `rembg` | Cut-outs for text behind the person |
| yt-dlp | Downloading reference reels |
| Node 20+, Python 3.11+ | Runtime |

Remotion would also work, but it needs a paid company licence above 3 people; HyperFrames does not.

## Skills

Installed into `.claude/skills/` by `setup/skills.sh`:

| Skill | Source | Used for |
|---|---|---|
| alinea-video-pipeline | this repo | The end-to-end workflow and QA |
| hyperframes (+ CLI, registry) | heygen-com/hyperframes | Building and rendering |
| copy-video-style | jasonc00person/claude-copy-style | Turning a reference ad into a style card |
| frontend-design, theme-factory | anthropics/skills | Design pass: type, colour, layout |
| remotion skills | remotion-dev/skills | Reference only (captions, best practices) |
| animation-styles, bb-video, bang-motion | deenukhan / BubbleBrainBB / bangtutorial | Reference for drawn and kinetic styles |

Compliance review uses Alinea's **Side-Kick** skill from the shared claude.ai skills. It is internal and is not copied into this repo.

## Day-to-day

Open the repo in Claude Code and say, for example:

> Build deliverable DS-A1-A from briefs/round-1-data-angle-test.md. Storyboard first.

Rules and the workflow are in `CLAUDE.md`, which Claude reads automatically.
