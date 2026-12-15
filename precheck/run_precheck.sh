#!/bin/sh
# Run the Tiny Tapeout precheck (download/tt-support-tools) on ../gds/<top>.gds. Python side runs here from precheck/venv
# (gdstk, numpy, klayout module, pyyaml, yowasp-yosys); magic is /opt/eda/bin/magic; the klayout program is bin/klayout,
# a wrapper around the copy in the LibreLane container (needs docker up: colima start).
# Output: precheck/run/precheck.log and run/reports/.
cd "$(dirname "$0")" && P=$PWD && export PATH=$P/bin:$P/venv/bin:/opt/eda/bin:/opt/homebrew/bin:$PATH PDK_ROOT=/opt/pdk/share/pdk PDK=sky130A
TOP=$(sed -n 's/^ *top_module: *"\(.*\)".*/\1/p' ../info.yaml)
rm -rf run && mkdir -p run/gds run/lef
cp ../info.yaml run/ && cp ../gds/$TOP.gds run/gds/ && cp ../lef/$TOP.lef run/lef/ && cp ../src/project.v run/gds/$TOP.v
(cd download/tt-support-tools/precheck && rm -rf reports/* && python precheck.py --gds $P/run/gds/$TOP.gds) > run/precheck.log 2>&1
echo "exit $?" >> run/precheck.log
cp -R download/tt-support-tools/precheck/reports run/reports 2>/dev/null
