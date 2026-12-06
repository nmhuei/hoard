# Amazing — Rev — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{es4@pe_wA5_1nev!table}`

## 1. Solve script

`solve/solve.py` — brutes all 10,000 grid positions as LCG seeds, validates via `marshal.loads`, extracts the base64 flag constant from `co_consts`.

## 2. TL;DR — vuln + how to solve (≤100 words)

`challenge.py` is a fake maze game. `hope()` XOR-decrypts a 526-byte embedded blob using an LCG keystream seeded by `(r ^ 2c) * r` (player position), then `marshal.loads` the result and calls it. The flag lives in `co_consts` of the resulting code object as a base64 string. We brute all 10,000 grid cells offline: exactly one position — $(r, c) = (91, 68)$, seed $= 19201$ — yields a valid code object named `escape`. Decode the base64 constant to get the flag. Must run under CPython 3.14 (marshal is version-specific).

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~1 attempt, estimated 10–15 min.

## 4. Steering / particular prompts

Read `hope()` and `rsa_encrypt()` to see past the "RSA" misdirection — it's a plain LCG keystream. Noted `marshal.loads` as a validity oracle. Bruted $100 \times 100$ grid offline rather than playing the game. Checked `co_consts` for base64 strings once a valid code object was found. Ran under Python 3.14 to match the blob's marshal version.
