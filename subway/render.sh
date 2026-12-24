#!/usr/bin/env bash
set -euo pipefail
dir=$(cd "$(dirname "$0")" && pwd)
if [[ $# != 1 || ! -f "$1" ]]; then
  echo 'Usage: bash subway/render.sh MUSIC_FILE' >&2
  exit 1
fi
duration=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1")
ffmpeg -nostdin -v error -n -stream_loop -1 -i "$dir/subway.mp4" -i "$1" \
  -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -t "$duration" \
  -map_metadata -1 -movflags +faststart "$dir/soundtrack.mp4"
