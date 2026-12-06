# Homework  ·  ConsoleBreak · 500 pts

## Challenge

**Remote:** `http://chal3.teagod.tech:8000/`

Bro's trying to use his homework to make a challenge.

## Handout

- `chal.zip`

## Analysis

- `chall` is a static amd64 PIE that builds a hidden `2x2` Boost decimal matrix and asks for matrix input plus an operation. The `blend` operation accepts a shift and, for `1x1` matrices, can write out of bounds from `Y[0]` into the hidden matrix.
- Heap debug output shows `Y[0] -> A[0][1]` is `slot_delta=3`; using `X=0`, `Y=3e89`, `blend 3` overwrites `A[0][1]` and passes the hidden calculation check.
- After the check, the service prints enough matrix-power oracle data to recover the one-time `T` token. `solve/attempt-codex-01/solve_endpoint.py` parses `n`, `a_plus_d`, `bc`, and `C`, searches the hidden diagonal split range, sends the recovered token, and prints the instance flag.
- Current self-verified instance flag is `NHNC{y0u_c4nt_di4g0n4l1z3_y0ur_w4y_0ut_0f_h0m3w0rk_da07e11d33b54e46b3076f736e5020ab}`.
