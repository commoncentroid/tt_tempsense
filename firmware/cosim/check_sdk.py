"""Check the board calls and pin numbers in ../tempsense_oled.py against the real Tiny Tapeout demo-board SDK.

    git clone --recurse-submodules https://github.com/TinyTapeout/tt-micropython-firmware ../sdk_download/tt-micropython-firmware
    python3 -I check_sdk.py [path to the SDK checkout]

The SDK is run in its own desktop mode (no microcontroller), so this checks that the names exist and accept the values the
firmware gives them, and what the SDK's pin map and clock code say. It does not exercise real pins.
"""
import contextlib, io, logging, os, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
SDK = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parent / "sdk_download" / "tt-micropython-firmware"
sys.path[:0] = [str(HERE.parent)]
import tempsense_oled as m
sys.path[:0] = [str(SDK / "src"), str(SDK / "microcotb" / "src")]
os.chdir(SDK / "src")                       # the SDK reads config.ini from the current directory
fails = 0


def ck(ok, text):
    global fails
    fails += not ok; print("  %s  %s" % ("ok  " if ok else "FAIL", text))


with contextlib.redirect_stdout(io.StringIO()):
    logging.disable(logging.CRITICAL)
    from ttboard.demoboard import DemoBoard
    from ttboard.mode import RPMode
    from ttboard.pins.gpio_map import GPIOMap
    from ttboard.project_mux import ProjectMux
    tt = DemoBoard.get()
    tt.mode = RPMode.ASIC_RP_CONTROL
    tt.ui_in.value = ((-7 & 0x3F) << 2) | 0x01; ui = int(tt.ui_in.value)
    tt.uio_oe_pico.value = 0b00001000; oe = int(tt.uio_oe_pico.value)
    tt.uio_in[3] = 1; ti = int(tt.uio_in.value)
    sysclk = tt._get_best_rp2040_freq(10_000_000, 133_000_000)
    pins = GPIOMap.all()
print("SDK at %s" % SDK.name)
ck(tt.mode == RPMode.ASIC_RP_CONTROL, "DemoBoard.get() and tt.mode = RPMode.ASIC_RP_CONTROL")
ck(ui == 0xE5, "tt.ui_in.value accepts and returns the trim/tenths byte")
ck(oe == 8 and ti == 8, "tt.uio_oe_pico.value and tt.uio_in[3] exist and take the values")
ck(all(callable(getattr(tt, n, None)) for n in ("clock_project_PWM", "reset_project")), "tt.clock_project_PWM and tt.reset_project exist")
ck(isinstance(tt.shuttle, ProjectMux) and hasattr(ProjectMux, "__getattr__"), "tt.shuttle.<project name> looks projects up by name (ours is listed only once the chip is on a shuttle)")
ck([pins["uio%d" % k] for k in range(1, 5)] == [m.PIN_BS + k for k in range(4)], "uio[1..4] are GPIO%d..%d in a row, as the bitstream capture assumes" % (pins["uio1"], pins["uio4"]))
ck(pins["uio4"] == m.PIN_RX, "uio[4] (serial) is GPIO%d" % pins["uio4"])
ck([pins["adc%d" % k] for k in range(1, 6)] == [m.PIN_CS, m.PIN_CLK, m.PIN_DIN, m.PIN_DC, m.PIN_RST], "J12 pins ADC1..5 are GPIO%d..%d, matching CS, CLK, DIN, DC, RST" % (pins["adc1"], pins["adc5"]))
ck(sysclk % 10_000_000 == 0 and sysclk % 1_250_000 == 0, "for a 10 MHz project clock the SDK sets the system clock to %d MHz: divides exactly to 10 MHz and to the 1.25 MHz sample rate" % (sysclk // 1_000_000))
div = sysclk / (16 * m.BAUD); ck(abs(round(div * 64) / 64 / div - 1) < 0.001, "UART divider for %d baud from that clock is within 0.1%%" % m.BAUD)
print("PASS" if not fails else "%d FAILED" % fails); sys.exit(bool(fails))
