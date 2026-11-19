#!/bin/sh
# Renders every NN-*.html to png/NN-*.png at 3x (390x844 phone, 834x1194 tablet) with headless Chrome.
# DESIGN MOCKUPS, not product screenshots.
set -e
cd "$(dirname "$0")"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
mkdir -p png
for f in [0-9][0-9]-*.html; do
  n="${f%.html}"
  size="390,844"; [ "$n" = "22-tablet-home" ] && size="834,1194"
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=3 \
    --window-size="$size" --screenshot="$PWD/png/$n.png" "file://$PWD/$f" >/dev/null 2>&1
done
ls png | wc -l
