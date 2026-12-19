"""Generate sim/tsense_fe.lib: the front end in both chopper phases.

tsense_fe is the real circuit: NMOS switches driven by chop / chopb (1.8 V logic from the digital
block) do the swapping. chop = 0 is phase a, chop = 1 is phase b.

tsense_fe_a / tsense_fe_b are the ideal reference: the same devices hard-wired in each phase,
with no switches. The chopped connections are:
  - OTA1 and OTA2: input pair and load mirror exchange roles (offset changes sign)
  - core mirror M1/M2 exchange drains (DEM: mirror ratio error changes sign)
The sigma-delta integrator averages the two phases. Every switch is a low-Vt NMOS (SWW/SWL);
all switched nodes sit at 0.3-0.9 V, so an off switch has a negative VGS.

All matched PMOS mirror devices are source-degenerated with an xhigh_po resistor (RSL long,
0.69 um wide): mirror ratios then depend on resistor matching rather than VTH mismatch, and the
loop gain through the mirrors drops (needed for the VBE-to-current loop's stability).

Decks must define every parameter in PARAMS (import it: `from gen_fe import PARAMS`).
Usage: python3 -I gen_fe.py [out.lib] [--loopbreak1 | --loopbreak2]
  --loopbreakN: tsense_fe only, with OTA N's inverting input loop opened through a 1 GH inductor and
                driven by an AC source (loop 1: OTA1 output vn1 -> vn1i; loop 2: OTA2 input f -> fi) for loop-gain measurement.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NR1, NR2 = 1, 12     # unit resistors (98 um x 2.85 um) in R1 and R2; same ratio as the earlier 4 : 48 of 24.5 um units
SIZES = dict(MW=4, ML=4, RSL=100, TTW=8, TTL=2, DW2=32, DL2=1, RDL1=1, RDL2=52, RUL=98, NLW=8, NLL=2, CC1=20, CC2=25,
             TW1=1, TL1=1, PW1=20, PL1=2, TW2=1, TL2=1.5, PW2=20, PL2=2, SWW=1, SWL=0.5)


def params(**over):
    p = {**SIZES, **over}
    return ".param " + " ".join(f"{k}={v}" for k, v in p.items())


PARAMS = params()

OTA = """* 5-T OTA, low-Vt PMOS input pair in its own n-well (body = tail), low-Vt NMOS load. Phase {ph}.
* Params: tw/tl scale the tail device (W/tw, L*tl), pw/pl size the input pair.
.subckt ota_{ph} inp inn out vdd vss vbp tw=1 tl=1 pw=20 pl=2
XMt  tail vbp vdd vdd sky130_fd_pr__pfet_01v8_lvt w={{TTW/tw}} l={{TTL*tl}}
XMp1 {p1d} {p1g} tail tail sky130_fd_pr__pfet_01v8_lvt w={{pw}} l={{pl}}
XMp2 {p2d} {p2g} tail tail sky130_fd_pr__pfet_01v8_lvt w={{pw}} l={{pl}}
XMn1 {p1d} {ng} vss vss sky130_fd_pr__nfet_01v8_lvt w={{NLW}} l={{NLL}}
XMn2 {p2d} {ng} vss vss sky130_fd_pr__nfet_01v8_lvt w={{NLW}} l={{NLL}}
.ends
"""


OTA_SW = """* 5-T OTA with chopper switches: chopb on = phase a, chop on = phase b.
.subckt ota_sw inp inn out vdd vss vbp chop chopb tw=1 tl=1 pw=20 pl=2
XMt  tail vbp vdd vdd sky130_fd_pr__pfet_01v8_lvt w={TTW/tw} l={TTL*tl}
XMp1 d1 g1 tail tail sky130_fd_pr__pfet_01v8_lvt w={pw} l={pl}
XMp2 d2 g2 tail tail sky130_fd_pr__pfet_01v8_lvt w={pw} l={pl}
XMn1 d1 ng vss vss sky130_fd_pr__nfet_01v8_lvt w={NLW} l={NLL}
XMn2 d2 ng vss vss sky130_fd_pr__nfet_01v8_lvt w={NLW} l={NLL}
* input chopper
XSia1 inp chopb g1 vss sky130_fd_pr__nfet_01v8_lvt w={SWW} l={SWL}
XSia2 inn chopb g2 vss sky130_fd_pr__nfet_01v8_lvt w={SWW} l={SWL}
XSib1 inn chop  g1 vss sky130_fd_pr__nfet_01v8_lvt w={SWW} l={SWL}
XSib2 inp chop  g2 vss sky130_fd_pr__nfet_01v8_lvt w={SWW} l={SWL}
* output chopper: which load is the diode (ng) and which drain is the output
XSoa1 ng  chopb d1 vss sky130_fd_pr__nfet_01v8_lvt w={SWW} l={SWL}
XSoa2 out chopb d2 vss sky130_fd_pr__nfet_01v8_lvt w={SWW} l={SWL}
XSob1 ng  chop  d2 vss sky130_fd_pr__nfet_01v8_lvt w={SWW} l={SWL}
XSob2 out chop  d1 vss sky130_fd_pr__nfet_01v8_lvt w={SWW} l={SWL}
.ends
"""


def ota(ph):
    if ph == "sw":
        return OTA_SW
    if ph == "a":   # P1/N1 = diode side (node x), P2/N2 = output side
        return OTA.format(ph=ph, p1d="x", p1g="inp", p2d="out", p2g="inn", ng="x")
    return OTA.format(ph=ph, p1d="out", p1g="inn", p2d="x", p2g="inp", ng="x")


def rchain(name, a, b, n):
    """n unit resistors in series (unit: xhigh_po 2.85 um wide, RUL long)."""
    nodes = [a] + [f"{name}_{i}" for i in range(1, n)] + [b]
    return "".join(f"X{name}{i} {nodes[i]} {nodes[i+1]} vss sky130_fd_pr__res_xhigh_po_2p85 l={{RUL}}\n"
                   for i in range(n))


def pm(name, d, g):
    """Source-degenerated PMOS mirror device: VDD -> Rs -> source; body on VDD."""
    return (f"XRs{name} vdd s{name} vss sky130_fd_pr__res_xhigh_po_0p69 l={{RSL}}\n"
            f"X{name} {d} {g} s{name} vdd sky130_fd_pr__pfet_01v8_lvt w={{MW}} l={{ML}}\n")


def core(ph, loopbreak=False):
    sw = ph == "sw"
    m1d, m2d = ("dm1", "dm2") if sw else ("a", "b") if ph == "a" else ("b", "a")
    name, ports, cp = ("tsense_fe", " chop chopb", " chop chopb") if sw else (f"tsense_fe_{ph}", "", "")
    dem = ("* DEM switches: M1/M2 drains to A/B (phase a) or B/A (phase b)\n" + "".join(
        f"XSd{k} {d} {g} {n} vss sky130_fd_pr__nfet_01v8_lvt w={{SWW}} l={{SWL}}\n"
        for k, (d, g, n) in enumerate((("dm1", "chopb", "a"), ("dm2", "chopb", "b"),
                                       ("dm1", "chop", "b"), ("dm2", "chop", "a"))))) if sw else ""
    q2 = "".join(f"XQ2{c} vss vss c sky130_fd_pr__pnp_05v5_W3p40L3p40\n" for c in "abcdefgh")
    # loopbreak = 1 opens OTA1's inverting input (node b -> bi), 2 opens OTA2's (f -> fi)
    d1g = "vn1i" if loopbreak == 1 else "vn1"
    a2_inn = "fi" if loopbreak == 2 else "f"
    brk1 = "Lbrk vn1 vn1i 1e9\nCinj vn1i inj 1\nVinj inj vss dc 0 ac 1\n" if loopbreak == 1 else ""
    brk = "Lbrk f fi 1e9\nCinj fi inj 1\nVinj inj vss dc 0 ac 1\n" if loopbreak == 2 else ""
    return f"""
