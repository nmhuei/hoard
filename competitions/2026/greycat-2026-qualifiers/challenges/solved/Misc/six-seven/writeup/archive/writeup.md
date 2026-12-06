---
title: "67 (six-seven) — Misc"
date: "2026-05-31"
---

# 67 (six-seven) · misc · 951 pts

**Flag:** `grey{676676767676767_0110_0111_0110_0111_736978736576656E}`

## Challenge

> Can you 67 on a merry christmas?

A Flappy-Bird game served over WebSocket. Score 67 pipes passed to receive the
flag. Connection: `wss://six-seven.challs.thinkerpal.me:36767/ws` (also mirrored
on `wss://six-seven.chal.zip/ws`).

The handout contains the full front-end source: `app.js`, `shared_game-core.js`,
`shared_frontend-client.js`, and `src_gesture.js`. The server is not distributed,
but `shared_game-core.js` is explicitly shared (same file used for both the
client-side preview and the server-side verification replay).

## Recon

**Protocol (app.js + README):**

- On load, the client opens a WebSocket and receives a `welcome` message
  containing game config and constants.
- `clientSim:true` means the client runs the physics locally for display; the
  server does NOT simulate the game in real time. Instead, it records every
  message (flaps, hand samples, video frames, snapshots) during the session, and
  on `finish` it **replays the recorded flap trace** through `game-core.js` at a
  fixed server-side `VERIFY_DT_MS` and returns `verified{valid,won,flag,score}`.
- The config broadcast on welcome (confirmed via live probe): `winScore 67`,
  `verifyScoreThreshold 50`, `clientSim true`, `space67Keyboard false`,
  `snapshotChallenges{minRequired:10, deadlineMs:1200}`,
  `videoVerify{minFrames:80, minValidFrames:70, minAverageFps:4}`.

**Game physics (shared_game-core.js):**

Semi-implicit Euler, one step per `VERIFY_DT_MS`:

```
elapsed  += dt
velocity += gravity * dt        // gravity = 1180
birdY    += velocity * dt
```

`applyFlap` SETS `velocity = flapImpulse = -405` (not an impulse delta).
From rest this peaks at `405^2 / (2*1180) = 69.5 px` of rise.
Pipe gap is 168 px, bird diameter 36 px -> the usable window above/below centre
is +/-66 px. First pipe scores at ~4.13 s, then every 1.42 s; reaching score 67
takes ~98 s of simulation time.

**Input mode (app.js, `space67Keyboard:false`):**

The server is in **camera mode**. The `space67Keyboard` flag is `false`, meaning
explicit `{type:flap}` events are controlled by gesture detection, not the
keyboard. The server runs `src_gesture.js`'s `GestureInterpreter` on the `hands`
stream to **derive** the flap times, then replays those derived flaps -- not any
explicit `{type:flap}` messages the client sends.

## Vulnerability / Key Insight

This challenge has five nested layers. Each layer is a general technique worth
internalising.

### Layer 1 — Anti-cheat gate ladder (revealed incrementally)

The server gate-checks every session before returning `verified`. Gates are only
surfaced at `finish` time, meaning each run's 100-second wall-clock cost must be
paid before you learn whether a gate failed. The gates, in order discovered:

1. **Snapshot 1200 ms deadline (bandwidth race).** The server sends periodic
   `snapshot_challenge` messages; each must be answered with a hand image within
   1200 ms. On a degrading mirror with 2-8 s round-trips, 0 snapshots were
   accepted. Fix: use a low-latency endpoint, pause video/hands traffic
   immediately on receiving a challenge, and reply with the cleared pipe.
   Confirmed: snapshot round-trips dropped to 13-73 ms on the healthy mirror.

2. **Snapshot image must be the full 800x560 px.** The server re-runs MediaPipe
   `hand_landmarker` (float16 model, same as the client) on every submitted
   image. Downscaled 400 px images were content-rejected (not deadline-missed)
   even at 93 ms round-trip. Only 800 px was confirmed detectable.

3. **Video frames must be byte-unique.** Cycling a 24-frame pool caused
   byte-identical frames every 24 steps, triggering a "frozen or duplicated"
   1008 close. Fix: add per-frame Gaussian noise + random brightness + random
   pixel translation.

4. **Video frames must contain two detectable hands.** The server also runs
   hand detection on the video stream. Pure noise frames passed the entropy gate
   but closed 1008 "both hands weren't visible in enough frames". Fix: start
   from a real two-hand 800 px photo and apply per-frame jitter rather than
   generating noise from scratch.

