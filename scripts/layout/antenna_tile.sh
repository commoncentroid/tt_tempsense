#!/bin/sh
# Antenna check (magic) on the final tile GDS. Prints the violations and a count. Work files go to a temp folder.
R=$(cd "$(dirname "$0")/../.." && pwd)
TOP=$(sed -n 's/^ *top_module: *"\(.*\)".*/\1/p' "$R/info.yaml")
G=$R/gds/$TOP.gds
D=$(mktemp -d) && cd $D && cat > a.tcl <<EOT
crashbackups stop
drc off
snap internal
gds read $G
load $TOP
select top cell
expand
extract do local
extract no all
extract all
antennacheck debug
antennacheck
quit -noprompt
EOT
perl -e 'alarm 900; exec @ARGV' /opt/eda/bin/magic -dnull -noconsole -rcfile /opt/pdk/share/pdk/sky130A/libs.tech/magic/sky130A.magicrc a.tcl > ant.log 2>&1 < /dev/null
grep -i -A3 "violation" ant.log | cut -c1-160; echo "ANTENNA VIOLATIONS $(grep -i -c 'antenna violation' ant.log)"; rm -rf $D
