#!/bin/sh
# Netlist (LVS style) the top level and export a picture of every sheet. Usage: render.sh [sheet ...]
OLDPWD=$(cd "$(dirname "$0")" && pwd); cd "$OLDPWD/../../xschem" || exit 1
mkdir -p netlist img
run() { perl -e 'alarm 120; exec @ARGV' /opt/eda/bin/xschem --rcfile xschemrc -x -q "$@"; }
run -n -s --tcl "set lvs_netlist 1" -o netlist tsense_analog.sch > netlist/netlist.log 2>&1
grep -ci "error\|not found\|undefined\|warning" netlist/netlist.log | sed 's/^/netlist log flagged lines: /'
for s in ${*:-chopper ota_sw ota5 ota5c tsense_dummies tsense_fe tsense_sdm tsense_analog}; do
  set -- $(grep "^$s " img/bbox.txt); w=$(( ($4 - $2) )); h=$(( ($5 - $3) ))
  run --tcl "set dark_colorscheme 0" --command "xschem build_colors; xschem print svg img/$s.svg $w $h $2 $3 $4 $5; xschem exit closewindow force" $s.sch > img/$s.log 2>&1
  python3 -I "$OLDPWD/fixsvg.py" img/$s.svg && sips -s format png img/$s.svg --out img/$s.png > /dev/null 2>&1
done
ls img/*.png | wc -l | sed 's/^/pictures: /'
