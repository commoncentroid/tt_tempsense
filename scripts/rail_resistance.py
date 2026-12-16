"""Supply-rail and decap wiring resistance from the R+C extracted analog block (resistor network only, numpy).
python3 -I scripts/rail_resistance.py mag/analog/tsense_analog.rcx.spice mag/analog/tsense_analog_flat.res.ext 1
The first sections use the netlist vss port (a label at the left end of a bottom track) as ground and overstate the ground
path by about 20 ohm; the last section uses the vss metal4 stripe, which is where ground enters in the tile."""
import re, sys, numpy as np
t = open(sys.argv[1]).read().replace("\n+", " ").splitlines()
isr = lambda n: n == "vss" or n.startswith(("vdda", "vss."))
R = []; dec = []; term = {"vdda": set(), "vss": set()}
for l in t:
    w = l.split()
    if not w: continue
    if w[0][0] == "R" and isr(w[1]) and isr(w[2]) and w[1].split(".")[0] == w[2].split(".")[0]:
        R.append((w[1], w[2], max(float(w[3]), 1e-4)))
    elif w[0][0] == "X":
        pins = [p for p in w[1:] if "=" not in p][:-1]
        for p in pins:
            if isr(p): term[p.split(".")[0]].add(p)
        if "nfet_01v8" in l and pins[1].startswith("vdda") and "w=15" in l: dec.append(pins)
nodes = sorted({n for a, b, _ in R for n in (a, b)}); ix = {n: i for i, n in enumerate(nodes)}; N = len(nodes)
G = np.zeros((N, N))
for a, b, r in R:
    i, j = ix[a], ix[b]; g = 1 / r; G[i, i] += g; G[j, j] += g; G[i, j] -= g; G[j, i] -= g
print("nodes", N, "resistors", len(R), "decap devices", len(dec), "vdda terminals", len(term["vdda"]), "vss terminals", len(term["vss"]))
def reff(src, targets):
    k = [i for i in range(N) if i != ix[src]]; Gi = np.linalg.inv(G[np.ix_(k, k)] + 1e-12 * np.eye(len(k))); pos = {n: p for p, n in enumerate(k)}
    return {n: Gi[pos[ix[n]], pos[ix[n]]] for n in targets if n in ix and n != src}
ent = "vdda.t17"
for net, src in (("vdda", ent), ("vss", "vss")):
    r = reff(src, term[net]); v = np.array(list(r.values()))
    print(f"{net}: resistance from {src} to device terminals: median {np.median(v):.1f}  90% {np.percentile(v, 90):.1f}  max {v.max():.1f} ohm ({max(r, key=r.get)})")
    if net == "vdda":
        dg = np.array([r[p[1]] for p in dec if p[1] in r]); other = np.array([x for n, x in r.items() if n not in {p[1] for p in dec}])
        print(f"   decap gates: median {np.median(dg):.1f} max {dg.max():.1f};  other vdda loads: median {np.median(other):.1f} max {other.max():.1f}")
# AC: decap as C/2 gate-source + C/2 gate-drain, driven at the filter node, return at the vss port
C = 15 * 8 * 7.9e-15
for f in (1e6, 1e7, 1e8, 1e9):
    Y = G.astype(complex); w = 2j * np.pi * f
    for p in dec:
        for s in (p[0], p[2]):
            i, j = ix[p[1]], ix[s]; y = w * C / 2; Y[i, i] += y; Y[j, j] += y; Y[i, j] -= y; Y[j, i] -= y
    k = [i for i in range(N) if i != ix["vss"]]; I = np.zeros(N, complex); I[ix[ent]] = 1
    V = np.linalg.solve(Y[np.ix_(k, k)], I[k]); z = V[k.index(ix[ent])]
    print(f"f = {f:8.0e} Hz: Z = {z.real:6.2f} {z.imag:+9.1f}j ohm   (ideal {len(dec) * C * 1e12:.1f} pF: {-1 / (2 * np.pi * f * len(dec) * C):+9.1f}j)   series R = {z.real:.2f} ohm")
print("--- current-carrying terminals only (FET source/drain, resistor ends, PNP terminals; gates and bodies excluded)")
role = {}
for l in t:
    w = l.split()
    if not w or w[0][0] != "X": continue
    pins = [p for p in w[1:] if "=" not in p]; mod = pins[-1].replace("sky130_fd_pr__", ""); pins = pins[:-1]
    for k, p in enumerate(pins):
        if not isr(p): continue
        if "fet" in mod: kind = ("sd", "gate", "sd", "body")[k]
        elif "res" in mod: kind = "sd" if k < 2 else "body"
        elif "pnp" in mod: kind = "sd"
        elif "cap" in mod: kind = "gate"
        else: kind = "sd"
        if "fet" in mod and pins[0] == pins[2]: kind = "gate" if k != 3 else "body"      # capacitor-connected or dummy
        role.setdefault(p, []).append((kind, mod, w[0]))
