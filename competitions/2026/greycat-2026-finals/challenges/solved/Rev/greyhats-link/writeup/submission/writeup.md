# Greyhats Link — Rev

**Flag:** `grey{i_love_luanear_algebra_8b027014-aaed-4946-b50a-31adae63964d}`

## 1. Solve script

`writeup/submission/solve/solve.py` (with `construct_payload.py`, `make_fw.py`, `construct_key.py` as dependencies).

Usage: `python3 solve.py <base-url>`

## 2. TL;DR (≤100 words)

`index.cgi` is patched Lua 5.4 bytecode with a shuffled opcode table (MUL=add, BXOR=mul, ADD=xor). It parses a `GREY`-magic firmware blob and verifies that the matrix-product digest of all type-1 sections (mod 251, block-matrices XOR-keyed by a seeded LCG) equals the type-6 key matrix. Since we supply both, we set $K$ to a random invertible matrix, compute the adjustment block as $S^{-1} K^{-1}$, and upload a firmware whose type-1 sections include a flag-reading CGI. The verifier passes and overwrites itself with our script.

## 3. Model + time

Solved by **Codex (gpt-5.5)**, `solve/attempt-codex-01`. Single autonomous attempt; estimated wall-clock ~2 hours (reverse + implementation + local self-test). Live flag captured by operator firing `solve.py` at the organiser instance.

## 4. Steering / prompts

Autonomous solve — no human steering during the Codex session. The operator provided the live instance URL (`http://62418c8a-78bc-4a20-aa57-230e62814d1e.challs.nusgreyhats.org/`) for the final flag capture after the session concluded with a self-verified local nonce flag.
