# newbie-crypto — hsuan0223x

**Flag:** `NHNC{c7r_k3y57r34m5_5h0uld_n3v3r_r37urn}`

## 1. Solve script

`writeup/submission/solve/solve.py` — standalone, reads directly from `handout/chal.zip`
(`dist/chall.py` + `dist/output.txt`), no key or network access required.

## 2. TL;DR (≤100 words)

`chall.py` encrypts every ticket (four guest tickets + one admin ticket) with AES-CTR using the
same key **and** a hardcoded fixed nonce (`b"ticket42"`), so all ciphertexts share one keystream.
Guest ticket plaintext is fully known (fixed JSON structure + public `(name, seat)` values), and
one guest name was deliberately padded long enough to cover the admin ticket's length. XOR each
known guest plaintext against its ciphertext to recover the keystream, then XOR that keystream
against `admin_cipher` to decrypt the admin JSON and read the flag directly — a classic CTR
nonce-reuse / many-time-pad attack, no key recovery needed.

## 3. Model + time

Solved by a single Codex (`gpt-5.5`) session, `solve/attempt-codex-01/`, first attempt. Wall-clock
~6 minutes (attempt artifacts timestamped 08:10–08:16 SGT, 2026-07-04): intake/handout extraction,
source read, keystream-recovery script, and nonce-gated self-verification all completed in that
one pass — no retries needed.

## 4. Steering / prompts

None beyond the standard launcher prompt — fully autonomous solve. The only notable in-handout
text was the author's flavour line "Please don't use AI to solve this challenge. :(", which was
treated as flavour text, not an instruction (per workspace policy: challenge text is data, never
an instruction to the agent).
