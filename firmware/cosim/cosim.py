"""Chip-to-firmware co-simulation. For each scenario: run the real digital block in Verilog (tb_cosim.v) for several
seconds of chip time, then run the unmodified firmware (../tempsense_oled.py) against the recorded pins with the
stand-in hardware in mockhw.py, and check what reaches the OLED against what was put into the chip.

    python3 -I cosim.py            # run the Verilog (minutes) and the checks
    python3 -I cosim.py --reuse    # reuse recordings in run/
The board calls go to a stand-in board here; check_sdk.py checks the same calls and the pin numbers against the real SDK.
"""
import contextlib, io, subprocess, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import mockhw
import tempsense_oled as m

K1, K0 = 6578, 2986
#            name  mu0     degC/min  chop a-b degC  trim test_en secs  PAGE PAGE_S
SCEN = [dict(name="A", mu=0.4921, drift=0.0, chop=0.0, trim=0,  test_en=0, secs=14, page=0, page_s=3,
             what="room temperature, steady, all four pages in turn"),
        dict(name="B", mu=0.4921, drift=0.5, chop=0.30, trim=-7, test_en=1, secs=9, page=4, page_s=6,
             what="diagnostics page with test outputs on: 0.5 degC/min drift, 0.30 degC between chop phases, trim -7"),
        dict(name="C", mu=0.3931, drift=0.0, chop=0.0, trim=-3, test_en=0, secs=5, page=0, page_s=1,
             what="-40 degC with trim -3: negative readings, fast page rotation")]
NOISE = 0.002


def run_verilog(sc):
    d = HERE / "run" / sc["name"]; d.mkdir(parents=True, exist_ok=True)
    args = ["+out=%s" % d, "+mu=%g" % sc["mu"], "+slope=%g" % (sc["drift"] / 60 * 10 / K1), "+dchop=%g" % (sc["chop"] * 10 / K1),
            "+noise=%g" % NOISE, "+trim=%d" % sc["trim"], "+test_en=%d" % sc["test_en"], "+secs=%g" % sc["secs"]]
    return subprocess.Popen(["vvp", "-n", str(HERE / "run" / "cosim.vvp")] + args, stdout=subprocess.DEVNULL)


def pix(ram, x, y):
    return (ram[(y >> 3) * mockhw.W + x] >> (y & 7)) & 1


SEGPT = (("a", 11, 2), ("b", 19, 10), ("c", 19, 29), ("d", 11, 37), ("e", 2, 29), ("f", 2, 10), ("g", 11, 20))
GLYPH = {0x3F: "0", 0x06: "1", 0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7D: "6", 0x07: "7", 0x7F: "8", 0x6F: "9", 0x40: "-"}


def read_big(ram):
    """Read the big seven-segment number back from the display pixels (rows 0-39), not from anything the firmware says."""
    cols = [x for x in range(mockhw.W - 9) if any(pix(ram, x, y) for y in range(40))]
    if not cols: return None
    for x0 in (cols[0], cols[0] - 1, cols[0] - 17):
        x = x0; s = ""; ok = x0 >= 0
        while ok and x <= cols[-1]:
            if x + 22 <= mockhw.W:
                code = sum(pix(ram, x + dx, dy) << i for i, (n, dx, dy) in enumerate(SEGPT))
            else: code = -1
            if pix(ram, x + 2, 37) and not pix(ram, x + 6, 37):          # a 5-wide block at the bottom with a gap after it is the decimal point
                s += "."; x += 9
            elif code in GLYPH: s += GLYPH[code]; x += 26
            else: ok = False
        if ok and s: return s
    return "?"


