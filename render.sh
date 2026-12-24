#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "$0")" && pwd)"
out="$root/out"
mkdir -p "$out"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
cd "$work"
cp "$root"/src/* .
export LC_ALL=C.UTF-8
gif() {
  ffmpeg -v error -y -f rawvideo -pix_fmt "$1" -s "$2" -r "$3" -i - -filter_complex "$4,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=none" -loop 0 "$out/$5.gif"
}
idle() {
  convert "$root/assets/front.png" -depth 8 rgba:src
  node idle.js | gif rgba 784x784 25 'scale=392:392:flags=area' idle
}
fan() {
  bash words.sh
  node meme.js | gif rgb24 320x320 20 null fan
}
meal() {
  node film.js | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 168x168 -r 30 -i - -vf "scale=1344:1344:flags=neighbor,format=yuv444p,zoompan=z='1+0.245*(1-cos(PI*clip((on-116)/46,0,1)))':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)*0.87':d=1:s=1008x1008:fps=30,format=yuv420p" -c:v libx264 -threads 5 -crf 14 -movflags +faststart "$out/meal.mp4"
}
snow() {
  convert "$root/assets/street.png" -depth 8 rgb:street.rgb
  node actor.js > actor.rgb
node scene.js | ffmpeg -v error -y -f rawvideo -s 640x360 -r 25 -pix_fmt rgb24 -i - -i "$root/assets/wind.wav" -vf "scale=1280:720:flags=neighbor,ass=words.ass,fade=in:d=0.45,fade=out:st=9.35:d=0.65" -af "volume=28dB,afade=in:d=0.55,afade=out:st=9:d=1" -c:v libx264 -preset veryfast -crf 15 -threads 5 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "$out/snow.mp4"
}
settled() {
  convert "$root/assets/street.png" -depth 8 rgb:street.rgb
  convert "$root/assets/duo.png" -depth 8 rgba:twins
  for label in rent paid; do
    convert "$root/assets/$label.png" -depth 8 gray:"$label.raw"
  done
  node settled.js > dark.rgb
  ffmpeg -v error -y -f rawvideo -s 960x540 -r 25 -pix_fmt rgb24 -i dark.rgb -i "$root/assets/wind.wav" \
    -vf 'scale=1920:1080:flags=neighbor,fade=in:d=0.25,fade=out:st=10.87:d=0.33' \
    -af 'volume=27dB,atempo=0.88,afade=in:d=0.5,afade=out:st=10.55:d=0.65' \
    -t 11.2 -c:v libx264 -threads 6 -preset veryfast -crf 15 -pix_fmt yuv420p \
    -c:a aac -b:a 160k -movflags +faststart "$out/settled.mp4"
}
douli() {
  convert "$root/assets/douli.png" -depth 8 rgba:hat.src
  node breathe.js > hats.rgba
  node hills.js > hills.rgb
  ffmpeg -v error -y -f rawvideo -s 816x864 -pix_fmt rgba -r 30 -i hats.rgba \
    -filter_complex 'fps=20,scale=340:360:flags=area,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=none' \
    -loop 0 "$out/douli.gif"
  ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 136x144 -r 30 -i hills.rgb \
    -f rawvideo -s 816x864 -pix_fmt rgba -r 30 -i hats.rgba \
    -filter_complex '[0:v]scale=816:864:flags=neighbor,format=rgba[bg];[bg][1:v]overlay=format=rgb,format=yuv420p' \
    -c:v libx264 -crf 14 -threads 4 -movflags +faststart three.mp4
  ffmpeg -v error -y -stream_loop 2 -i three.mp4 -c copy -movflags +faststart "$out/douli.mp4"
}
dream() {
  convert "$root/assets/dream.png" -trim +repage -resize '460x460!' -depth 8 rgba:nap.src
  node dream.js > data.rgb
  ffmpeg -v error -y -f rawvideo -s 640x360 -pix_fmt rgb24 -r 30 -i data.rgb \
    -vf 'scale=1920:1080:flags=neighbor,format=yuv420p' -c:v libx264 -threads 6 \
    -preset fast -crf 15 -movflags +faststart "$out/dream.mp4"
  ffmpeg -v error -y -f rawvideo -s 640x360 -pix_fmt rgb24 -r 30 -i data.rgb \
    -filter_complex 'fps=15,scale=480:270:flags=area,split[a][b];[a]palettegen=max_colors=192[p];[b][p]paletteuse=dither=none' \
    -loop 0 -final_delay 7 "$out/dream.gif"
}
case "${1:-all}" in
  all) idle; fan; meal; snow; settled; douli; dream ;;
  idle|fan|meal|snow|settled|douli|dream) "$1" ;;
  *) echo "Usage: bash render.sh [all|idle|fan|meal|snow|settled|douli|dream]" >&2; exit 2 ;;
esac
