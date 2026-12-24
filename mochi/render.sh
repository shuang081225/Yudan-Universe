#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p out
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 mochi.py all > "$work/pixels.raw"
test "$(wc -c < "$work/pixels.raw")" -eq 15206400
input=(-loglevel error -y -f rawvideo -pix_fmt rgb24 -s 180x176 -r 20 -i "$work/pixels.raw")
ffmpeg "${input[@]}" -vf 'scale=1080:1056:flags=neighbor' -pix_fmt yuv420p -c:v libx264 -crf 15 -movflags +faststart out/mochi.mp4
ffmpeg "${input[@]}" -vf 'scale=720:704:flags=neighbor,split[a][b];[a]palettegen=stats_mode=full[p];[b][p]paletteuse=dither=none:diff_mode=rectangle' -loop 0 out/mochi.gif
echo 'Done: mochi/out/'