5. **Hands must move (gesture detection on video).** After all the above gates
   passed, the server returned `valid:false, antiCheat.lastHeuristic:"explicit-
   flap"` with the message "camera runs must derive flaps from hand samples;
   explicit flap events are not trusted." This is the core discovery.

### Layer 2 — Camera mode: explicit flaps are ignored

The server ignores every `{type:flap}` message in camera mode (`space67Keyboard:
false`). Instead, it runs `GestureInterpreter` (from `src_gesture.js`) on the
`hands` stream and **derives** the flap times from the reported `leftY`/`rightY`
values. The derived flap timestamps are then fed to the game-core replay.

This is a confounded anti-cheat design: the expected (human) client uses the
webcam to both drive the gesture detection and produce the video anti-cheat
stream. A bot that fakes explicit flaps is blocked at the source -- the server
simply never consumes them.

**General technique:** when a server processes two different streams from the
same logical source (here: `hands` for game input and `video_frame` for
anti-cheat), and one stream is authenticated/derived while the other is accepted
verbatim, the verbatim channel is the attack surface. Here, the `hands` stream
is the authenticated one -- the server trusts only what the gesture interpreter
derives from it.

### Layer 3 -- Gesture state machine (src_gesture.js)

`GestureInterpreter` computes `delta = handHeight(left) - handHeight(right)`
which expands to `delta = rightY - leftY` (since `handHeight(a) = 1 - a.y`).

State machine:
- `delta > 0.08` -> `LEFT_HIGH`
- `delta < -0.08` -> `RIGHT_HIGH`
- otherwise -> `LEVEL`

A flap fires on the completing sample of an `A -> LEVEL -> B -> LEVEL -> A`
cycle (where A and B are opposite HIGH states). Specifically, it fires when
`crossCount` reaches `minCrossesPerFlap = 2`, at the `traceAtMs` of that
sample. Key config (all confirmed via the live `welcome` message):

```
crossThreshold:       0.08
minCrossesPerFlap:    2
anchorSmoothing:      0.45   (IIR coefficient, slow movement)
fastAnchorSmoothing:  0.72   (IIR coefficient, fast movement >= 0.075)
jumpDebounceMs:       150    (cross1 must land >150ms after previous flap)
levelResetMs:         360    (in LEVEL >360ms -> state resets to NEUTRAL)
```

The smoothing is an IIR filter: each step, `smoothed = prev + (raw - prev) * k`
where `k` is 0.72 for large movements and 0.45 for small ones. The **smoothed**
delta is what the state machine reads. This matters for deriving flap times.

Critical sub-details discovered empirically:
- `crossedLevelBand` is only set when `previousState != NEUTRAL` and the current
  sample is `LEVEL`. A single `LEVEL` sample transitioning out of a HIGH state
  does not bring the IIR-smoothed delta fully inside +-0.08 (from +-0.24 raw,
  one IIR step at k=0.72 only reaches ~+-0.08, barely at the boundary). You must
  hold LEVEL for several samples to let the smoothed delta settle clearly inside
  the band.
- Debounce: if `cross1` (the first crossing of a pair) lands within 150 ms of
  the previous flap, `crossCount` is reset to 0 instead of incremented. This
  caused dropped flaps on tight 304 ms inter-flap gaps.

### Layer 4 -- Open-loop brittleness and exact timing

The server's replay is **open-loop**: it replays a fixed sequence of flap times
through the physics at a fixed `VERIFY_DT_MS`, with no feedback. The physics is
only neutrally stable: a -405 velocity impulse produces a 69.5 px rise in a
132 px safe window (the 168 px gap minus bird diameter). Sensitivity analysis
(via `optimize.py`, which tested 0/960 traces as dt-robust across the candidate
grid) shows that **+-4 ms of per-flap timing jitter is enough to collapse the
score from 67 to ~12**.

This means no jitter-tolerant schedule exists. The hand motion must derive the
flap times **exactly** -- not approximately. The only way to guarantee this is
to control the exact `traceAtMs` of the completing A-sample for each flap.

**Exact-crossing placement:** In the designed hand stream, each cycle places the
completing A-sample at an exact integer millisecond matching the target flap
time. The IIR smoothing operates on all the intermediate samples (the wander and
holds) but the critical sample -- the one that fires the flap -- is placed at
the exact integer target with a large clean amplitude, so the smoothed delta at
that moment is unambiguously `LEFT_HIGH` regardless of what happened before.
The derived flap time is therefore deterministic: it equals the `traceAtMs` of
that A-sample, which is exactly the integer target. Maximum derivation error
across all cycles: 0 ms.

