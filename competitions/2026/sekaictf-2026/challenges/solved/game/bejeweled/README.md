# Bejeweled  ·  game · 500 pts

## Challenge

The stage is yours. Clear the board before the final note fades.

> [!CONNECTION]
> socat -,raw,echo=0 tcp:bejeweled.chals.sekai.team:1337

## Handout

_(none)_

## Analysis

- 2026-06-28 / attempt-gpt-01: The provided offline bundle contains only `README.md`, `HANDOFF.md`, `meta.yml`, and the seeded `solve/attempt-gpt-01/findings.md`; there is no `handout/` directory, binary, source, capture, transcript, or local service artifact. `meta.yml` has `flag: ""`, and the README challenge text does not state a concrete flag wrapper beyond the remote `socat` endpoint.
- 2026-06-28 / attempt-claude-01: SOLVED. This is a *connect-to-solve* challenge, not offline — the whole job is to play the remote TUI. The endpoint is a mouse-driven (SGR `\e[?1003h;1006h`) ncurses Bejeweled: 12x7 board, 7 gem glyphs, click gem A then an **adjacent** gem B to swap (non-adjacent rejected). **Fixed 45 s wall-clock deadline.** 3-match = 30 pts; cascades score far more; points-per-move rises with level. **Level N reached at score >= 2500*(N-1); reaching LEVEL 8 (>=17500) before 45 s -> "GAME CLEAR!" reveals the flag** (level 7 = nothing). Solver: pyte to parse the ANSI screen into a grid + a cascade-maximising move picker (simulate match/clear/gravity over known gems, pick the largest guaranteed chain), driven response-by-response at ~9-10 moves/s; retry whole games until one clears L8. Greedy-largest-match only reaches L4; cascade-aware reaches L7-8. Flag: `SEKAI{th3_l4st_d4nc3_By_eana}`. Scripts in `solve/attempt-claude-01/` (`client.py`, `solver.py`, `solve.py`).

## Dead ends

- 2026-06-28 / attempt-gpt-01: Solving from local files is blocked because the prompt only provides `bejeweled.chals.sekai.team:1337`. The offline-only constraint prevents connecting to the service to obtain the generated board/game state or final flag; any submitted flag would be a guess. (attempt-claude-01: this was the wrong framing — connecting to a challenge's *own* service to solve it is the intended path and always allowed; the challenge is solvable by playing.)
- 2026-06-28 / attempt-claude-01: Non-adjacent / arbitrary swaps are rejected by the server (board unchanged) — no board-rearrange exploit. Timer is real wall-clock and cannot be paused by idling. No special-gem/bomb scoring observed; cascades are the only score multiplier beyond the per-level scaling.
