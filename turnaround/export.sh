#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tool=convert
if command -v magick >/dev/null; then tool=magick; fi
"$tool" yudan.xpm -strip PNG8:sheet.png
names=(front left back)
for i in 0 1 2; do
  "$tool" sheet.png -crop "96x112+$((96*i))+0" +repage -strip "PNG8:${names[i]}.png"
done
"$tool" sheet.png -sample 500% -strip PNG8:preview.png
