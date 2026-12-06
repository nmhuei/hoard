# Homework — ConsoleBreak

**Flag:** `NHNC{y0u_c4nt_di4g0n4l1z3_y0ur_w4y_0ut_0f_h0m3w0rk_da07e11d33b54e46b3076f736e5020ab}`

## 1. Solve script
`writeup/submission/solve/solve.py` (curated copy of the winning
`solve/attempt-codex-01/solve_endpoint.py`; the exact script that captured the flag).

Usage: `python3 solve.py --host <host> --port <port>` (or `--local` against an extracted `chall`
binary for offline testing).

## 2. TL;DR (≤100 words)

`chall`'s `blend <shift>` matrix op doesn't bound-check `shift` for `1x1` inputs, so
`Y=[[3e89]]` + `blend 3` writes out of bounds into the adjacent heap object — the hidden secret
2x2 matrix `A=[[a,b],[c,d]]` — setting `b` to a known value. The service then leaks
`trace=a+d` and `bc=b*c` while emitting a matrix-power ($A^n$) encrypted token. With `b` known,
`c=bc/b` is exact, leaving only a single bounded random eigenvalue-split scalar to brute-force;
the matching split decodes 32 printable bytes, which is submitted back for the flag.

## 3. Model + time
GPT-5.5 via Codex CLI (`attempt-codex-01`), single attempt — binary recon (radare2/objdump) +
protocol probing + oracle math + remote exploitation, self-verified with a fresh instance before
handoff (~one solve session).

## 4. Steering / prompts
None — autonomous solve. Standard workspace solve-loop prompt (read handout, run untrusted binary
only inside the sandbox, self-verify via the nonce gate before reporting a flag).
