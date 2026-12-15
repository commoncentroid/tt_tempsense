###############################################################################
# Created by write_sdc
###############################################################################
current_design tsense_digital
###############################################################################
# Timing Constraints
###############################################################################
create_clock -name clk -period 100.0000 [get_ports {clk}]
set_clock_transition 0.1500 [get_clocks {clk}]
set_clock_uncertainty 0.2500 clk
set_propagated_clock [get_clocks {clk}]
set_input_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {comp}]
set_input_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {rst_n}]
set_input_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {test_en}]
set_input_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {ui_in[0]}]
set_input_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {ui_in[1]}]
set_input_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {ui_in[2]}]
set_input_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {ui_in[3]}]
set_input_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {ui_in[4]}]
set_input_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {ui_in[5]}]
set_input_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {ui_in[6]}]
set_input_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {ui_in[7]}]
set_output_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {bs}]
set_output_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {chop}]
set_output_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {seg[0]}]
set_output_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {seg[1]}]
set_output_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {seg[2]}]
set_output_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {seg[3]}]
set_output_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {seg[4]}]
set_output_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {seg[5]}]
set_output_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {seg[6]}]
set_output_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {seg[7]}]
set_output_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {uio[0]}]
set_output_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {uio[1]}]
set_output_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {uio[2]}]
set_output_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {uio[3]}]
set_output_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {uio[4]}]
set_output_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {uio[5]}]
set_output_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {uio[6]}]
set_output_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {uio[7]}]
set_output_delay 20.0000 -clock [get_clocks {clk}] -add_delay [get_ports {valid}]
###############################################################################
# Environment
###############################################################################
set_load -pin_load 0.0334 [get_ports {bs}]
set_load -pin_load 0.0334 [get_ports {chop}]
set_load -pin_load 0.0334 [get_ports {valid}]
set_load -pin_load 0.0334 [get_ports {seg[7]}]
set_load -pin_load 0.0334 [get_ports {seg[6]}]
set_load -pin_load 0.0334 [get_ports {seg[5]}]
set_load -pin_load 0.0334 [get_ports {seg[4]}]
set_load -pin_load 0.0334 [get_ports {seg[3]}]
set_load -pin_load 0.0334 [get_ports {seg[2]}]
set_load -pin_load 0.0334 [get_ports {seg[1]}]
set_load -pin_load 0.0334 [get_ports {seg[0]}]
set_load -pin_load 0.0334 [get_ports {uio[7]}]
set_load -pin_load 0.0334 [get_ports {uio[6]}]
set_load -pin_load 0.0334 [get_ports {uio[5]}]
set_load -pin_load 0.0334 [get_ports {uio[4]}]
set_load -pin_load 0.0334 [get_ports {uio[3]}]
set_load -pin_load 0.0334 [get_ports {uio[2]}]
set_load -pin_load 0.0334 [get_ports {uio[1]}]
set_load -pin_load 0.0334 [get_ports {uio[0]}]
set_driving_cell -lib_cell sky130_fd_sc_hd__inv_2 -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {clk}]
set_driving_cell -lib_cell sky130_fd_sc_hd__inv_2 -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {comp}]
set_driving_cell -lib_cell sky130_fd_sc_hd__inv_2 -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {rst_n}]
set_driving_cell -lib_cell sky130_fd_sc_hd__inv_2 -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {test_en}]
set_driving_cell -lib_cell sky130_fd_sc_hd__inv_2 -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {ui_in[7]}]
set_driving_cell -lib_cell sky130_fd_sc_hd__inv_2 -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {ui_in[6]}]
set_driving_cell -lib_cell sky130_fd_sc_hd__inv_2 -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {ui_in[5]}]
set_driving_cell -lib_cell sky130_fd_sc_hd__inv_2 -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {ui_in[4]}]
set_driving_cell -lib_cell sky130_fd_sc_hd__inv_2 -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {ui_in[3]}]
set_driving_cell -lib_cell sky130_fd_sc_hd__inv_2 -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {ui_in[2]}]
set_driving_cell -lib_cell sky130_fd_sc_hd__inv_2 -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {ui_in[1]}]
set_driving_cell -lib_cell sky130_fd_sc_hd__inv_2 -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {ui_in[0]}]
set_timing_derate -early 0.9500
set_timing_derate -late 1.0500
###############################################################################
# Design Rules
###############################################################################
set_max_transition 0.7500 [current_design]
set_max_capacitance 0.2000 [current_design]
set_max_fanout 10.0000 [current_design]
