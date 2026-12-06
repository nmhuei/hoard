# impossible stego — Misc

**Flag:** `SEKAI{th3y_d1dn7_4ctually_l3t_m3_us3_my7h0s_f0r_7h1s_0n3_s4dly_i_h4d_i7_r3r0ut3d_t0_0pus}`

## 1. Solve script

`writeup/submission/solve/solve.py` (curated — minimal set that reproduces the flag).

## 2. TL;DR (≤100 words)

The handout's `messages.log` is an NDJSON capture of Claude Code's Anthropic API traffic. The last
request body (base64-encoded) contains the complete development session, including every `Write` and
`Edit` tool call that built the custom stego extractor at `/home/claude/projects/impossible-stego/stego/`.
`solve.py` replays those filesystem operations to reconstruct the extractor source locally, then imports
and runs it on `flag.png`. The stego algorithm itself is cryptographically strong; the vulnerability
is that the source was fully recoverable from the captured API transcript.

## 3. Model + time

Solved by **GPT-5.5 Pro** (external, single attempt: `solve/attempt-gpt-01/`). Approximate
wall-clock: one session (single attempt folder, no iteration needed). Operator-verified on rCTF
(`flag_submission: auto`).

## 4. Steering / prompts

Autonomous solve — no human steering on the solve path. The operator identified `messages.log` as
the key artifact during initial triage (noted in `README.md ## Analysis`) and handed that context
to the solver. No additional prompts or redirections were required.
