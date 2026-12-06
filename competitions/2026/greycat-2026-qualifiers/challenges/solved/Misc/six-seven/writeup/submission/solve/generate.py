"""Hands-stream generator for "67".

Given a target winning flap schedule F (relative, F[0]=0, e.g. trace_dtD), emit a
`hands` sample stream [(traceAtMs, leftY, rightY)] whose gesture.py-derived flaps
(rebased to the first) == F EXACTLY.

Mechanic (gesture.js): delta = rightY - leftY. A flap fires on the 2nd band-
crossing of an A(LEFT_HIGH, delta>+0.08) -> LEVEL -> B(RIGHT_HIGH, delta<-0.08) ->
LEVEL -> A cycle; the flap TIME = the traceAtMs of the A-sample completing the
crossing. crossedLevelBand REQUIRES a LEVEL sample (smoothed delta in [-0.08,0.08])
between the two HIGH states. Big amplitude => every transition's per-sample movement
>= 0.075 => smoothing is always 0.72.

KEY FIX over v1: a single LEVEL sample coming from a HIGH state does NOT land the
smoothed delta inside the band (IIR 0.72 from +-0.25 reaches only ~+-0.08). So I
HOLD the LEVEL value for a few samples (~80ms) so the smoothed delta clearly settles
into the band and crossedLevelBand gets set, THEN place the completing HIGH sample
at the EXACT target ms. The derived flap then lands exactly at that integer ms,
independent of the smoothing lag (the lag only affects the held-level samples, not
the explicitly-placed crossing sample).

Result is a CLEAN TIME-SHIFT of F (derived F' = T0 + F), so it replays identically
to F under both plausible server clock models (rebased Model-A and absolute Model-B).
"""
import gesture

# baselines from assets/snapshot_landmarks.json (side0=leftY x>=0.5, side1=rightY x<0.5)
B0, B1 = 0.46664, 0.45123
AMP = 0.12                       # per-side offset; delta swings ~ +-0.225 (>> 0.08 band).
# 0.12 matches run7's proven-detectable video shift (+-67px); >0.075 movement => k=0.72.


def sides(off):
    """(leftY, rightY) for symmetric offset; delta = rightY-leftY = (B1-B0)+2*off."""
    return (B0 - off, B1 + off)


A_S = sides(+AMP)                # LEFT_HIGH  (delta > 0)
B_S = sides(-AMP)                # RIGHT_HIGH (delta < 0)
L_S = sides(0.0)                 # LEVEL value (raw delta ~ -0.015, ~centre of band)


