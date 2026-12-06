# 67  ·  Misc

## Challenge

> Can you 67 on a merry christmas?

Endpoints (all mirrors, same server/config — pick healthiest):
- `wss://six-seven.challs.thinkerpal.me:36767/ws` (fresh mirror, 2026-05-31)
- `wss://six-seven.chal.zip/ws` (port 443)
- `wss://gh.jloh02.dev:36767/ws` — BEING RETIRED / DEGRADING (snapshot round-trips 2–8s, blows 1200ms deadline)

## Handout

```
handout/
├── app.js
├── dist-six-seven.zip
├── shared_frontend-client.js
├── shared_game-core.js
├── src_gesture.js
└── styles.css
```

## Analysis

Flappy-Bird WebSocket game controlled by a webcam "67" hand gesture; reach WIN_SCORE = 67 pipes to get the flag. Physics (`shared/game-core.js`) runs on client (`clientSim:true`) AND server. On game-over with score > verifyScoreThreshold(50) the client sends `finish{score}`; the server **replays the recorded flap trace** through game-core, runs anti-cheat (video frames + snapshot challenges), and returns `verified{valid,won,flag,score,antiCheat}`.

- Flaps are derived by the server running `gesture.js` on the `hands` stream — explicit `{type:flap}` messages are IGNORED. Hands/video/snapshots are the anti-cheat layer only.
- Server config (from `welcome`): verifyScoreThreshold 50, winScore 67, antiCheatEnabled, clientSim true; videoVerify minFrames 80 / minValidFrames 70 / minAverageFps 4; snapshotChallenges minRequired 10 / deadlineMs 1200 / maxMissingHandRatio 0.2; snapshotLandmarks mode required / maxAnchorDelta 0.1.

## Dead ends
- Naive `finish{67}` with no frames — server closes 1008 "Not enough camera frames" (need >=80 video frames).
- Flat/skin-tone/gray video frames — fail "unreadable"; video "valid" gate is an ENTROPY heuristic (noise PASSES), not hand detection. Width must be >=320 too.
- Noise / fake images for snapshot replies — REJECTED; snapshots need REAL hands (MediaPipe hand_landmarker, server's float16 model) AND claimed leftY/rightY matching detected anchor within 0.1.
- Heavy/large video-frame flood — starves the WS write buffer so snapshot replies miss the 1200ms deadline → generic "Keep both hands visible" rejection. Keep video small + low-rate.
- `trace_candidate.json` (greedy planner, robust_ok:false) — not confirmed dt-robust; server stepping model was NEVER calibrated, so no trace was verified to score 67 on the server.
- Explicit `{type:flap}` messages are IGNORED by the server; it runs `gesture.js` on the `hands` stream to DERIVE flaps, then replays those through game-core. Generic 1Hz oscillation derived ~94 flaps at meaningless times → bird crashed → score 0.
- run8 (natural-motion v0 = pure square): all snapshots accepted, full stream delivered, but server CLOSED 1008 "Hand positions looked too repetitive. Use natural live hand movement."