* Front end, {'real chopper switches' if sw else 'ideal chopper phase ' + ph}. Ports: mirrored output currents and the two gate rails.
.subckt {name} vdd vss iptat_o ictat_o vg vg2 vbt{ports}
* --- PTAT core: Q1 (1 unit) and Q2 (8 units), equal currents from M1/M2, OTA1 forces VA = VB
{pm('M1', m1d, 'vg')}{pm('M2', m2d, 'vg')}{dem}XQ1 vss vss a sky130_fd_pr__pnp_05v5_W3p40L3p40
{rchain('R1', 'b', 'c', NR1)}{q2}* OTA1 drives an NMOS that pulls the PMOS diode Md1 (VG): its output sits near VGS_n, independent of VDD
{brk1}XA1 a b vn1 vdd vss vbt{cp} ota_{ph} tw={{TW1}} tl={{TL1}} pw={{PW1}} pl={{PL1}}
XMdrv1 vg {d1g} sd1 vss sky130_fd_pr__nfet_01v8_lvt w={{2*NLW}} l={{NLL}}
XRd1 sd1 vss vss sky130_fd_pr__res_xhigh_po_0p69 l={{RDL1}}
{pm('Md1', 'vg', 'vg')}{"".join(f"XCc1{i} vn1 vss sky130_fd_pr__cap_mim_m3_1 w={{CC1}} l={{CC1}}" + chr(10) for i in range(4))[:-1]}
* --- start-up (current sensing): with the core off, X is high and Msu pulls VG down
{pm('Mys', 'z', 'vg')}XMnd z  z   vss vss sky130_fd_pr__nfet_01v8 w=1 l=2
XMx2 x  z   vss vss sky130_fd_pr__nfet_01v8 w=1 l=2 m=8
XMx  x  vss vdd vdd sky130_fd_pr__pfet_01v8 w=0.42 l=20
XMsu vg x   vss vss sky130_fd_pr__nfet_01v8 w=0.42 l=1
* --- tail bias: an I_PTAT copy (from the start-up sense diode z) into a PMOS diode with no source resistor.
*     Tails biased from vbt need only their own Vdsat below VDD (the VG rail costs the resistor drop as well).
XMnt vbt z   vss vss sky130_fd_pr__nfet_01v8 w=1 l=2
XMpt vbt vbt vdd vdd sky130_fd_pr__pfet_01v8_lvt w={{TTW}} l={{TTL}}
* --- VBE-to-current: Q3 biased by I_PTAT, OTA2 forces F = VBE3 across R2 through M4
{pm('M3', 'e3', 'vg')}XQ3 vss vss e3 sky130_fd_pr__pnp_05v5_W3p40L3p40
{pm('M4', 'f', 'vg2')}{rchain('R2', 'f', 'vss', NR2)}{brk}XA2 e3 {a2_inn} vn2 vdd vss vbt{cp} ota_{ph} tw={{TW2}} tl={{TL2}} pw={{PW2}} pl={{PL2}}
XMdrv2 vg2 vn2 sd2 vss sky130_fd_pr__nfet_01v8_lvt w={{DW2}} l={{DL2}}
XRd2 sd2 vss vss sky130_fd_pr__res_xhigh_po_0p69 l={{RDL2}}
{pm('Md2', 'vg2', 'vg2')}{"".join(f"XCc2{i} vn2 vss sky130_fd_pr__cap_mim_m3_1 w={{CC2}} l={{CC2}}" + chr(10) for i in range(4))[:-1]}
* --- output mirrors
{pm('Mop', 'iptat_o', 'vg')}{pm('Moc', 'ictat_o', 'vg2')}.ends
"""


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    loopbreak = 1 if "--loopbreak1" in sys.argv else 2 if "--loopbreak2" in sys.argv else 0
    out = Path(args[0]) if args else ROOT / "sim" / "tsense_fe.lib"
    hdr = ("* Temperature-sensor analog front end, SKY130, VDD = 1.8 V (generated by scripts/gen_fe.py)\n"
           f"* I_PTAT = dVBE/R1 (dVBE = kT/q ln 8), I_CTAT = VBE/R2. R1 = 4 units, R2 = {NR2} units of "
           "xhigh_po_2p85.\n* Parameters (define all in the deck): " + PARAMS[7:] + "\n\n")
    body = (ota("sw") + core("sw", loopbreak) if loopbreak else
            ota("sw") + ota("a") + ota("b") + core("sw") + core("a") + core("b"))
    out.write_text(hdr + body)


if __name__ == "__main__":
    main()
