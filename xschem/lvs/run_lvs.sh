#!/bin/sh
# Compare the xschem netlist (netlist/tsense_analog.spice, written by scripts/xschem/render.sh) with the layout reference.
cd "$(dirname "$0")" && netgen -batch lvs "../netlist/tsense_analog.spice tsense_analog" "../../mag/analog/ref.spice tsense_analog" \
  /opt/pdk/share/pdk/sky130A/libs.tech/netgen/sky130A_setup.tcl lvs.log > run.log 2>&1
grep "Number of\|Final result\|Property errors" lvs.log
