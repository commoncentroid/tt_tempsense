/*
 * Temperature-sensor digital back end.
 *
 *  - Closes the first-order sigma-delta loop: once every 2^DIV_LOG clocks (the modulator sample
 *    rate, 1.25 MHz at clk = 10 MHz) it latches the synchronised analog comparator output into bs,
 *    which drives the current-steering switches. Also outputs the chopper phase, which swaps the
 *    op-amp inputs and mirror devices every 2^CHOP_LOG samples.
 *  - Decimates by accumulation: over 2^NBITS samples, acc += K1 for every '1' bit, starting
 *    from (-K0 + 5*trim) << NBITS, so acc >>> NBITS is the temperature in 0.1 degC units.
 *    (T = K1/10 * mu - K0/10, mu = ones / 2^NBITS = I_PTAT / (I_CTAT + I_PTAT).)
 *  - Converts to BCD with a sequential double-dabble and shows the reading one digit at a
 *    time on a single 7-segment display, e.g. "-", "4", "0.", "2", (gap).
 *  - Sends every reading on a serial line (uio[SER]): 4 bytes, 8N1, LSB first, idle high, at
 *    clk / 2^(DIV_LOG+7) = 9765.6 baud for clk = 10 MHz, once per conversion (52 ms).
 *    Byte 0 has bit 7 set, bytes 1-3 have it clear (frame sync). The 28 payload bits, most significant
 *    first, are {T[21:0], trim[5:0]}: T is the signed temperature in units of 0.1/256 degC (the same
 *    number the display shows, with 8 more fraction bits), trim is ui_in[7:2].
 *    The bit timing comes straight from the conversion counter, so there is no separate baud divider.
 *  - uio[0] = valid (a reading has been shown).
 *  - Test outputs, only while test_en (the uio[3] pin, an input) is high: uio[1] = bs (the bitstream, changes once per
 *    sample on a clock edge) and uio[2] = comp (the analog comparator output exactly as it arrives, not synchronised).
 *    With test_en low both pins stay at 0, so nothing correlated with the measurement toggles on a pad. The other uio pins drive 0.
 *
 * ui_in[0]   : show tenths digit
 * ui_in[1]   : hold (freeze the displayed reading)
 * ui_in[7:2] : signed offset trim, 0.5 degC per step (-16 .. +15.5 degC)
 */
