#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cc -std=c11 -O3 "$here/waddle.c" -lm -o "$work/waddle"
convert "$here/lane.png" -depth 8 "rgb:$work/lane"
convert "$here/kid.png" -depth 8 "rgba:$work/kid"
(cd "$work" && ./waddle) | ffmpeg -v error -y -f rawvideo -s 640x360 -pix_fmt rgb24 -r 30 -i - -vf scale=1280:720:flags=neighbor -pix_fmt yuv420p -c:v libx264 -threads 6 -preset slow -crf 25 -maxrate 2300k -bufsize 4300k -movflags faststart "$here/rain.mp4"
if [[ -n ${1:-} ]]; then
  ffmpeg -v error -y -stream_loop -1 -i "$here/rain.mp4" -i "$1" -map 0:v -map 1:a:0 -c:v copy -c:a aac -b:a 192k -shortest -movflags faststart "$here/local.mp4"
fi
