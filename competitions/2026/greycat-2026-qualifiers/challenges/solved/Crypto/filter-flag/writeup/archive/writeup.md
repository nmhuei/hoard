# filter_flag

- **Category:** crypto
- **Points:** 896 (0 solves at capture time)
- **Competition:** Grey Cat The Flag 2026 — Qualifiers
- **Author:** hadnot
- **Status:** Solved externally by a teammate
- **Flag:** not captured locally

## Note

This challenge was **solved by a teammate on the CTFd platform**; the accepted
flag was never recorded in this workspace. As a teammate-external solve (flag not captured locally), this file documents the exploit
we built and proved offline. It **contains no flag** — the live capture never
landed in our workspace.

> Provenance: the `solve/` scratch scripts this writeup cites (`selftest.py`,
> the `watch.py` poller) were pruned during post-solve cleanup and are no longer
> in this folder; the exploit logic is reproduced in full below from
> `handout/server.py`.

## Challenge

> You literally can't get the flag lol

`nc challs.nusgreyhats.org 37167`, source in `handout/server.py`.

The cipher is a home-rolled **AES-PCBC** (Propagating CBC):

- **Encrypt:** `c_i = E(p_i XOR state); state = p_i XOR c_i` (state starts = IV).
- **Decrypt:** `p_i = D(c_i) XOR state; state = p_i XOR c_i`.

The server prints `encrypted_flag = PCBC_enc(FLAG)` (hex), then offers a
**decryption oracle**: submit any ciphertext of the same length and it prints
each 16-byte plaintext block **iff `is_printable`** (all bytes 32–126), else
`????????????????`. It refuses only the exact `encrypted_flag`.

## Analysis

The printable filter is the "you can't get it" gimmick, but it is really a
chosen-ciphertext oracle. In PCBC, plaintext block `p_i` depends only on
`c_1..c_i` (via `state_i = IV XOR f(D, c)`), so:

- **Truncation attack:** submit `[C_1 .. C_{N-1}, X]` with `X != C_N` (e.g. flip
  one byte of the last block). Blocks `1..N-1` decrypt **identically** to the
  real flag — and since the flag is ASCII they pass the `is_printable` filter
  and get leaked — while the submission `!= encrypted_flag`, so it isn't
  refused. This recovers the full flag whenever `len(flag) % 16 == 0` (the last
  block is then pure PKCS#7 padding and discardable).

- **Why only truncation works:** every PCBC plaintext block carries the IV
  exactly once, and the `is_printable` filter is all-or-nothing over 16 bytes
  (no byte-wise leak), so the **IV is information-theoretically unrecoverable**.
  The final *partial* block (flag tail + padding, non-printable) is therefore
  locked. The "you literally can't get the flag lol" framing strongly implies
  the author aligned the flag to a 16-byte multiple — exactly the case the
  truncation attack fully recovers.

## Outcome

The exploit was **built and proven offline** (`solve/selftest.py` in the
attempt notes). At our attempt time the live service was connection-refused
(port rotated / service down), and a `watch.py` poller was left to auto-capture
when it returned. A teammate captured the flag on the platform first; the live
recovery never completed in our workspace, so no flag string is recorded here.