### Layer 5 -- dt calibration via the score oracle

The server's `VERIFY_DT_MS` was unknown (staging used 16 ms; production was
unspecified). Because the flap timing is open-loop and the replay step size
directly controls how the physics integrates, the same flap schedule scores
differently at different `dt` values. `verified.score` is returned even on a
losing run, making it a **calibration oracle**: send one hand stream, read the
score, and use a pre-computed decode table to identify the server's `dt`.

The decode table (computed offline by replaying the calibration stream at every
candidate dt under two clock models):

| verified.score (run9, calib=dt16 trace) | server VERIFY_DT_MS |
|---|---|
| 67 | 16 (win directly) |
| 28 | 14 |
| **21** | **16.6667 (1000/60, 60 fps)** |
| 13 | 12.5 |
| 9 | 12 |
| 7 | 10 |
| 4 | 8 or 8.3333 |

Run9 returned `score:21` -> server `VERIFY_DT_MS = 16.6667 ms` (1/60 s per
step, i.e. the game simulates at 60 fps). The offline model reproduced the live
21 exactly under `Model-B` (absolute wall-clock replay), confirming the clock
model.

### Natural motion gate

Run8 closed with 1008 "Hand positions looked too repetitive. Use natural live
hand movement." The original square-wave oscillation (three values: A, LEVEL, B
cycling mechanically) was recognised as robotic.

Fix in `generate.py`: the holds are replaced with a **tapered wander** -- a
sinusoidal envelope (sin(pi*u)) that tapers to zero at both ends of each hold
window. This produces large, organic-looking movement in the middle of each hold
while returning to the clean nominal value right before each critical crossing
sample. Additionally: per-cycle amplitude breathing, a slow common drift on both
hands (which does not affect delta), and per-sample Gaussian tremor. The 3330
samples in the stream have ~2980 distinct position pairs. The hand-detection
margin was verified locally: detectable with up to 157 px shift, peak used ~119 px.

## Exploitation

### Step 1: Build the gesture interpreter port

`solve/gesture.py` is an exact Python port of `src_gesture.js`'s
`GestureInterpreter`, handling the `handCount >= 2` path. Given a list of
`(traceAtMs, leftY, rightY)` samples, it returns the derived flap times (ms).

Key implementation note: the IIR filter (`smooth`) tracks the SMOOTHED previous
position vs the RAW new sample, matching the JS exactly. Movement is computed as
Euclidean distance of the raw new vs the smoothed previous (not raw vs raw), and
this determines whether `k = 0.72` (fast) or `k = 0.45` (slow) applies.

At amplitude 0.12, every transition has movement >= 0.12 >> 0.075 threshold, so
the fast coefficient 0.72 always applies. This eliminates the factor ambiguity.

### Step 2: Plan the winning flap schedule

`solve/controller.py` implements a closed-loop deadband tracker that, given a
plan dt, outputs a winning flap schedule for that dt. Run for each candidate dt:

```python
flaps, info = controller.plan(plan_dt_ms=D)
# info["score"] == 67 for a valid trace
```

The resulting `flaps_ms` list (relative times, `flaps[0] = 0`) is saved as
`trace_dtD.json` for each candidate dt. Worst-case clearance across 67 pipes is
~31 px at plan dt = 2 ms.

### Step 3: Build the hand stream (generate.py)

`solve/generate.py` converts a target flap schedule `F` into a hand sample
stream. Each flap `F[k]` corresponds to one oscillation cycle:

```
[warm-up in A] -> [LEVEL hold ~110ms, delta settles] -> B sample (cross1)
-> [hold in B] -> [LEVEL hold ~110ms] -> A sample at EXACTLY F[k]+T0 (cross2 = FLAP k)
```

Where `T0 = 728 ms` is the warmup offset. The LEVEL holds are long enough
(~3-4 samples at 30 Hz) for the IIR-smoothed delta to clearly enter the +-0.08
band, ensuring `crossedLevelBand` is set when the state machine needs it.

The debounce constraint (cross1 must land >150 ms after the previous flap) is
respected: cross1 is placed at `max(prev_flap + 160ms, ...)`, which is safe even
on the minimum ~304 ms inter-flap gaps.

The resulting stream is a clean time-shift of `F`: derived flaps `F'` satisfy
`F'[k] = T0 + F[k]`, which is a pure shift. Both replay clock models (rebased
and absolute) produce a winning score when given `F'`.

