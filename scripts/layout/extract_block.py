"""Parasitic extraction of the analog block for the post-layout runs: python3 -I extract_block.py
Writes mag/analog/tsense_analog.rcx.spice (R and C, flat) and tsense_analog.fcx.spice (C only, flat)."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lay import magic, pex_rc, ROOT
OUT = ROOT / "mag" / "analog"; TOP = "tsense_analog"; flat = TOP + "_flat"
pex_rc(TOP, OUT)
magic(f"load {TOP}\nselect top cell\nflatten {flat}\nload {flat}\nselect top cell\nextract all\n"
      f"ext2spice lvs\next2spice cthresh 0.01\next2spice -o {TOP}.fcx.spice", OUT, timeout=3000)
f = OUT / f"{TOP}.fcx.spice"; f.write_text(re.sub(rf"\b{flat}\b", TOP, f.read_text()))
for k in ("rcx", "fcx"):
    t = (OUT / f"{TOP}.{k}.spice").read_text()
    print(k, "lines", t.count("\n"), "X", len(re.findall(r"(?m)^X", t)), "R", len(re.findall(r"(?m)^R", t)), "C", len(re.findall(r"(?m)^C", t)),
          re.search(r"(?m)^\.subckt.*", t).group(0)[:120])
