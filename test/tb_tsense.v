// Testbench: behavioral sigma-delta modulator (integrator + comparator) around tsense_digital.
// vvp sim +mu=0.48670 +trim=0 +tenths=1  -> prints the decoded 7-seg sequence after 2 conversions
`timescale 1ns/1ps
module tb;
  reg clk = 0, rst_n = 0;
  reg [7:0] ui_in;
  wire bs; wire [7:0] seg, uio; wire valid;
  reg comp = 0;
  // test enable: toggled slowly; uio[1], uio[2] must follow bs, comp when it is 1 and be 0 when it is 0
  reg test_en = 0; integer tbad = 0, ton = 0;
  always #3_000_000 test_en = ~test_en;
  always @(negedge clk) #25 if (rst_n) begin   // away from both clock edges
    if (uio[2:1] !== (test_en ? {comp, bs} : 2'b00) || uio[3] !== 1'b0 || uio[7:5] !== 3'b000) tbad = tbad + 1;
    if (test_en && bs) ton = ton + 1;
  end
  real mu, integ = 0.0;
  integer trim, tenths, convs = 0, k;
  reg armed = 0;   // set at the gap before a sequence, once 2 conversions are done
  reg [8*16-1:0] str; integer n = 0;

  tsense_digital #(.DISP_SHIFT(4)) dut (.clk(clk), .rst_n(rst_n), .comp(comp), .ui_in(ui_in), .test_en(test_en),
                                        .bs(bs), .chop(), .seg(seg), .uio(uio), .valid(valid));
  always #50 clk = ~clk;                       // 10 MHz

  // analog model (continuous-time integrator): bs=0 adds I_PTAT, bs=1 removes I_CTAT; in units of
  // (I_PTAT + I_CTAT) x one sample period that is (mu - bs) per sample = 8 clocks
  always @(negedge clk) if (rst_n) begin
    integ = integ + (mu - (bs ? 1.0 : 0.0)) / 8.0;
    comp  = (integ >= 0.0);
  end

  function [7:0] dec(input [6:0] s);
    case (s)
      7'h3F: dec = "0"; 7'h06: dec = "1"; 7'h5B: dec = "2"; 7'h4F: dec = "3"; 7'h66: dec = "4";
      7'h6D: dec = "5"; 7'h7D: dec = "6"; 7'h07: dec = "7"; 7'h7F: dec = "8"; 7'h6F: dec = "9";
      7'h40: dec = "-"; default: dec = "?";
    endcase
  endfunction

  // serial receiver: 8N1 at clk/1024, sampled mid-bit, frames of 4 bytes (first has bit 7 set)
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

  reg [7:0] seg_d = 0;
  always @(posedge clk) begin
    if (dut.t10_new) convs = convs + 1;
    if (dut.slot == 5 && convs >= 2 && n == 0) armed = 1;
    if (seg != 0 && seg_d == 0 && armed) begin   // rising edge of a lit digit
      str = {str[8*15-1:0], dec(seg[6:0])}; n = n + 1;
      if (seg[7]) begin str = {str[8*15-1:0], "."}; n = n + 1; end
    end
    if (dut.slot == 5 && dut.tick == 1 && n > 0) begin
      $display("SEQ %0s SER %0d TRIM %0d FRAMES %0d BAD %0d VALID %0d TBAD %0d TON %0d", str, $signed(ser_t), $signed(ser_trim), frames, bad, uio[0], tbad, ton);
      $finish;
    end
    seg_d <= seg;
  end

  initial begin
    if (!$value$plusargs("mu=%f", mu)) mu = 0.5;
    if (!$value$plusargs("trim=%d", trim)) trim = 0;
    if (!$value$plusargs("tenths=%d", tenths)) tenths = 1;
    ui_in = {trim[5:0], 1'b0, tenths[0]};
    str = 0;
    #1000 rst_n = 1;
    #400_000_000 $display("TIMEOUT"); $finish;
  end
endmodule
