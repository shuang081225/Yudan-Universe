set -eu
for n in 1 2 3;do
case $n in 1) txt=饭;;2) txt=饭饭;;3) txt=饭饭！;;esac
for sz in $(seq 55 83);do
convert -background none -font '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc' -pointsize $sz -stroke '#321e2f' -strokewidth 10 -fill '#321e2f' -size 320x160 xc:none -gravity center -annotate +0+0 "$txt" -stroke '#fffcdd' -strokewidth 4 -annotate +0+0 "$txt" -stroke none -fill '#e5472a' -annotate +0+0 "$txt" -trim +repage -gravity center -extent 300x100 -depth 8 rgba:word${n}_${sz}.rgba || exit
done;done
