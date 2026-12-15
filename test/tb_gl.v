// Gate-level testbench: the hardened netlist (digital/final/nl) against the RTL, same stimulus, pins only.
// The behavioural modulator is closed around the gate-level macro; the RTL copy sees the same comp input and all
// outputs are compared on every clock. The 7-segment sequence and the serial frames are decoded from the gate pins.
// vvp gl.vvp +mu=0.4867 +trim=0 +tenths=1
`timescale 1ns/1ps
module tb;
  reg clk = 0, rst_n = 0;
  reg [7:0] ui_in;
  wire bs, chop, valid; wire [7:0] seg, uio;
  wire bs_r, chop_r, valid_r; wire [7:0] seg_r, uio_r;
  reg comp = 0;
  reg test_en = 0; initial begin #60; forever #3_000_000 test_en = ~test_en; end   // test outputs on and off, 10 ns after a clock edge
  real mu, integ = 0.0;
  integer trim, tenths;

  tsense_digital     dut (.clk(clk), .rst_n(rst_n), .comp(comp), .ui_in(ui_in), .test_en(test_en), .bs(bs), .chop(chop), .seg(seg), .uio(uio), .valid(valid));
  tsense_digital_rtl rtl (.clk(clk), .rst_n(rst_n), .comp(comp), .ui_in(ui_in), .test_en(test_en), .bs(bs_r), .chop(chop_r), .seg(seg_r), .uio(uio_r), .valid(valid_r));
  always #50 clk = ~clk;

  always @(negedge clk) if (rst_n) begin
    integ = integ + (mu - (bs ? 1.0 : 0.0)) / 8.0;
    comp  = (integ >= 0.0);
  end

  // RTL against gates, every clock, just before the rising edge
  integer mism = 0, xs = 0, ncmp = 0;
  wire [18:0] og = {bs, chop, valid, seg, uio}, orr = {bs_r, chop_r, valid_r, seg_r, uio_r};
  always @(posedge clk) if (rst_n) begin
    ncmp = ncmp + 1;
    if (^og === 1'bx) xs = xs + 1;
    if (og !== orr) begin mism = mism + 1; if (mism <= 5) $display("MISMATCH t=%0t gate %b rtl %b", $time, og, orr); end
  end

  function [7:0] dec(input [6:0] s);
    case (s)
      7'h3F: dec = "0"; 7'h06: dec = "1"; 7'h5B: dec = "2"; 7'h4F: dec = "3"; 7'h66: dec = "4";
      7'h6D: dec = "5"; 7'h7D: dec = "6"; 7'h07: dec = "7"; 7'h7F: dec = "8"; 7'h6F: dec = "9";
      7'h40: dec = "-"; default: dec = "?";
    endcase
  endfunction

  wire rx = uio[4];
  reg [7:0] rb; reg [31:0] fr; integer nb = 0, frames = 0, bad = 0, i;
  reg signed [21:0] ser_t = 0; reg signed [5:0] ser_trim = 0;
  initial forever begin
    @(negedge rx);
    #(102400 / 2);
    if (rx !== 1'b0) bad = bad + 1;
    for (i = 0; i < 8; i = i + 1) begin #102400; rb[i] = rx; end
    #102400; if (rx !== 1'b1) bad = bad + 1;
    if (rb[7]) begin nb = 1; fr = {24'd0, rb}; end
    else if (nb > 0) begin fr = {fr[23:0], rb}; nb = nb + 1; end
    if (nb == 4) begin
      ser_t = {fr[30:24], fr[22:16], fr[14:8], fr[6]}; ser_trim = fr[5:0]; frames = frames + 1; nb = 0;
    end
  end

  // glitch monitor on the two outputs that drive the analog switches: any two changes less than 90 ns apart
  // (bs can only change every 8 clocks, chop every 2^15 clocks)
  integer glitch = 0; realtime tb_bs = 0, tb_ch = 0;
  always @(bs)   begin if (rst_n && $realtime - tb_bs < 90.0) begin glitch = glitch + 1; if (glitch <= 5) $display("GLITCH bs t=%0t", $time); end tb_bs = $realtime; end
  always @(chop) begin if (rst_n && $realtime - tb_ch < 90.0) begin glitch = glitch + 1; if (glitch <= 5) $display("GLITCH chop t=%0t", $time); end tb_ch = $realtime; end
  reg early = 0;
  always @(posedge clk) if (!early && frames == 3) begin early = 1;
    $display("EARLY after 3 conversions: SER %0d MISMATCH %0d XS %0d GLITCH %0d BAD %0d CLOCKS %0d", $signed(ser_t), mism, xs, glitch, bad, ncmp); $fflush; end

  // display: digits are lit for 3/4 of a slot (2^22 clocks); a dark gap longer than 0.6 slot separates sequences
  localparam integer GAP = 2516582;
  reg [8*16-1:0] str; integer n = 0, dark = 0; reg armed = 0; reg [7:0] seg_d = 0;
  always @(posedge clk) begin
    dark = (seg == 0) ? dark + 1 : 0;
    if (dark == GAP) begin
      if (armed && n > 0) begin
        $display("SEQ %0s SER %0d TRIM %0d FRAMES %0d BAD %0d VALID %0d MISMATCH %0d XS %0d CLOCKS %0d GLITCH %0d", str, $signed(ser_t), $signed(ser_trim), frames, bad, uio[0], mism, xs, ncmp, glitch);
        $finish;
      end
      if (frames >= 2) armed = 1;
    end
    if (seg != 0 && seg_d == 0 && armed) begin
      str = {str[8*15-1:0], dec(seg[6:0])}; n = n + 1;
      if (seg[7]) begin str = {str[8*15-1:0], "."}; n = n + 1; end
    end
    seg_d <= seg;
  end

  initial if ($test$plusargs("probe")) begin #50_000_000 $display("PROBE clocks %0d mismatch %0d xs %0d", ncmp, mism, xs); $finish; end
  initial begin
    if (!$value$plusargs("mu=%f", mu)) mu = 0.5;
    if (!$value$plusargs("trim=%d", trim)) trim = 0;
    if (!$value$plusargs("tenths=%d", tenths)) tenths = 1;
    ui_in = {trim[5:0], 1'b0, tenths[0]};
    str = 0;
    #1000 rst_n = 1;
    #8_000_000_000 $display("TIMEOUT MISMATCH %0d XS %0d FRAMES %0d", mism, xs, frames); $finish;
  end
endmodule
