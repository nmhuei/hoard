#!/usr/bin/env python3
"""
training-shooting-flags (GreyCTF 2026 quals, misc) -- bitstream -> flag.

Circuit (shooting_flags.v, a 2025 NUSGreyhats reuse): a 25-byte ROM `flag[]`
addressed by a 5-bit counter (counter_display); the 8 LEDs show
rol(flag[i], i%8). yosys's synth_ecp5 maps the populated 25x8 ROM into an ECP5
LUT mux-tree (NOT block RAM), so the bytes are spread across LUT truth tables.

This solver reads a routed Project Trellis text .config (from
`ecpunpack --db <db> main.bit main.config`), reconstructs the logic graph from
the text alone (no pytrellis -- the darwin oss-cad-suite has none; arc wire names
are already global, J-prefixed, e.g. R2C11_JF0), then:
  * parses LUTs (SLICEx.K{0,1}.INIT -> output JF{idx}, inputs JA{idx}..JD{idx})
  * parses FFs (a REGSET enum => a FF; its Q is JQ{idx}, D is the same-index LUT
    output JF{idx})
  * finds the 5 counter FFs (the dep-cone shared by the >=8 ROM-output FFs) and
    the ROM-output FFs (dep-cone is a subset of the counter group)
  * evaluates the ROM for counter value 0..24
  * reconstructs flag[i] = ror(display_byte[i], i%8)

Physical unknowns (address-bit order, output-bit<->column assignment) are pinned
by the flag format (prefix "TEA{", all printable, contains "}"). The whole
evaluator is VALIDATED by reproducing a known sentinel through the identical
yosys->nextpnr->ecppack->ecpunpack flow (see solve/calib/).

Usage:  tabbypy3 solve.py <config>      (run on calib.config first to validate)
"""
import sys, re, itertools
from collections import Counter

CFG = sys.argv[1]
SLICE_LUT = {"A": (0, 1), "B": (2, 3), "C": (4, 5), "D": (6, 7)}

alias = {}; lut = {}; ff_q = {}
cur = None
for ln in open(CFG):
    if ln.startswith(".tile"):
        m = re.match(r"\.tile (R\d+C\d+):", ln); cur = m.group(1) if m else None; continue
    s = ln.strip()
    if s.startswith("arc:"):
        p = s.split()
        if len(p) >= 3 and not p[2].endswith("..."):
            alias[p[1]] = p[2]
    elif s.startswith("word:") and ".INIT" in s and cur:
        p = s.split(); mm = re.match(r"SLICE([A-D])\.K([01])\.INIT", p[1])
        if mm:
            sl, k = mm.group(1), int(mm.group(2)); idx = SLICE_LUT[sl][k]
            init = 0
            for i, ch in enumerate(p[2]):
                if ch == "1": init |= (1 << i)
            lut[f"{cur}_JF{idx}"] = (init, [f"{cur}_J{q}{idx}" for q in "ABCD"])
    elif s.startswith("enum:") and ".REGSET" in s and cur:
        mm = re.match(r"SLICE([A-D])\.REG([01])\.REGSET", s.split()[1])
        if mm:
            sl, k = mm.group(1), int(mm.group(2)); idx = SLICE_LUT[sl][k]
            ff_q.setdefault(f"{cur}_JQ{idx}", None)

def resolve(w, seen=None):
    if seen is None: seen = set()
    while w in alias and w not in seen:
        seen.add(w); w = alias[w]
    return w

for q in list(ff_q):
    idx = int(q.split("_JQ")[1]); base = q.split("_JQ")[0]
    f_ = f"{base}_JF{idx}"; m_ = f"{base}_JM{idx}"
    ff_q[q] = f_ if (f_ in lut or f_ in alias) else m_

def ev(w, drv, memo):
    w = resolve(w)
    if w in drv: return drv[w]
    if w in memo: return memo[w]
    memo[w] = False
    if w in lut:
        init, ins = lut[w]; idx = 0
        for i, inn in enumerate(ins):
            if ev(inn, drv, memo): idx |= (1 << i)
        v = bool((init >> idx) & 1); memo[w] = v; return v
    return False

