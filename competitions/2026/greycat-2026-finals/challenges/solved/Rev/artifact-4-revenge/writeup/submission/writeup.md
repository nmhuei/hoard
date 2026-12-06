# artifact-4-revenge — Rev

**Flag:** `grey{vm_1s_r34lly_n0+_th4t_h4rd}`

## 1. Solve script

`writeup/submission/solve/solve_remote.py` — fires one TCP connection per flag byte; `solve.py` is the offline self-test that verifies the payload against a local `chal.py` with a chosen test flag.

## 2. TL;DR (≤100 words)

`chal.py` runs a custom 256-byte VM that normalises input by subtracting `0x20` per byte. Because the subtraction wraps modulo 256, encoding a target byte `b` as `(b+0x40)&0xff` survives two normaliser passes intact. The exploit sends a first line whose saved frame returns to the input prompt with `r6=0` and plants a raw `0x60` at `MEM[0]`; the second line (16 printable bytes) becomes `F0 07 06 08` at `pc5c` after one normalisation, triggering a no-call second normaliser pass that lands on double-normalised stub code printing `FLAG[j]` — leaking the remote flag byte-by-byte.

## 3. Model + time

GPT-5.5 Pro (handoff after 30+ Codex attempts mapped every blocker). Total wall-clock from first triage to remote flag: approximately 3 days of iterative Codex exploration + one GPT-5.5 Pro handoff session that found the double-normalization primitive and produced `solve.py` / `solve_remote.py`. The remote flag was captured and reproduced twice by the orchestrator running `solve_remote.py` from inside the Docker sandbox.

## 4. Steering / prompts

The decisive steering moment was a strategy redirect in the README after ~30 Codex attempts: "STOP grinding local byte-oracle analysis — this is REV+PWN, the flag is REMOTE-ONLY. The local `grey{fa…` is a decoy." The handoff to GPT-5.5 Pro was then made with a full summary of every known blocker and the one near-miss (the old double-normalization wall that died because `pc44` preserved the wrong return byte). GPT independently discovered that returning through `pc48` instead of `pc44` gives `r6=0` and therefore the no-call normaliser epilogue pops from `MEM[0]` — the missing piece. No further human steering was required.
