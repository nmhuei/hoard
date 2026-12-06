# 67  (Misc — 951)

**Flag:** `grey{676676767676767_0110_0111_0110_0111_736978736576656E}`

## 1. Solve script

- `player.py` — real-time WebSocket client that connects to the game, streams the pre-built `hands` samples on their designed `traceAtMs` clock (no explicit flaps), answers snapshot/video anti-cheat challenges, and reads back `verified{score,won,flag}`.
- `generate.py` — converts a target flap schedule into a natural-looking two-hand sample stream, placing each flap's completing crossing sample at an exact integer millisecond (zero derivation error) with tapered sinusoidal wander to pass the natural-motion gate.
- `gesture.py` — exact Python port of the server's `GestureInterpreter` (IIR smoothing + cross-count state machine), used to verify offline that the stream derives the intended flap times.

## 2. TL;DR — vulnerability & solution

A WebSocket Flappy-Bird scored server-side by replaying recorded input. In camera mode the server ignores explicit `{type:flap}` events and instead derives flaps by running a deterministic `GestureInterpreter` on the client-supplied `hands` stream — and `traceAtMs` is client-controlled. We engineered a `hands` stream whose smoothed deltas fire crossings at exact integer milliseconds, making the server derive our winning 67-flap schedule with zero timing error. The open-loop replay is jitter-fragile, and unknown `VERIFY_DT_MS` was recovered via a score-as-oracle decode table (score 21 → 16.6667 ms), then the matching trace won.

## 3. Model & time

Solved with **Claude Opus** — roughly **4–6 hours** end-to-end.

## 4. Steering / prompts (chain-of-thought)

- "Explicit flaps are being ignored — server says `lastHeuristic: explicit-flap`. In camera mode it derives flaps from the `hands` stream, not `{type:flap}`. Stop faking flaps; drive the gesture interpreter instead."
- "Port `src_gesture.js` exactly (IIR smoothing, cross-count, debounce) so we can predict derived flap times offline before burning another 100 s live run."
- "The replay is open-loop and ±4 ms of jitter collapses the score — we can't approximate. Place each flap's crossing sample at the exact integer target millisecond so derivation error is 0."
- "run8 closed 1008 'too repetitive' — the square-wave looks robotic. Add tapered sinusoidal wander/breathing/tremor in the holds but keep the crossing samples clean."
- "We don't know the server `dt`. Treat `verified.score` as an oracle: send the dt16 trace, read the score, and invert it via the precomputed decode table — 21 means 16.6667 ms, so send the dt16.6667 trace to win."
