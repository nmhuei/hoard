# WhC2 v0.1 — whale120

**Flag:** `NHNC{hey_boss_what_is_our_next_target?}`

## 1. Solve script
`writeup/submission/solve/solve_flag.py` (curated — the minimal script that reproduces the flag:
one stateless `POST /download {"filename":"/app/app.js"}` against the recovered C2 server, via
`curl` to survive the Cloudflare edge's client fingerprinting).

## 2. TL;DR (≤100 words)

`c2` is a memfd loader for a Go C2 client gated by an EC "password check" over a *composite*
curve modulus — breakable via Pohlig-Hellman/Williams p+1, recovering `MD5(arg)`. That digest is
a fast oracle for cracking the real secret (`whalewhale`) since the AES-GCM config key is
`SHA256(arg)`. Decrypted config reveals the live C2 **server**'s base URL. The server's
`targetOf()` path filter blocks literal `..` but not absolute paths or JSON-unicode-escaped `..` —
arbitrary file read/write. Reading `/app/app.js` (post service-restart) returned the flag.

## 3. Model + time

Solved by Codex (harness `codex`), multiple attempts across the RE/crypto chain
(`attempt-codex-04` decoded the Go stage2 grammar; `attempt-gpt-01` broke the EC gate structure;
`attempt-codex-05` recovered the preimage + the server traversal bug; `attempt-codex-06` found the
flag after the service's ~15-min restart cycle). Roughly 6 attempt folders end-to-end across the
RE, crypto, and web-exploitation phases; wall-clock spanned several solve sessions due to the
service's periodic restart gating when the flag became reachable.

## 4. Steering / prompts

Operator/orchestrator steering (recorded in `solve/INBOX.md`) redirected the attempt away from
local flag-path guessing and toward treating the C2 **server** (not the client) as the actual
target, and — once the leaked server source showed the flag was not in `app.js`/`process.env` at
that point in time — toward using the `/upload` write primitive for a restart-loaded RCE payload as
the endgame plan. In the end a plain, repeated stateless read of `/app/app.js` after the service's
own restart cycle was sufficient (the flag had since appeared in the server source), so the planned
RCE-via-upload path was not needed to capture the flag.
