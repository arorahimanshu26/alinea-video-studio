#!/usr/bin/env bash
# Checks and installs the command-line tools this repo needs (macOS with Homebrew).
# Prints what is missing first; installs only after you confirm.
set -euo pipefail

need=()
check() { if command -v "$1" >/dev/null 2>&1; then echo "ok      $1 ($($2 2>&1 | head -1))"; else echo "MISSING $1"; need+=("$1"); fi; }

check brew   "brew --version"
check node   "node --version"
check ffmpeg "ffmpeg -version"
check python3 "python3 --version"
check yt-dlp "yt-dlp --version"
check git    "git --version"

if [ ${#need[@]} -gt 0 ]; then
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
python3 -m pip install --user --upgrade openai-whisper rembg

echo; echo "HyperFrames CLI (renders the videos)"
npx --yes hyperframes@latest --version

echo; echo "Caption font (TikTok Sans) into brand/fonts/"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d)"; (cd "$TMP" && npm pack -s @fontsource/tiktok-sans >/dev/null && tar -xzf ./*.tgz)
cp "$TMP"/package/files/tiktok-sans-latin-{400,600,700,800}-normal.woff2 "$ROOT/brand/fonts/" 2>/dev/null || echo "Check $TMP/package/files for the TikTok Sans weights."
echo "Done."
