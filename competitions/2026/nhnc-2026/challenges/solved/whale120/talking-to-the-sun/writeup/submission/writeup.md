# Talking to the Sun — whale120

**Flag:** `NHNC{its_always_a_good_time_(_to_play_with_python_lower_)}`

## 1. Solve script
`writeup/submission/solve/crypto_nonce_recover.py` (collects signatures from colliding accounts, recovers
the ECDSA private scalar via an LLL/Babai Hidden-Number-Problem solve, forges + redeems an admin token —
run first with `--local` against the extracted `dist.zip` app to prove the chain, then against the live
instance URL) + `writeup/submission/solve/verify_remote_nonce.py` (re-derives an admin token embedding a
fresh, locally-chosen nonce string and confirms the live service echoes it back alongside the flag — the
nonce-gated reproduction). Both need the `ecdsa` and `fpylll` Python packages.

## 2. TL;DR (≤100 words)

`/api/verify` returns the flag only for a token signed over `account == "whale@whale-tw.com"`. A
length-check bug (`check_account` bounds length *before* `.lower()`, but stores the *lowered* string) lets
`"İ".lower()` → `"i̇"` (2 codepoints) expansion push many distinct registrations past a 65536-char
truncation cutoff, so they all share one stored account string. That account seeds the ECDSA (Brainpool
P512r1) nonce with a fixed 384-bit prefix + only 128 random bits — a biased-nonce Hidden Number Problem,
solved with an LLL + Babai lattice to recover the signing key and forge an admin token.

## 3. Model + time
Codex session, model `gpt-5.5`, single attempt (`solve/attempt-codex-03/`, one continuous window covering
an initial dead-end image-stego pass before pivoting to the crypto lane).

## 4. Steering / prompts
None beyond the launcher's standard "keep going until a verified flag" continuation prompt — the pivot
from the stego dead end to the ECDSA/nonce-recovery lane was the agent's own re-steer, not an operator hint.
