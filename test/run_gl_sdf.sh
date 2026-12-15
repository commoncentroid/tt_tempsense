#!/bin/sh
# SDF-annotated gate-level runs of test/tb_gl.v at three timing corners (run test/run_gl.py first: it writes gl/rtl_ref.v).
# Full display sequence, about 18 M clocks each; logs in gl/sdf_full_<corner>.log. No setup/hold checks (iverilog).
cd "$(dirname "$0")" && PV=/opt/pdk/share/pdk/sky130A/libs.ref/sky130_fd_sc_hd/verilog
for c in max_ss_100C_1v60 nom_tt_025C_1v80 min_ff_n40C_1v95; do
  S=$(ls $PWD/../digital/final/sdf/$c/*.sdf)
  sed "s|^  initial begin\$|  initial \$sdf_annotate(\"$S\", dut);\n  initial begin|" tb_gl.v > gl/tb_sdf_$c.v
  /opt/eda/bin/iverilog -g2012 -gspecify -ginterconnect -Ttyp -o gl/sdf_$c.vvp gl/tb_sdf_$c.v gl/rtl_ref.v ../digital/final/nl/tsense_digital.nl.v $PV/primitives.v $PV/sky130_fd_sc_hd.v || exit 1
  (/opt/eda/bin/vvp -n gl/sdf_$c.vvp +mu=0.4867 +trim=6 +tenths=1 2>&1 | grep -E "^(SEQ|EARLY|TIMEOUT)|Could not|ERROR" > gl/sdf_full_$c.log) &
done
wait
for c in max_ss_100C_1v60 nom_tt_025C_1v80 min_ff_n40C_1v95; do echo "$c: $(tail -1 gl/sdf_full_$c.log)"; done
