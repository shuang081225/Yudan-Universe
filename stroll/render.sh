#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p out
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 street.py all > "$work/pixels.raw"
test "$(wc -c < "$work/pixels.raw")" -eq 41472000
input=(-loglevel error -y -f rawvideo -pix_fmt rgb24 -s 320x180 -r 20 -i "$work/pixels.raw")
ffmpeg "${input[@]}" -vf 'scale=1920:1080:flags=neighbor' -pix_fmt yuv420p -c:v libx264 -crf 15 -movflags +faststart out/stroll.mp4
ffmpeg "${input[@]}" -vf 'scale=960:540:flags=neighbor,split[a][b];[a]palettegen=stats_mode=full[p];[b][p]paletteuse=dither=none:diff_mode=rectangle' -loop 0 out/stroll.gif
echo 'Done: stroll/out/'
