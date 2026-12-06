# Blind Devil — Ai

**Flag:** none — no-flag complete-the-task challenge (score submission after solving all 100 cubes)

## 1. Solve script

`writeup/submission/solve/blinddevil_solver.py`

Run against the remote:
```bash
PYTHONPATH=<pydeps>:handout/dist \
  python3 writeup/submission/solve/blinddevil_solver.py \
    --forward-solution-tries --solution-sample 200 \
    --solution-policy adaptive-gated --solution-adaptive-threshold 6 \
    --solution-lookahead-min-probe 440 --solution-lookahead-top 24 \
    --cost-aware-adaptive --cost-aware-extra 1 --cost-min-gain 1 \
    remote
```

The solver reads the team token from `README.md`, handles POW, and submits moves for all 100 cubes.

## 2. TL;DR (≤100 words)

The remote exposes a 6-bit "solved-faces" oracle — near-zero information on a scrambled 2×2 cube. The solver precomputes full 3.67M-state transition and observation tables, then runs a seeded 44-move-chunk fixed probe to collect observation traces and filter the candidate state set. When candidates drop below 5,000, it switches to greedy adaptive probing (maximum expected candidate split). BFS solution attempts are tried against remaining candidates; failures advance the candidate set forward as new evidence. Achieved ~481 avg moves per cube; all 100 cubes completed on the remote, triggering CTFd score submission with no flag string emitted.

## 3. Model + time

- **Harness:** Codex (gpt-5.5 via the `codex` harness)
- **Attempts:** 21 Codex sessions (`attempt-codex-01` through `attempt-codex-21`)
- **Wall-clock:** ~2 days (2026-06-29 to 2026-07-01, backsolving post-event)
- **Blocker:** Remote auth returned `TOKEN failed: authentication unavailable` from attempt-codex-02 through attempt-codex-20; authentication recovered in attempt-codex-21 which completed the 100-cube run

## 4. Steering / prompts

Key human-steering points:

1. **Retraction of attempt-codex-05:** The operator caught a false-positive — the "avg 10.42 moves" selftest was using `solve_known_state` (not the blind oracle). The operator injected an explicit rule: "HONEST ONLY — the selftest MUST probe the masked oracle; seeded-state shortcuts are cheating." This reset the baseline to the true 713 avg.

2. **Timeout-fitness constraint:** After attempt-codex-03 dropped at cube 68 (connection timeout), the operator added an explicit projected-wall-clock gate: "Must fit the per-connection timeout. Projected time at 100ms RTT must be reported and must fit." Every subsequent attempt tracked this.

3. **Adaptive identification pivot:** After attempts codex-09 through codex-11 plateaued at 577 avg (fixed-probe-seed tuning exhausted), the operator steered: "Change the identification method — try adaptive / decision-tree probing instead of a fixed sequence."

4. **Forward-advancement insight:** Attempt-codex-15 introduced not rolling back after a failed solution attempt, instead treating the failure trace as forward evidence — this dropped avg from 514 to 483 and was a key architectural shift, not discovered automatically.