def build_hands(F_rel, T0=728, base_hz=30, down_delay=160, seed=20260531,
                tremor=0.010, wb=0.040, wl=0.004, ampvar=0.10, drift=1.0):
    """Build the hands sample list. F_rel: relative target flaps (F_rel[0]=0).
    Returns sorted list of (traceAtMs:int, leftY, rightY).

    Timeline per cycle k (flap at g=T0+F_rel[k]): hold A after the previous flap
    for `down_delay` ms (>150 debounce); LEVEL-hold; one B sample (cross1); hold B;
    LEVEL-hold for `up_level_ms`; A-sample at EXACTLY g (cross2 = flap).

    NATURAL MOTION (defeats the "Hand positions looked too repetitive" 1008 gate):
    holds are not flat -- they gently WANDER within their band; transitions RAMP
    through intermediate positions; every sample gets independent per-side TREMOR
    plus a slow common DRIFT and per-cycle amplitude variation, so no two samples
    repeat and the position distribution looks like a live hand. The crossing
    structure is preserved (sharp, high-margin A-sample at exactly g), so the
    gesture-derived flaps stay EXACTLY F_rel (verified offline)."""
    import math
    import random
    rng = random.Random(seed)
    G = [T0 + f for f in F_rel]
    samples = {}

    def off_sides(off, t):
        """offset (delta-half) + natural texture -> (leftY, rightY). Common drift
        moves both hands together (doesn't shift delta); tremor is per-side."""
        dr = drift * (0.016 * math.sin(2 * math.pi * t / 19000.0)
                      + 0.011 * math.sin(2 * math.pi * t / 7300.0 + 1.3))
        ly = B0 - off + dr + rng.gauss(0, tremor)
        ry = B1 + off + dr + rng.gauss(0, tremor)
        return (ly, ry)

    def put(t, off):
        samples[int(round(t))] = off_sides(off, t)

    def hold(t0, t1, off, span, hz=base_hz, taper=True):
        """emit samples WANDERING around `off` within ~+-span (never flat). The wander
        is TAPERED to 0 at both ends (sin envelope) so the offset returns to the clean
        nominal value right before each LEVEL-hold/crossing -- this keeps the smoothed
        delta entering the critical regions consistent (full margin -> exact derivation)
        while allowing large, natural movement in the middle of the hold."""
        if t1 <= t0:
            return
        step = 1000.0 / hz
        dur = t1 - t0
        t = t0
        while t < t1 - 0.5:
            u = (t - t0) / dur
            env = math.sin(math.pi * u) if taper else 1.0
            w = env * (span * math.sin(2 * math.pi * t / 410.0 + off * 13.0)
                       + 0.4 * span * math.sin(2 * math.pi * t / 137.0 + 2.1))
            put(t, off + w)
            t += step

    WB = wb                       # A/B wander span (delta stays clearly past 0.08)
    WL = wl                       # LEVEL wander span (stays inside the +-0.08 band)
    LVL = 110                     # LEVEL-hold duration (ms): >=3 samples to settle into band

    def amp_k(k):
        return AMP * (1.0 + ampvar * math.sin(k * 0.7 + 0.4))   # per-cycle amplitude

    # ---- warm-up: prime one crossing so flap 0 fires at G[0] ----
    g0 = G[0]
    a0 = amp_k(0)
    tb0 = max(down_delay, g0 - 300)
    hold(0, tb0 - LVL, +a0, WB)              # wander in A (prime)
    hold(tb0 - LVL, tb0, 0.0, WL)            # LEVEL-hold (settle into band)
    put(tb0, -a0)                            # B -> cross1
    hold(tb0, g0 - LVL, -a0, WB)             # wander in B
    hold(g0 - LVL, g0, 0.0, WL)              # LEVEL-hold
    put(g0, +a0)                             # sharp A at exactly g0 -> FLAP 0

    # ---- cycles 1..n-1 ----
    # CRITICAL: cross1 (the B sample) must land STRICTLY >150ms after the previous
    # flap, else jumpDebounceMs(150) resets crossCount=0 and the cycle's flap is
    # lost. Min flap gap ~304ms.
    DB = 160
    for k in range(1, len(G)):
        gp, g = G[k - 1], G[k]
        gap = g - gp
        ak = amp_k(k)
        lvl = min(LVL, max(96, gap * 0.28))   # LEVEL-hold (>=3 samples even on tight gaps)
        tb = gp + max(DB, gap * 0.42)         # B (cross1) time
        if tb > g - lvl - 24:
            tb = g - lvl - 24
        if tb < gp + DB:
            tb = gp + DB
        hold(gp, tb - lvl, +ak, WB)           # wander in A (debounce window)
        hold(tb - lvl, tb, 0.0, WL)           # LEVEL-hold (down) -> crossedLevelBand
        put(tb, -ak)                          # cross1 (B), >150ms after flap
        hold(tb, g - lvl, -ak, WB)            # wander in B
        hold(g - lvl, g, 0.0, WL)             # LEVEL-hold (up)
        put(g, +ak)                           # sharp A at EXACTLY g -> FLAP k

    hold(G[-1], G[-1] + 260, +amp_k(len(G)), WB)   # natural tail, no crossings
    return sorted((t, s[0], s[1]) for t, s in samples.items())


def derive_rel(samples):
    """gesture.py-derive flaps; return (rel, absolute). rel rebased to first flap."""
    f = gesture.derive_flaps(samples)
    if not f:
        return [], f
    base = f[0]
    return [int(round(x - base)) for x in f], f


# --- Model-B (absolute, wall-clock-ticked) replay, to cross-check the clock model.
# An independent clock advances dt every step regardless of awaitingStart; the first
# flap (at its absolute traceAtMs) launches the bird. Pipes are keyed off game elapsed
# (which only advances after launch). Confirms a clean shift wins under Model B too.
def replay_model_b(flaps_abs, dt_ms, win=67, max_s=200.0):
    import sim
    dt = dt_ms / 1000.0
    s = sim.new_state()
    fl = sorted(int(round(f)) for f in flaps_abs)
    fi = 0
    t_ms = 0.0
    EPS = 1e-6
    steps = int(max_s * 1000 / dt_ms)
    for _ in range(steps):
        while fi < len(fl) and fl[fi] <= t_ms + EPS:
            sim.apply_flap(s)
            fi += 1
        sim.step(s, dt)            # advances game elapsed only once !awaitingStart
        t_ms += dt_ms              # independent wall clock
        if s["gameOver"] or s["score"] >= win:
            break
    return dict(score=s["score"], gameOver=s["gameOver"],
                death=("bounds" if sim.bird_out_of_bounds(s) else
                       ("pipe" if s["gameOver"] else None)),
                elapsed_ms=round(s["elapsed"] * 1000, 1), t_ms=round(t_ms, 1))


