module tt_um_commoncentroid_tempsense (clk, ena, rst_n, ui_in, uio_in, uio_out, uo_out, VDPWR, VGND);
  input clk, ena, rst_n; input [7:0] ui_in; input [7:0] uio_in; output [7:0] uio_out; output [7:0] uo_out;
  inout VDPWR, VGND;
  wire bs, chop, comp, valid;
  tsense_digital tsense_digital_0 (.clk(clk), .rst_n(rst_n), .comp(comp), .ui_in(ui_in), .test_en(uio_in[3]), .bs(bs), .chop(chop), .seg(uo_out),
    .uio(uio_out), .valid(valid), .VDPWR(VDPWR), .VGND(VGND));
  tsense_analog tsense_analog_0 (.vdd(VDPWR), .vss(VGND), .chop(chop), .bs(bs), .comp(comp));
endmodule