`default_nettype none

module tsense_digital_rtl #(
    parameter integer DIV_LOG    = 3,     // modulator sample period = 2^DIV_LOG clocks
    parameter integer NBITS      = 16,    // conversion = 2^NBITS samples (52 ms)
    parameter integer K1         = 6578,  // 0.1 degC per unit mu (full-chain fit, results/sdm_fit.json)
    parameter integer K0         = 2986,  // offset, 0.1 degC
    parameter integer DISP_SHIFT = 22,    // each digit slot lasts 2^DISP_SHIFT clocks
    parameter integer CHOP_LOG   = 12     // chopper phase toggles every 2^CHOP_LOG samples
) (
    input  wire       clk,
    input  wire       rst_n,
    input  wire       comp,       // analog comparator output (1 = integrator below threshold)
    input  wire [7:0] ui_in,
    input  wire       test_en,    // uio[3] used as an input: 1 = put bs and comp on uio[1], uio[2]
    output reg        bs,         // sigma-delta feedback bit (1 = subtract I_REF)
    output wire       chop,       // chopper / DEM phase for the front end (equal time in each phase per conversion)
    output reg  [7:0] seg,        // {dp, g, f, e, d, c, b, a}, active high
    output wire [7:0] uio,        // {0, 0, 0, serial data, 0, comp & test_en, bs & test_en, valid}
    output reg        valid       // a reading is available
);
  // reset synchroniser: asserts immediately, releases two clock edges after rst_n goes high so that
  // every flip-flop leaves reset on the same edge
  reg [1:0] rst_s;
  always @(posedge clk or negedge rst_n)
    if (!rst_n) rst_s <= 2'b00; else rst_s <= {rst_s[0], 1'b1};
  wire rst_i = rst_s[1];

  localparam integer AW = NBITS + 14;  // accumulator width (signed)

  wire signed [5:0] trim = ui_in[7:2];
  wire show_tenths = ui_in[0];
  wire hold        = ui_in[1];

  // ---------------- sigma-delta loop + decimation ----------------
  reg [NBITS-1:0] cyc;
  reg signed [AW-1:0] acc;
  wire signed [AW-1:0] base     = 5 * trim - K0;                         // 0.1 degC
  wire signed [AW-1:0] acc_init = (base <<< NBITS) + (1 << (NBITS - 1));  // + 0.5 LSB rounding
  wire signed [AW-1:0] acc_next = acc + (bs ? K1 : 0);
  wire conv_done = &cyc;
  assign chop = cyc[CHOP_LOG];

  reg signed [21:0] tq;           // latest reading, 0.1/256 degC
  wire signed [13:0] t10 = tq[21:8];   // 0.1 degC
  reg               t10_new;

  // comparator synchroniser and sample-rate prescaler
  reg [1:0] comp_s;
  reg [DIV_LOG-1:0] pre;
  wire ce = &pre;

  always @(posedge clk or negedge rst_i) begin
    if (!rst_i) begin
      bs      <= 1'b0;
      cyc     <= 0;
      acc     <= 0;
      tq      <= 0;
      t10_new <= 1'b0;
      comp_s  <= 2'b00;
      pre     <= 0;
    end else begin
      comp_s  <= {comp_s[0], comp};
      pre     <= pre + 1'b1;
      t10_new <= 1'b0;
      if (ce) begin
        bs  <= comp_s[1];
        cyc <= cyc + 1'b1;
        if (cyc == 0) acc <= acc_init + (bs ? K1 : 0);
        else          acc <= acc_next;
        if (conv_done) begin
          tq      <= acc_next >>> (NBITS - 8);
          t10_new <= 1'b1;
        end
      end
    end
  end

  // ---------------- sequential double dabble (11 bits -> 4 BCD digits) ----------------
  reg [10:0] bin;
  reg [15:0] bcd;
  reg [3:0]  dd_cnt;
  reg        dd_busy, neg_r;
  reg [15:0] digits;              // {hundreds, tens, ones, tenths}
  reg        neg;

  wire [15:0] bcd_adj = {bcd[15:12] >= 5 ? bcd[15:12] + 4'd3 : bcd[15:12],
                         bcd[11:8]  >= 5 ? bcd[11:8]  + 4'd3 : bcd[11:8],
                         bcd[7:4]   >= 5 ? bcd[7:4]   + 4'd3 : bcd[7:4],
                         bcd[3:0]   >= 5 ? bcd[3:0]   + 4'd3 : bcd[3:0]};
  wire [13:0] mag = t10[13] ? -t10 : t10;

  always @(posedge clk or negedge rst_i) begin
    if (!rst_i) begin
      bin <= 0; bcd <= 0; dd_cnt <= 0; dd_busy <= 1'b0; neg_r <= 1'b0;
      digits <= 0; neg <= 1'b0; valid <= 1'b0;
    end else if (t10_new && !hold) begin
      bin     <= (mag > 14'd1999) ? 11'd1999 : mag[10:0];
      neg_r   <= t10[13];
      bcd     <= 0;
      dd_cnt  <= 4'd11;
      dd_busy <= 1'b1;
    end else if (dd_busy) begin
      {bcd, bin} <= {bcd_adj, bin} << 1;
      dd_cnt     <= dd_cnt - 1'b1;
      if (dd_cnt == 4'd1) begin
        dd_busy <= 1'b0;
        valid   <= 1'b1;
        neg     <= neg_r;
        digits  <= {bcd_adj[14:0], bin[10]};
      end
    end
  end

  // ---------------- serial output ----------------
  // One bit lasts 2^7 samples. The first 2^13 samples of each conversion hold 4 byte slots of 16 bit
  // times: start bit, 8 data bits, then 7 bit times high. tq only changes at the end of a conversion.
  wire [31:0] frame  = {1'b1, tq[21:15], 1'b0, tq[14:8], 1'b0, tq[7:1], 1'b0, tq[0], trim};
  wire [1:0]  s_byte = cyc[12:11];
  wire [3:0]  s_bit  = cyc[10:7];
  wire [7:0]  s_data = (s_byte == 2'd0) ? frame[31:24] : (s_byte == 2'd1) ? frame[23:16] :
                       (s_byte == 2'd2) ? frame[15:8]  : frame[7:0];
  wire [3:0]  s_idx  = s_bit - 4'd1;
  wire ser_next = (cyc[NBITS-1:13] != 0) || s_bit > 4'd8 || (s_bit != 4'd0 && s_data[s_idx[2:0]]);
  reg  ser;
  always @(posedge clk or negedge rst_i)
    if (!rst_i) ser <= 1'b1; else ser <= ser_next;
  assign uio = {3'b000, ser, 1'b0, comp & test_en, bs & test_en, valid};

  // ---------------- 7-segment sequencer ----------------
  // slots: 0 sign, 1 hundreds, 2 tens, 3 ones (+dp), 4 tenths, 5 gap (blank)
  reg [2:0]  slot;
  reg [DISP_SHIFT-1:0] tick;
  reg [15:0] d_l;                 // digits latched at the start of each sequence
  reg        neg_l, tenths_l, valid_l;

  wire shown = (slot == 0) ? neg_l :
               (slot == 1) ? (d_l[15:12] != 0) :
               (slot == 2) ? (d_l[15:12] != 0 || d_l[11:8] != 0) :
               (slot == 4) ? tenths_l : 1'b1;
  wire slot_end = !shown || (&tick);

  always @(posedge clk or negedge rst_i) begin
    if (!rst_i) begin
      slot <= 3'd5; tick <= 0; d_l <= 0; neg_l <= 1'b0; tenths_l <= 1'b0; valid_l <= 1'b0;
    end else begin
      tick <= slot_end ? 0 : tick + 1'b1;
      if (slot_end) begin
        if (slot == 3'd5) begin
          slot     <= 3'd0;
          d_l      <= digits;
          neg_l    <= neg;
          tenths_l <= show_tenths;
          valid_l  <= valid;
        end else begin
          slot <= slot + 1'b1;
        end
      end
    end
  end

  function [6:0] hex7(input [3:0] v);
    case (v)
      4'd0: hex7 = 7'h3F; 4'd1: hex7 = 7'h06; 4'd2: hex7 = 7'h5B; 4'd3: hex7 = 7'h4F;
      4'd4: hex7 = 7'h66; 4'd5: hex7 = 7'h6D; 4'd6: hex7 = 7'h7D; 4'd7: hex7 = 7'h07;
      4'd8: hex7 = 7'h7F; 4'd9: hex7 = 7'h6F; default: hex7 = 7'h00;
    endcase
  endfunction

  // last quarter of each slot is blank so repeated digits ("11") stay readable
  wire lit = shown && (tick[DISP_SHIFT-1 -: 2] != 2'b11) && slot != 3'd5;
  always @(*) begin
    seg = 8'h00;
    if (!valid_l) seg = (slot == 3'd3 && lit) ? 8'h40 : 8'h00;   // "-" until the first reading
    else if (lit)
      case (slot)
        3'd0: seg = 8'h40;
        3'd1: seg = {1'b0, hex7(d_l[15:12])};
        3'd2: seg = {1'b0, hex7(d_l[11:8])};
        3'd3: seg = {tenths_l, hex7(d_l[7:4])};
        3'd4: seg = {1'b0, hex7(d_l[3:0])};
        default: seg = 8'h00;
      endcase
  end
endmodule
