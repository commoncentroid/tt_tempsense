"""List footprint pads on nets whose name matches a pattern: net_pins.py <board.kicad_pcb> <regex>. Data only."""
import sys, re
t = open(sys.argv[1]).read(); pat = re.compile(sys.argv[2])
out = {}
for m in re.finditer(r'\n\t\(footprint "([^"]*)"', t):
    end = t.find('\n\t(footprint "', m.end()); blk = t[m.start(): end if end > 0 else len(t)]
    ref = re.search(r'\(property "Reference" "([^"]*)"', blk).group(1)
    for p in re.finditer(r'\(pad "([^"]*)" (\w+)', blk):
        seg = blk[p.start(): p.start() + 1500]
        nxt = seg.find('(pad "', 5); seg = seg[: nxt if nxt > 0 else len(seg)]
        n = re.search(r'\(net \d+ "([^"]*)"\)', seg)
        if n and pat.search(n.group(1)): out.setdefault(n.group(1), []).append(f"{ref}.{p.group(1)}")
for k in sorted(out): print(k, "->", " ".join(out[k]))