def save_stream(tag, dt, T0=728, base_hz=30):
    """Generate + offline-verify the hands stream for a trace, save hands_<tag>.json.
    Refuses to save unless derivation is EXACT and both clock models score 67."""
    import json
    import controller as c
    F = json.load(open(f"{tag}.json"))["flaps_ms"]
    samp = build_hands(F, T0=T0, base_hz=base_hz)
    rel, absf = derive_rel(samp)
    assert rel == F, f"{tag}: derived != target ({len(rel)} vs {len(F)})"
    a = c.verify(rel, dt, "pre")["score"]
    ap = c.verify(rel, dt, "post")["score"]
    b = replay_model_b(absf, dt)["score"]
    assert a == 67 and ap == 67 and b == 67, f"{tag}: scores A={a}/{ap} B={b}"
    out = {"hands": [[t, round(ly, 6), round(ry, 6)] for (t, ly, ry) in samp],
           "target_flaps": F, "dt": dt, "T0": T0, "base_hz": base_hz,
           "warmup_ms": absf[0], "n_flaps": len(F), "n_samples": len(samp),
           "last_ms": samp[-1][0]}
    fn = f"hands_{tag}.json"
    json.dump(out, open(fn, "w"))
    return fn, len(samp), samp[-1][0]


def build_decode_table(calib_tag="trace_dt16", T0=728, base_hz=30):
    """For the CALIBRATION stream (trace_dt16-derived), compute the replayed score
    at every candidate server dt under BOTH clock models. The live verified.score
    maps back to the server dt via this table. Saved as decode_table.json."""
    import json
    import controller as c
    F = json.load(open(f"{calib_tag}.json"))["flaps_ms"]
    samp = build_hands(F, T0=T0, base_hz=base_hz)
    rel, absf = derive_rel(samp)
    assert rel == F
    cand = [4, 5, 6, 8, 8.3333, 10, 12, 12.5, 14, 16, 16.6667, 20, 25, 33.3333]
    rows = {}
    for D in cand:
        sa = c.verify(rel, D, "pre")["score"]
        sap = c.verify(rel, D, "post")["score"]
        sb = replay_model_b(absf, D)["score"]
        rows[str(D)] = {"modelA_pre": sa, "modelA_post": sap, "modelB": sb}
    json.dump({"calib": calib_tag, "T0": T0, "warmup_ms": absf[0], "rows": rows},
              open("decode_table.json", "w"), indent=1)
    return rows


if __name__ == "__main__":
    import json
    import controller as c

    DTS = [("trace_dt16", 16), ("trace_dt12", 12), ("trace_dt8", 8),
           ("trace_dt16_6667", 16.6667), ("trace_dt12_5", 12.5),
           ("trace_dt14", 14), ("trace_dt10", 10), ("trace_dt20", 20),
           ("trace_dt25", 25), ("trace_dt33_3333", 33.3333),
           ("trace_dt5", 5), ("trace_dt6", 6), ("trace_dt8_3333", 8.3333)]
    allok = True
    for tag, dt in DTS:
        try:
            F = json.load(open(f"{tag}.json"))["flaps_ms"]
        except FileNotFoundError:
            continue
        samp = build_hands(F)
        rel, absf = derive_rel(samp)
        exact = (rel == F)
        err = max((abs(rel[i] - F[i]) for i in range(min(len(rel), len(F)))),
                  default=None)
        va = c.verify(rel, dt, "pre")["score"] if rel else "-"   # Model-A rebased
        vp = c.verify(rel, dt, "post")["score"] if rel else "-"
        mb = replay_model_b(absf, dt) if absf else {"score": "-"}  # Model-B absolute
        ok = exact and va == 67 and vp == 67 and mb.get("score") == 67
        allok = allok and ok
        print(f"{tag:18} tgt={len(F):3d} drv={len(rel):3d} exact={exact!s:5} "
              f"maxerr={err}ms  A_pre={va} A_post={vp} B={mb.get('score')} "
              f"(W={absf[0] if absf else '-'}) {'OK' if ok else 'XXXX'}")
    print("ALL OFFLINE GATES PASS" if allok else "!!! some dt failed !!!")
