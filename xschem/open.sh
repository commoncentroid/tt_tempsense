#!/bin/sh
# Open the schematics in xschem (needs XQuartz running). Usage: ./open.sh [sheet.sch]   Descend into a block with 'e', back with ctrl-e.
cd "$(dirname "$0")" && exec /opt/eda/bin/xschem --rcfile xschemrc "${1:-tsense_analog.sch}"