for net, src in (("vdda", ent), ("vss", "vss")):
    r = reff(src, term[net])
    cc = {n: x for n, x in r.items() if any(k == "sd" for k, _, _ in role.get(n, []))}
    v = np.array(list(cc.values()))
    print(f"{net}: {len(v)} terminals  median {np.median(v):.1f}  90% {np.percentile(v, 90):.1f}  max {v.max():.1f} ohm")
    for n in sorted(cc, key=cc.get)[-6:]: print("    ", n, f"{cc[n]:.0f}", [m + ":" + x for k, m, x in role[n] if k == "sd"][:3])
    hi = sorted(r, key=r.get)[-3:]; print("   highest of all:", [(n, round(r[n]), role.get(n, [])[:1]) for n in hi])
print("--- where the series resistance sits (10 GHz, capacitors ~ shorts), 1 A in at the filter node, out at the vss port")
f = 1e10; Y = G.astype(complex); w = 2j * np.pi * f
for p in dec:
    for s in (p[0], p[2]):
        i, j = ix[p[1]], ix[s]; y = w * C / 2; Y[i, i] += y; Y[j, j] += y; Y[i, j] -= y; Y[j, i] -= y
k = [i for i in range(N) if i != ix["vss"]]; I = np.zeros(N, complex); I[ix[ent]] = 1
V = np.zeros(N, complex); V[k] = np.linalg.solve(Y[np.ix_(k, k)], I[k])
vg = np.array([V[ix[p[1]]].real for p in dec]); vs = np.array([(V[ix[p[0]]].real + V[ix[p[2]]].real) / 2 for p in dec])
print(f"entry {V[ix[ent]].real:.1f} V; decap gates {vg.min():.1f}..{vg.max():.1f} (mean {vg.mean():.1f}); decap source/drain {vs.min():.1f}..{vs.max():.1f} (mean {vs.mean():.1f}); vss port 0")
print("gate V per device:", np.round(vg, 1)); print("s/d  V per device:", np.round(vs, 1))
# the entry node's own neighbours
for a, b, r in R:
    if ent in (a, b): print("resistor at entry:", a, b, r)
print("--- ground reference = the vss stripe (all vss nodes on the metal4 trunk shorted, as the tile's 3 um stripe + grid would do)")
pos = {}
for l in open(sys.argv[2]):
    w = l.split()
    if w and w[0] == "rnode": pos[w[1].strip('"')] = (int(w[4]), int(w[5]))
SC = float(sys.argv[3]); TX = 23750
tr = [n for n in nodes if n.startswith("vss") and n in pos and abs(pos[n][0] * SC - TX) <= 125]
print("vss nodes with coordinates:", sum(n in pos for n in nodes if n.startswith("vss")), " on the trunk:", len(tr))
keep = [i for i in range(N) if nodes[i] not in set(tr) and nodes[i] != "__"]
def solveZ(f, inj):
    Y = G.astype(complex); w = 2j * np.pi * f
    for p in dec:
        for s in (p[0], p[2]):
            i, j = ix[p[1]], ix[s]; y = w * C / 2; Y[i, i] += y; Y[j, j] += y; Y[i, j] -= y; Y[j, i] -= y
    I = np.zeros(N, complex); I[ix[inj]] = 1; V = np.zeros(N, complex); V[keep] = np.linalg.solve(Y[np.ix_(keep, keep)] + 1e-15 * np.eye(len(keep)), I[keep]); return V
for f in (1e8, 1e9, 1e10):
    V = solveZ(f, ent); print(f"f = {f:.0e}: Z(filter node -> vss stripe) = {V[ix[ent]].real:.2f} {V[ix[ent]].imag:+.1f}j ohm")
V = solveZ(1e10, ent)
vg = np.array([V[ix[p[1]]].real for p in dec]); vs = np.array([(V[ix[p[0]]].real + V[ix[p[2]]].real) / 2 for p in dec])
print(f"split at 10 GHz: entry {V[ix[ent]].real:.2f}; decap gates mean {vg.mean():.2f} ({vg.min():.2f}..{vg.max():.2f}); decap source/drain mean {vs.mean():.2f} ({vs.min():.2f}..{vs.max():.2f}); stripe 0")
