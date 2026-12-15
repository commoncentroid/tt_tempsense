#!/bin/sh
# Rename the tile's top module everywhere it is written down: scripts/set_top.sh tt_um_<githubuser>_tempsense
# info.yaml is the single source for the layout scripts and the precheck runner; this also updates src/project.v and
# the firmware, and removes the old GDS/LEF. Afterwards rebuild: python3 -I scripts/layout/lay_tile.py, then
# scripts/layout/antenna_tile.sh and precheck/run_precheck.sh.
set -e
cd "$(dirname "$0")/.."
NEW=$1
case "$NEW" in tt_um_*) ;; *) echo "name must start with tt_um_"; exit 1;; esac
echo "$NEW" | grep -Eq '^[a-z0-9_]+$' || { echo "use lowercase letters, digits and _ only"; exit 1; }
OLD=$(sed -n 's/^ *top_module: *"\(.*\)".*/\1/p' info.yaml)
[ "$OLD" = "$NEW" ] && { echo "already $NEW"; exit 0; }
sed -i '' "s/\"$OLD\"/\"$NEW\"/" info.yaml firmware/tempsense_oled.py
sed -i '' "s/module $OLD /module $NEW /" src/project.v
sed -i '' "s/$OLD/$NEW/" scripts/draw_arch.py
rm -f gds/$OLD.gds lef/$OLD.lef
grep -n "$NEW" info.yaml src/project.v firmware/tempsense_oled.py
echo "renamed $OLD -> $NEW; gds/ and lef/ are now empty: rebuild the tile"
