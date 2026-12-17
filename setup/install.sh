#!/usr/bin/env bash
# Checks and installs the command-line tools this repo needs.
# macOS: Homebrew. Linux (incl. Claude Code cloud sessions): apt/pip, no prompts, CPU-only Whisper.
# Prints what is missing first; on macOS installs only after you confirm.
set -euo pipefail

OS="$(uname -s)"
need=()
check() { if command -v "$1" >/dev/null 2>&1; then echo "ok      $1 ($($2 2>&1 | head -1))"; else echo "MISSING $1"; need+=("$1"); fi; }

[ "$OS" = "Darwin" ] && check brew "brew --version"
check node   "node --version"
check ffmpeg "ffmpeg -version"
check python3 "python3 --version"
check yt-dlp "yt-dlp --version"
check git    "git --version"

if [ "$OS" != "Darwin" ]; then
  for t in "${need[@]}"; do
    case "$t" in
      yt-dlp) python3 -m pip install --break-system-packages -q yt-dlp || true;;
      *) (sudo apt-get install -y "$t" 2>/dev/null || apt-get install -y "$t") || echo "Install $t manually";;
    esac
  done
elif [ ${#need[@]} -gt 0 ]; then
  echo; echo "Missing: ${need[*]}"
  read -r -p "Install them with Homebrew now? [y/N] " a
  if [[ "$a" =~ ^[Yy]$ ]]; then
    for t in "${need[@]}"; do
      case "$t" in
        brew) echo "Install Homebrew from https://brew.sh first, then re-run."; exit 1;;
        python3) brew install python@3.12;;
        *) brew install "$t";;
      esac
    done
  fi
fi

echo; echo "Python packages (Whisper with word timestamps; rembg as a non-Mac cut-out fallback)"
if [ "$OS" = "Darwin" ]; then
  python3 -m pip install --user --upgrade openai-whisper rembg
else
  # CPU-only PyTorch first, so Whisper does not pull multi-GB CUDA libraries. Apple Vision cut-outs are Mac-only; rembg replaces them here.
  python3 -m pip install --break-system-packages -q torch --index-url https://download.pytorch.org/whl/cpu
  python3 -m pip install --break-system-packages -q openai-whisper "rembg[cpu]"
fi

echo; echo "HyperFrames CLI (renders the videos)"
npx --yes hyperframes@latest --version

echo; echo "Caption font (TikTok Sans) into brand/fonts/"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d)"; (cd "$TMP" && npm pack -s @fontsource/tiktok-sans >/dev/null && tar -xzf ./*.tgz)
cp "$TMP"/package/files/tiktok-sans-latin-{400,600,700,800}-normal.woff2 "$ROOT/brand/fonts/" 2>/dev/null || echo "Check $TMP/package/files for the TikTok Sans weights."
echo "Done."
