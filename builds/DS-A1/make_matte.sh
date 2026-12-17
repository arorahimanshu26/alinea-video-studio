#!/bin/bash
# usage: make_matte.sh <in.mp4 (1080x1920 30fps)> <start_s> <dur_s> <out.webm>
set -e
IN=$1; SS=$2; DUR=$3; OUT=$4
T=$(mktemp -d ${TMPDIR:-/tmp}/matte.XXXX)
ffmpeg -v error -ss $SS -t $DUR -i "$IN" -vf "scale=540:960" "$T/f_%04d.png"
mkdir -p "$T/m"
/home/user/venv/bin/rembg p -m u2net_human_seg -om "$T" "$T/m" >/dev/null 2>&1 || /home/user/venv/bin/rembg p -m u2net_human_seg -om "$T" "$T/m"
# rebuild RGBA at full res: colour from source, alpha from mask
ffmpeg -v error -y -ss $SS -t $DUR -i "$IN" -framerate 30 -i "$T/m/f_%04d.png" \
  -filter_complex "[1:v]scale=1080:1920,format=gray,gblur=sigma=1.5[a];[0:v]format=rgba[c];[c][a]alphamerge,format=yuva420p" \
  -c:v libvpx-vp9 -pix_fmt yuva420p -b:v 3M -auto-alt-ref 0 -r 30 "$OUT"
rm -rf "$T"
