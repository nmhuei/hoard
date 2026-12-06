#!/usr/bin/env python3
"""Extract 256x256 GF(2) matrix A by ACCUMULATION (single settle per column).

Press levers cumulatively (never turn off). By GF(2) linearity, pressing lever i
while 0..i-1 are held high adds exactly S_i (its toggle set). So:
   prev = baseline; for i: press_on(z_i); settle; b=read; S_i = b XOR prev; prev=b
One settle per column.  Lockfile prevents concurrent runs (the bug that corrupted
the first attempt).  Resumable: re-presses done levers to rebuild accumulated state.
"""
import json, os, time, sys, fcntl, atexit

from oracle import Oracle, ZS

OUT = "A_columns.jsonl"
LOCK = "extract.lock"
LOG = open("extract2.log", "a")
def log(*a):
    s = time.strftime("%H:%M:%S ") + " ".join(str(x) for x in a)
    print(s); LOG.write(s + "\n"); LOG.flush()

# ---- single-instance lock ----
lf = open(LOCK, "w")
try:
    fcntl.flock(lf, fcntl.LOCK_EX | fcntl.LOCK_NB)
except OSError:
    print("ANOTHER extract2 IS RUNNING (lock held). Abort."); sys.exit(1)
lf.write(str(os.getpid())); lf.flush()
atexit.register(lambda: (fcntl.flock(lf, fcntl.LOCK_UN), os.remove(LOCK)) if os.path.exists(LOCK) else None)

# ---- resume ----
done = {}
if os.path.exists(OUT):
    for line in open(OUT):
        line = line.strip()
        if line:
            d = json.loads(line); done[d["i"]] = d
# done must be a clean contiguous prefix for accumulation resume
ndone = 0
while ndone in done:
    ndone += 1
log(f"resume: {ndone} contiguous columns done (file has {len(done)} records)")

o = Oracle(); o.freeze()

def board_to_set(b, base):
    return set(ZS[j] for j in range(256) if b[j] != base[j])

# baseline
o.reset_baseline()
base = o.read_board()
assert sum(base) == 129, f"baseline lit {sum(base)}"
log("baseline lit", sum(base))

# rebuild accumulated state for resume
prev = list(base)
if ndone > 0:
    for i in range(ndone):
        o.press_on(ZS[i])
    b, ticks = o.settle_read(inc=40000)
    prev = b
    log(f"rebuilt accumulated state for {ndone} presses (settle {ticks})")

fout = open(OUT, "a")
t_start = time.time()
for i in range(ndone, 256):
    z = ZS[i]
    tc = time.time()
    o.press_on(z)
    b, ticks = o.settle_read(inc=40000)
    S = sorted(ZS[j] for j in range(256) if b[j] != prev[j])
    rec = {"i": i, "z": z, "S": S, "settle_ticks": ticks}
    fout.write(json.dumps(rec) + "\n"); fout.flush()
    prev = b
    el = time.time() - t_start
    rate = (i + 1 - ndone) / max(el, 1e-9)
    eta = (256 - i - 1) / max(rate, 1e-9)
    log(f"col {i:3d} z={z} |S|={len(S):2d} settle={ticks} dt={time.time()-tc:.1f}s ETA={eta/60:.1f}m")

fout.close()
log("EXTRACTION COMPLETE (accumulation)")
LOG.close()
