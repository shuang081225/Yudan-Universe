#!/bin/sh
set -eu
cd "$(dirname "$0")"
cut_pose() {
  convert poses.png -crop "768x512+$2+$3" +repage -alpha set -fuzz 13% -fill none -draw "alpha 0,0 floodfill" -trim +repage -bordercolor none -border 8 -strip "$1.png"
}
cut_pose sit 0 0
cut_pose sneak 768 0
cut_pose jump 0 512
cut_pose glance 768 512
# Clear enclosed background between limbs and under the curled tail.
mogrify -fuzz 13% -fill none -draw 'alpha 362,384 floodfill' sit.png
mogrify -fuzz 13% -fill none -draw 'alpha 197,381 floodfill alpha 75,232 floodfill' sneak.png
mogrify -fuzz 13% -fill none -draw 'alpha 247,403 floodfill' glance.png
