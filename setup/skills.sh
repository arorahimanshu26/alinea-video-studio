#!/usr/bin/env bash
# Installs the third-party skills this repo uses into .claude/skills/.
# Each skill is copied from its public GitHub repo at the current default branch.
# Review third-party code before running it. Re-run any time to update.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DEST="$ROOT/.claude/skills"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$DEST"

clone() { git clone -q --depth 1 "https://github.com/$1" "$TMP/$2"; }

echo "HyperFrames skills (heygen-com/hyperframes, Apache 2.0)"
clone heygen-com/hyperframes hyperframes
for s in hyperframes hyperframes-cli hyperframes-registry media-use reverse-any-video style-sampling; do
  rm -rf "$DEST/$s"; cp -R "$TMP/hyperframes/skills/$s" "$DEST/$s"
done
for s in motion-doctrine cut-the-curve seam-craft captions-overlay oversized-cursor; do
  rm -rf "$DEST/$s"; cp -R "$TMP/hyperframes/.claude/skills/$s" "$DEST/$s"
done

echo "copy-video-style (jasonc00person/claude-copy-style, MIT)"
clone jasonc00person/claude-copy-style copystyle
rm -rf "$DEST/copy-video-style"; cp -R "$TMP/copystyle/.claude/skills/copy-video-style" "$DEST/copy-video-style"

echo "frontend-design, theme-factory (anthropics/skills)"
clone anthropics/skills anthropic
for s in frontend-design theme-factory; do
  rm -rf "$DEST/$s"; cp -R "$TMP/anthropic/skills/$s" "$DEST/$s"
done

echo "Reference-only skills go to reference/ (not loaded as skills)"
REF="$ROOT/reference"; mkdir -p "$REF"
clone remotion-dev/skills remotion; rm -rf "$REF/remotion-skills"; cp -R "$TMP/remotion/skills" "$REF/remotion-skills"
clone deenukhan/animation-styles animstyles; rm -rf "$REF/animation-styles"; cp -R "$TMP/animstyles" "$REF/animation-styles"; rm -rf "$REF/animation-styles/.git"
clone BubbleBrainBB/BB-Video bbvideo; rm -rf "$REF/bb-video"; cp -R "$TMP/bbvideo/skills/bb-video" "$REF/bb-video"
clone bangtutorial/bang-motion bang; rm -rf "$REF/bang-motion"; cp -R "$TMP/bang" "$REF/bang-motion"; rm -rf "$REF/bang-motion/.git"

echo "Done. Skills in .claude/skills:"; ls "$DEST"
