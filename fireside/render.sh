#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p out
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
g++ -std=c++17 -O3 -shared -fPIC fine.cpp -o raster.so
python3 night.py render > "$work/pixels.raw"
test "$(wc -c < "$work/pixels.raw")" -eq 62208000
input=(-loglevel error -y -f rawvideo -pix_fmt rgb24 -s 360x240 -r 20 -i "$work/pixels.raw")
ffmpeg "${input[@]}" -vf 'scale=1440:960:flags=neighbor' -pix_fmt yuv420p -c:v libx264 -crf 14 -movflags +faststart out/fireside.mp4
ffmpeg "${input[@]}" -vf 'scale=720:480:flags=neighbor,split[a][b];[a]palettegen=stats_mode=full[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle' -loop 0 out/fireside.gif
echo 'Done: fireside/out/'