ffD = {q: resolve(ff_q[q]) for q in ff_q}
ffQ = set(resolve(q) for q in ff_q)
dcache = {}
def deps(w, stk):
    w = resolve(w)
    if w in dcache: return dcache[w]
    if w in ffQ: dcache[w] = frozenset([w]); return dcache[w]
    if w in stk: return frozenset()
    res = set()
    if w in lut:
        for inn in lut[w][1]:
            res |= deps(inn, stk | {w})
    r = frozenset(res); dcache[w] = r; return r
ff_dep = {q: deps(ffD[q], set()) for q in ff_q}

dc = Counter(ff_dep.values())
addr = None
for ds, n in sorted(dc.items(), key=lambda x: -x[1]):
    if len(ds) == 5 and n >= 8: addr = list(ds); break
if addr is None:
    for ds, n in sorted(dc.items(), key=lambda x: -x[1]):
        if 4 <= len(ds) <= 6 and n >= 8: addr = list(ds); break

rom = [q for q, ds in ff_dep.items() if addr and ds and set(ds).issubset(set(addr))]
print(f"parse: alias={len(alias)} luts={len(lut)} ffs={len(ff_q)} addr={len(addr) if addr else None} rom_cols={len(rom)}")
if not addr or len(addr) != 5 or len(rom) < 7:
    print("RESULT: inconclusive"); sys.exit(0)

cols = {q: [1 if ev(ffD[q], {addr[b]: bool((v >> b) & 1) for b in range(5)}, {}) else 0
            for v in range(32)] for q in rom}
def colvec(q, aperm):
    o = []
    for v in range(25):
        phys = 0
        for j in range(5):
            if (v >> j) & 1: phys |= (1 << aperm[j])
        o.append(cols[q][phys])
    return o
def rol(v, n): n %= 8; return ((v << n) | (v >> (8 - n))) & 0xff if n else v & 0xff
def ror(v, n): n %= 8; return ((v >> n) | (v << (8 - n))) & 0xff if n else v & 0xff

prefix = "TEA{"
want4 = [rol(ord(c), i) for i, c in enumerate(prefix)]

flags = set()
allbytes = {}
for aperm in itertools.permutations(range(5)):
    cv = {q: colvec(q, aperm) for q in rom}
    cand = {}; ok = True
    for p in range(8):
        need = [(want4[i] >> p) & 1 for i in range(4)]
        cset = [q for q in rom if [cv[q][i] for i in range(4)] == need]
        if all(x == 0 for x in need): cset = cset + ["C0"]
        if not cset: ok = False; break
        cand[p] = cset
    if not ok: continue
    sols = []
    def dfs(p, used, asg):
        if p == 8:
            sols.append(dict(asg)); return
        for q in cand[p]:
            if q != "C0" and q in used: continue
            asg[p] = q
            if q != "C0": used.add(q)
            dfs(p + 1, used, asg)
            if q != "C0": used.discard(q)
            asg.pop(p, None)
    dfs(0, set(), {})
    for sol in sols:
        fb = []; good = True
        for i in range(25):
            b = 0
            for p in range(8):
                a = sol[p]; bit = 0 if a == "C0" else cv[a][i]
                if bit: b |= (1 << p)
            f = ror(b, i)
            if not (32 <= f < 127): good = False; break
            fb.append(f)
        if not good: continue
        sflag = bytes(fb).decode("latin1")
        if sflag.startswith("TEA{") and "}" in sflag:
            fl = sflag[:sflag.find("}") + 1]
            flags.add(fl); allbytes[fl] = fb

print(f"NUM_CANDIDATE_FLAGS={len(flags)}")
for fl in sorted(flags):
    print("FLAG=" + fl)
    print("BYTES=" + " ".join(f"{b:02x}" for b in allbytes[fl]))
