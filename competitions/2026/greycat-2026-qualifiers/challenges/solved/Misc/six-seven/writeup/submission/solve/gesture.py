"""Exact port of gesture.js GestureInterpreter -> derives FLAP TIMES from a
`hands` sample stream, the way the server does on verify.

Server reconstructs each hands message {leftY,rightY,handCount} into two hand
anchors fed to GestureInterpreter.process(hands, now) with now = the sample's
traceAtMs. resolveHands (handCount>=2) takes hands[0] as side0/leftY and hands[1]
as side1/rightY *by order* (x is irrelevant: it's only used as a constant per
side, so movement = |dY|). delta = handHeight(left) - handHeight(right)
= (1-leftY) - (1-rightY) = rightY - leftY.

A flap fires on the 2nd band-crossing of an A->level->B->level->A oscillation;
the flap TIME = the sample's traceAtMs at which crossCount reaches 2.

This module is the source of truth for what the server will derive. Validate the
hands generator against it offline, then never trust an untested waveform.
"""

CFG = dict(crossThreshold=0.08, minCrossesPerFlap=2, trackingGraceMs=420,
           anchorSmoothing=0.45, fastAnchorSmoothing=0.72,
           fastMovementThreshold=0.075, jumpDebounceMs=150, levelResetMs=360)

# fixed x per side (only y carries signal); value is irrelevant to derivation
SIDE0_X, SIDE1_X = 0.814, 0.254


def derive_flaps(samples, cfg=CFG):
    """samples: iterable of (traceAtMs, leftY, rightY[, handCount]). Returns the
    list of derived flap times (ms) -- the `now` at which each flap fired.

    Faithful to GestureInterpreter.process for the handCount>=2 path (we always
    send 2 hands). smoothAnchor smooths each side's (x,y); movement uses the
    SMOOTHED previous vs the RAW new sample (per the JS)."""
    ct = cfg["crossThreshold"]
    minc = cfg["minCrossesPerFlap"]
    aS = cfg["anchorSmoothing"]
    faS = cfg["fastAnchorSmoothing"]
    fmt = cfg["fastMovementThreshold"]
    jdb = cfg["jumpDebounceMs"]
    lrst = cfg["levelResetMs"]
    fast = max(aS, faS)

    prev_state = "NEUTRAL"
    crossed = False
    cross = 0
    last_jump = -1e18
    level_at = None
    sm = [None, None]            # smoothed (x,y) per side, None until first seen
    flaps = []

    def smooth(idx, x, y, now):
        prev = sm[idx]
        if prev is None:
            sm[idx] = (x, y)
            return sm[idx]
        mv = ((x - prev[0]) ** 2 + (y - prev[1]) ** 2) ** 0.5
        k = fast if mv >= fmt else aS
        sm[idx] = (prev[0] + (x - prev[0]) * k, prev[1] + (y - prev[1]) * k)
        return sm[idx]

    for s in samples:
        now = s[0]
        ly, ry = s[1], s[2]
        la = smooth(0, SIDE0_X, ly, now)
        ra = smooth(1, SIDE1_X, ry, now)
        # delta = handHeight(left) - handHeight(right) = (1-la.y) - (1-ra.y)
        delta = (1 - la[1]) - (1 - ra[1])
        if delta > ct:
            state = "LEFT_HIGH"
        elif delta < -ct:
            state = "RIGHT_HIGH"
        else:
            state = "LEVEL"

        if state == "LEVEL":
            if level_at is None:
                level_at = now
            if prev_state != "NEUTRAL":
                crossed = True
            if now - level_at > lrst:
                prev_state = "NEUTRAL"
                crossed = False
                cross = 0
            continue

        level_at = None
        if prev_state != "NEUTRAL" and state != prev_state and crossed:
            debounce_remaining = max(0.0, jdb - (now - last_jump))
            if debounce_remaining <= 0:
                cross += 1
            else:
                cross = 0
            if cross >= minc:
                flaps.append(now)
                last_jump = now
                cross = 0
        crossed = False
        prev_state = state

    return flaps


if __name__ == "__main__":
    import math
    # sanity vs a sine wave (same shape gesture_sim used: freq 1Hz amp 0.12)
    B0, B1 = 0.46664, 0.45123
    AMP, FREQ = 0.12, 1.0
    for fps in (10, 12, 15, 30):
        for dur in (70, 95):
            n = int(dur * fps)
            samp = []
            for i in range(n):
                t = i / fps * 1000.0
                s = math.sin(2 * math.pi * FREQ * (t / 1000.0))
                samp.append((t, B0 - AMP * s, B1 + AMP * s))
            f = derive_flaps(samp)
            print(f"sine fps={fps:2d} dur={dur}s -> {len(f)} flaps "
                  f"(first {[round(x) for x in f[:3]]}, last {[round(x) for x in f[-3:]]})")