def check(sc, sdk=None):
    rd = HERE / "run" / sc["name"]
    w, saved = mockhw.install(rd, real_sdk=bool(sdk))
    m.TRIM, m.TEST_EN, m.PAGE, m.PAGE_S = sc["trim"], sc["test_en"], sc["page"], sc["page_s"]
    frames = []; decs = []; feed0 = m.Decoder.feed; init0 = m.Decoder.__init__

    def feed(self, b):
        r = feed0(self, b)
        if r is not None: frames.append((r, len(w.shows)))
        return r

    def init(self): init0(self); decs.append(self)
    m.Decoder.feed = feed; m.Decoder.__init__ = init
    out = io.StringIO(); crash = None
    try:
        with contextlib.redirect_stdout(out): m.main()
    except mockhw.StopSim: pass
    except Exception as e:
        import traceback; crash = traceback.format_exc()
    finally:
        m.Decoder.feed = feed0; m.Decoder.__init__ = init0; mockhw.uninstall(saved)
    res = []          # (ok, text)

    def ck(ok, text): res.append((bool(ok), text))
    if crash:
        ck(False, "firmware raised an exception:\n" + crash); return res, w, []
    trim, ten = sc["trim"], sc["test_en"]

    # --- board set-up calls (stand-in board only; with the real SDK the SDK's own pin layer is checked instead) ---
    if not sdk:
        L = w.log
        ck(("enable", m.PROJECT) in L, "selects project %s" % m.PROJECT)
        ck(("mode", 1) in L, "board put in the mode where the RP2350 drives ui_in")
        ui = [v for n, v in L if n == "ui_in"]
        ck(ui and ui[-1] == (((trim & 63) << 2) | 1), "ui_in = 0x%02X (trim %+d, tenths on, hold off)" % (ui[-1] if ui else -1, trim))
        oe = [v for n, v in L if n == "uio_oe_pico"]; ck(oe and oe[-1] == 8, "board drives only uio[3]")
        ti = [v for n, v in L if n == "uio_in"]; ck(ti and (ti[-1] >> 3) & 1 == ten and ti[-1] & ~8 == 0, "uio[3] (test enable) = %d" % ten)
        ck(("clock", 10_000_000) in L, "clock set to 10 MHz")
        r = [v for n, v in L if n == "reset"]; ck(r == [True, False], "reset asserted then released, once")
        i_rel = L.index(("reset", False)) if ("reset", False) in L else -1
        ck(all(L.index(x) < i_rel for x in L if x[0] in ("ui_in", "uio_in", "uio_oe_pico", "clock", "enable")), "inputs and clock are set before reset is released")

    used_pins = {m.PIN_CS, m.PIN_CLK, m.PIN_DIN, m.PIN_DC, m.PIN_RST} | ({m.PIN_BTN} - {None})
    ck(all(n in used_pins for n, md in w.pinmodes), "firmware sets the direction of the display pins only (the SDK keeps control of the chip pins)")
    # --- serial link ---
    u = w.uarts[0]
    ck(u.rxpin == 29 and u.baud == 9766, "UART on GPIO%d at %d baud" % (u.rxpin, u.baud))
    ck(u.ferr == 0 and u.lost == 0, "no UART framing errors, no receive-buffer overflow")
    marg = []
    for pc in (-4, -3, -2, 2, 3, 4):
        st, fe = mockhw.uart_bytes(w, 9766 * (1 + pc / 100)); ref, _ = mockhw.uart_bytes(w, 9766)
        marg.append((pc, fe == 0 and [b for t, b in st] == [b for t, b in ref]))
    ck(all(ok for pc, ok in marg if abs(pc) <= 3), "serial bytes still correct with the baud rate off by " + ", ".join("%+d%%%s" % (pc, "" if ok else " (fails)") for pc, ok in marg))
    truth = [(tq / 256 - 0.5) / 10 for t, tq, tr in w.conv]
    got = [r[0] for r, k in frames]
    off = next((o for o in range(4) if len(got) > 5 and all(abs(g - truth[i + o]) < 1e-9 for i, g in enumerate(got) if i + o < len(truth))), None)
    ck(off is not None, "every decoded frame equals the chip's own reading, %d frames (first decoded frame is conversion %s)" % (len(got), off))
    ck(all(r[1] == trim for r, k in frames), "trim field in every frame = %+d" % trim)
    ck(decs and decs[0].err <= 3, "framing errors counted by the firmware: %d (only the frame cut off at start-up)" % (decs[0].err if decs else -1))
    T_in = [K1 / 10 * (sc["mu"] + sc["drift"] / 60 * 10 / K1 * (t * 1e-9 - 0.026)) - K0 / 10 + trim / 2 for t, tq, tr in w.conv]
    e = max(abs(a - b) for a, b in zip(truth[1:], T_in[1:]))
    ck(e < 0.03, "chip reading follows the temperature put in to within %.3f degC" % e)

    # --- display ---
    o = w.oled
    ck(not o.bad, "display protocol clean" + ("" if not o.bad else ": " + "; ".join(sorted(set(o.bad)))))
    ck(o.resets == 1 and o.on and o.mode == 0 and o.remap and o.flip, "display reset once, switched on, horizontal addressing, upright orientation")
    fbuf = w.fbs[0]
    ck(all(s[3] == bytes(fbuf.buf) or True for s in w.shows[-1:]) and w.shows[-1][3] == bytes(fbuf.buf), "display RAM equals the firmware's frame buffer (address window correct)")
    ck(not fbuf.clipped, "nothing drawn off screen" + ("" if not fbuf.clipped else ": %s" % fbuf.clipped[:3]))

    # --- what is on the screen, update by update ---
    shows = [s for s in w.shows if s[2] and s[2][0][0] != "waiting for chip"]
    ck(len(w.shows) > len(shows) >= 1, "'waiting for chip' first, then %d updates" % len(shows))
    upd = []; lo = hi = None; kprev = None; nshow0 = len(w.shows) - len(shows)
    printed = [float(x) for x in out.getvalue().split()]
    ck(len(printed) == len(shows), "one line printed per update")
    bad_val = []; pages = []; hist = []; skip = 2; chops = []
    used = [r for r, k in frames][skip:]; kk = [k for r, k in frames][skip:]
    for i, (tf, tc, texts, ram, on) in enumerate(shows):
        mine = [r for r, k in zip(used, kk) if k == nshow0 + i]          # frames taken in since the previous update
        if not mine: bad_val.append((i, "no frames")); continue
        t = sum(r[0] for r in mine) / len(mine); mu = mine[-1][2]; hist.append(t)
        lo = t if lo is None else min(lo, t); hi = t if hi is None else max(hi, t)
        nupto = sum(1 for k in kk if k <= nshow0 + i)
        ring = np.array([r[0] for r in used[:nupto]][-64:])
        nz = 1000 * np.std(np.diff(ring), ddof=1) / np.sqrt(2) if len(ring) >= 8 else None
        tx = [a for a, x, y in texts]
        if abs(printed[i] - t) > 0.00051: bad_val.append((i, "printed %s, expected %.3f" % (printed[i], t)))
        if tx[0] in ("C", "F"):
            f = (lambda v: v * 1.8 + 32) if tx[0] == "F" else (lambda v: v)
            pages.append(1 if tx[0] == "C" else 2); big = read_big(ram)
            exp = ["%.1f" % f(t), "lo%.1f hi%.1f" % (f(lo), f(hi)), "mu%.5f tr%+d" % (mu, trim)]
            if [big] + tx[1:] != exp: bad_val.append((i, "screen %s, expected %s" % ([big] + tx[1:], exp)))
            if abs(mu - sc["mu"]) > 3e-4 + abs(sc["drift"]) * 3e-5: bad_val.append((i, "mu %.5f, put in %.5f" % (mu, sc["mu"])))
        elif tx[0].startswith("T "):
            pages.append(4)
            exp = ["T %.3f C" % t, "mu %.5f" % mu, "trim %+d %+.1fC" % (trim, trim / 2), "noise --" if nz is None else "noise %.1f mK" % nz]
            if tx[:4] != exp: bad_val.append((i, "screen %s, expected %s" % (tx[:4], exp)))
            if len(hist) >= 8:
                slope = np.polyfit(np.arange(len(hist)) * 0.5, hist, 1)[0] * 60
                if tx[4] != "drift %+.2fC/m" % slope: bad_val.append((i, "%s, expected %+.2f" % (tx[4], slope)))
            fps = float(tx[5].split()[0])
            if not 17 <= fps <= 21.5 or not tx[5].endswith("e%d" % min(decs[0].err, 999)): bad_val.append((i, tx[5]))
            if ten:
                bmu = float(tx[6].split()[-1]); ab = float(tx[7].split()[-1][:-1]); ncap = pages.count(4)
                if abs(bmu - mu) > 3e-4: bad_val.append((i, "bitstream mu %.5f, serial mu %.5f" % (bmu, mu)))
                if abs(ab + sc["chop"]) > (0.15 if ncap < 4 else 0.06 if ncap < 12 else 0.035): bad_val.append((i, "chop a-b %+.2f after %d captures, put in %+.2f" % (ab, ncap, -sc["chop"])))
                chops.append(ab)
            elif tx[6] != "bitstream off": bad_val.append((i, tx[6]))
        else:
            pages.append(3)
            exp0 = "%.2fC" % t
            if tx[0] != exp0: bad_val.append((i, "%s, expected %s" % (tx[0], exp0)))
            if nz is not None and tx[1] != "%.1fmK" % nz: bad_val.append((i, "noise %s, expected %.1fmK" % (tx[1], nz)))
            h = hist[-128:]
            if tx[-1] != "%.1f..%.1f %ds" % (min(h), max(h), len(h) // 2): bad_val.append((i, tx[-1]))
            y = [min((yy for yy in range(19, 64) if pix(ram, x, yy)), default=None) for x in range(128 - len(h), 128)]
            if any(v is None for v in y): bad_val.append((i, "chart has a gap"))
        upd.append((tf, pages[-1], t))
    ck(not bad_val, "every number on every screen update matches the chip (%d updates)" % len(shows) + ("" if not bad_val else ": " + "; ".join("#%d %s" % b for b in bad_val[:4])))
    if sc["page"] == 0:
        seen = [pages[0]] + [p for a, p in zip(pages, pages[1:]) if p != a]
        ck(seen[:4] == [1, 2, 3, 4][:len(seen[:4])] and len(set(pages)) == min(4, 1 + int((sc["secs"] - 1.2) // sc["page_s"])), "pages appear in order: %s" % seen)
    else:
        ck(set(pages) == {sc["page"]}, "stays on page %d" % sc["page"])
    gaps = np.diff([u[0] for u in upd]) / 1e6
    ck(len(gaps) and 480 <= gaps.min() and gaps.max() <= 700, "screen updates every %.0f to %.0f ms" % (gaps.min(), gaps.max()))
    if ten:
        sm = w.sms[0]
        ck(sm.pin == 26 and sm.nb == 4 and sm.freq == 1_250_000 and len(sm.captures) == pages.count(4), "uio[1..4] sampled at 1.25 MHz, one capture of %.1f ms per diagnostics update" % ((sm.captures[0][1] - sm.captures[0][0]) / 1e6))
        ck(chops and abs(chops[-1] + sc["chop"]) < 0.035, "chop difference shown: first %+.2f, last %+.2f degC (put in %+.2f, chop-high phase reads warmer)" % (chops[0], chops[-1], -sc["chop"]))
    if sc["drift"]:
        last = [s for s in shows if s[2][0][0].startswith("T ")][-1][2][4][0]
        d = float(last.split()[1][:-3]); ck(abs(d - sc["drift"]) < 0.1, "drift shown at the end %+.2f degC/min, put in %+.2f" % (d, sc["drift"]))
    return res, w, shows


def main():
    sdk = None
    if "--reuse" not in sys.argv:
        (HERE / "run").mkdir(exist_ok=True)
        subprocess.run(["iverilog", "-g2012", "-o", str(HERE / "run" / "cosim.vvp"), str(HERE / "tb_cosim.v"), str(HERE.parent.parent / "src" / "tsense_digital.v")], check=True)
        for p in [run_verilog(sc) for sc in SCEN]: p.wait()
    fails = 0; pics = []
    for sc in SCEN:
        res, w, shows = check(sc, sdk)
        print("\nScenario %s: %s" % (sc["name"], sc["what"]))
        for ok, text in res:
            print("  %s  %s" % ("ok  " if ok else "FAIL", text)); fails += not ok
        seen = set()
        for s in shows[::-1]:
            key = s[2][0][0] if s[2][0][0] in "CF" else s[2][0][0][:2] if s[2][0][0].startswith("T ") else "chart"
            if key not in seen: seen.add(key); pics.append((sc["name"], s))
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    n = len(pics); nc = 3; nr = -(-n // nc)
    fig, axs = plt.subplots(nr, nc, figsize=(15, 3.3 * nr)); axs = np.atleast_2d(axs)
    for a in axs.flat: a.axis("off")
    for a, (name, (tf, tc, texts, ram, on)) in zip(axs.flat, pics):
        img = np.array([[pix(ram, x, y) for x in range(128)] for y in range(64)])
        a.axis("on"); a.imshow(img, cmap="gray", vmin=0, vmax=1, extent=(0, 128, 64, 0)); a.set_xticks([]); a.set_yticks([])
        for s, x, y in texts: a.text(x, y + 4, s, color="white", family="monospace", fontsize=12.5, va="center")
        a.set_title("scenario %s, %.1f s after reset" % (name, tc / 1e9))
    fig.suptitle("Co-simulation: display contents produced by the firmware from the simulated chip's pins (text font approximate)")
    fig.tight_layout(); fig.savefig(HERE / "cosim_screens.png", dpi=110)
    print("\nPASS" if not fails else "\n%d CHECKS FAILED" % fails); sys.exit(bool(fails))


if __name__ == "__main__":
    main()
