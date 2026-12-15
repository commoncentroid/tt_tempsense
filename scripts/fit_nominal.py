"""Simulate the nominal front end (tt, 1.8 V, both chop phases averaged) and write
sim/fe_nominal.dat in the 'T ip T ic' layout that sd_model.py reads."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
import run_pvt as r
a = r.run("nom_a", "tt", 1.8, None, "a")
b = r.run("nom_b", "tt", 1.8, None, "b")
T, ip, ic = a[0], (a[1] + b[1]) / 2, (a[2] + b[2]) / 2
assert not (a[5] | b[5]).any(), "nominal run has bad points"
np.savetxt(r.SIM / "fe_nominal.dat", np.column_stack([T, ip, T, ic]))
print("ip(uA)", np.round(ip * 1e6, 3)); print("ic(uA)", np.round(ic * 1e6, 3))
