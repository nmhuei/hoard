# Flag Checkers — Raymond

**Flag:** `NHNC{2b06cc91a6d35aa24e886394ab574e1c4b4f9eed7ad6d7aca7a3228a39cf318f0a3c523a72263b0995f6417f3b5fd56443d482fbd9b430a578c4038a451028b9}`

## 1. Solve script
`writeup/submission/solve/solve.py` (curated — reads the handout binary's
`.data` section only, no execution required; reproduces the flag standalone).

## 2. TL;DR (≤100 words)

Stripped static x86-64 ELF, no libc, raw syscalls. It self-decrypts an S-box
stub into an RWX mmap and runs a CBC-chained 15-round Feistel cipher over 17
8-byte input blocks, comparing the 136-byte output against a hardcoded target.
Fork/futex "anti-debug" only splits the deterministic loop across 3 processes
— it doesn't change the math. All round constants and the target live as
static bytes in `.data`, so the cipher is fully invertible offline: extract
constants, reimplement the transform, invert it round-by-round (correcting
one endianness gotcha in the output store), and the flag falls out.

## 3. Model + time
Solved via an external (`gpt`) handoff session, single attempt
(`solve/attempt-gpt-01/`) — static RE + inversion, no iteration needed once the
transform was fully mapped. Independently reproduced and nonce-verified in the
Claude workspace sandbox before submission.

## 4. Steering / prompts
None beyond the standard intake — no manual steering was required; the
recovered flag matched the operator's independently-verified claimed flag on
the first pass.