Offline verification (all candidate dts pass):
```
trace_dt16_6667  tgt=160 drv=160 exact=True maxerr=0ms  A_pre=67 A_post=67 B=67  OK
trace_dt16       tgt=159 drv=159 exact=True maxerr=0ms  A_pre=67 A_post=67 B=67  OK
...
```

Natural motion is added in `off_sides()` and `hold()`: tapered sinusoidal wander
within the hold windows, per-cycle amplitude variation, slow common-mode drift,
and per-sample Gaussian tremor -- all while keeping the crossing samples clean.

### Step 4: Calibration run (run9)

Send the dt=16 hand stream. All 16 snapshot challenges were accepted (turns
13-55 ms). The server returned:

```json
{"verified": true, "valid": false, "score": 21, "won": false,
 "antiCheat": {"level": "disabled"}}
```

Score 21 maps uniquely to `VERIFY_DT_MS = 16.6667 ms` in the decode table.
Anti-cheat was `disabled` (all gates passed; the server revealed this after
passing the natural-motion gate).

### Step 5: Final run (run10)

Load `hands_trace_dt16_6667.json` (the pre-built stream for dt=16.6667) and
replay. Result at wall-clock 125 s:

```json
{"verified": true, "valid": true, "score": 67, "claimedScore": 67,
 "won": true, "flag": "grey{676676767676767_0110_0111_0110_0111_736978736576656E}"}
```

All 15 snapshot challenges accepted. The entire anti-cheat block read
`level:"none"`.

### Final solve script

The solve is driven by `player.py` (the real-time WebSocket client) using a
pre-built hand stream from `generate.py`. The two live commands were:

```bash
# Calibration run (run9)
python player.py --connect \
  --url wss://six-seven.challs.thinkerpal.me:36767/ws \
  --hands-file hands_trace_dt16.json \
  --target-snaps 12 --max-run 120 --log run9.log

# Read verified.score=21 -> decode -> dt=16.6667

# Final run (run10)
python player.py --connect \
  --url wss://six-seven.challs.thinkerpal.me:36767/ws \
  --hands-file hands_trace_dt16_6667.json \
  --target-snaps 12 --max-run 120 --log run10.log
```

The key portion of `player.py` -- the hands loop that encodes the winning
schedule into the WebSocket stream with no explicit flaps:

```python
# player.py (hands_loop excerpt -- the actual solve mechanism)
async def hands_loop():
    # Real-time scheduler over the DESIGNED hands stream. Each sample carries
    # its designed traceAtMs (the gesture clock the server derives flaps from);
    # we emit it once wall-clock reaches that time. The server uses traceAtMs
    # (not arrival), so a snapshot pause only DELAYS sends -- derivation stays exact.
    idx = 0
    n = len(hands_stream)
    while not stop.is_set() and idx < n:
        now_el = el_ms()
        burst = 0
        while idx < n and hands_stream[idx][0] <= now_el and burst < 24:
            t_at, ly, ry = hands_stream[idx]
            await send_json({
                "type": "hands", "leftY": ly, "rightY": ry, "handCount": 2,
                "clientTime": now_ms(), "traceAtMs": int(t_at),
            })
            idx += 1
            burst += 1
        await asyncio.sleep(0.008)
    # ... tail hold, no crossings
```

The complete pipeline (gesture.py + generate.py + player.py) lives in
`solve/`. The pre-built hand streams are `hands_trace_dt*.json`.

## Flag & lesson

`grey{676676767676767_0110_0111_0110_0111_736978736576656E}`

The flag decodes thematically: `676676767676767` is the "67" pattern in mixed
digits; `0110_0111` is the ASCII binary for '6' and '7'; `736978736576656E` is
the ASCII hex encoding of the string "sixseven" (final E uppercase).

**Why it worked:** the challenge's anti-cheat designed for humans (derive flaps
from camera, prove you moved your hands) created an invertible channel. Because
the server runs the same deterministic gesture interpreter on the `hands` stream
as the client does on the webcam feed, and because `traceAtMs` is
client-controlled, we could engineer a `hands` stream that causes the interpreter
to emit flaps at precisely the right times -- zero timing error by construction.
The core technique is **signal engineering through an adversary's own processing
pipeline**: instead of bypassing the gesture interpreter, we fed it an input
designed so that its own output is exactly what we want.

The secondary lesson is **score-as-oracle calibration**: whenever a server
replays a recorded input at an unknown fixed timestep and returns the result, the
result can be used as a hash of the internal parameter. A pre-computed lookup
table inverts it in one shot, requiring only one calibration round-trip before
the final winning run.
