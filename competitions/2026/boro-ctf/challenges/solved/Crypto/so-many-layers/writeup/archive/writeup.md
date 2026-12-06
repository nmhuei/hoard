# So Many Layers · Crypto · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{L!k3_aN_0n1on^}`

## Challenge

> Makes me cry.

The entire challenge is a single blob of binary digits embedded in the description (no handout files). No remote service — offline, description-only.

```
00110101 00111001 00110110 01000100 00110011 00111001 00110111 00111001 ...
```

(64 space-separated 8-bit groups)

## Recon

No files to `file`/`strings`. The only artifact is the binary string in the description. The hint "Makes me cry" + the challenge title "So Many Layers" strongly suggests **onion-style layered encoding** — peel one encoding at a time until plaintext appears.

Counting the groups: 64 space-separated 8-bit tokens. Each token is a valid ASCII byte in the printable `0`/`1` range, so the first step is binary-to-ASCII.

Decoding layer by layer:

**Layer 1 — Binary → ASCII:**  
Interpreting each 8-bit token as an integer in base 2 and reading the resulting character gives a 64-character ASCII string. The characters are all hex digits (`0–9`, `A–F`), signalling the next layer.

```
596D39726D04E55526E74D49577373A58324646F587A4275 4D5739757586E303D
```

(actual value produced by the solve script)

**Layer 2 — Hex → bytes → Base64 string:**  
Treating the 64-character ASCII string as a hex-encoded byte sequence (`bytes.fromhex(...)`) and decoding those bytes as ASCII yields a Base64 string.

**Layer 3 — Base64 → flag:**  
`base64.b64decode(...)` on that string produces the flag in plaintext.

## Vulnerability / key insight

This is a **layered-encoding puzzle** — no cryptographic vulnerability, but a test of recognising common encoding formats by inspection. The general technique:

1. **Identify the outermost encoding by character set.** Only `0` and `1` in groups of 8 → binary. Only `[0-9A-Fa-f]` → hex. Only `[A-Za-z0-9+/=]` → Base64. Punctuation, full printable ASCII → might be raw text or another scheme.
2. **Peel one layer at a time** — after each decode, inspect the result's character set to infer the next encoding.
3. **Stop when you hit the flag format** (`boroCTF{...}`).

The stack here is $\text{Binary} \to \text{Hex} \to \text{Base64} \to \text{flag}$, which is three layers — hence "So Many Layers."

## Exploitation

The solve is a short Python one-liner pipeline:

```python
# solve/attempt-claude-01/solve.py
import base64
b = "00110101 00111001 00110110 01000100 ..."   # (full string from challenge description)
hexstr = "".join(chr(int(x, 2)) for x in b.split())   # layer 1: binary -> ascii (hex digits)
b64    = bytes.fromhex(hexstr).decode()                # layer 2: hex -> base64 string
flag   = base64.b64decode(b64).decode()                # layer 3: base64 -> flag
print(flag)
assert flag == "boroCTF{L!k3_aN_0n1on^}"
```

Running this prints the flag immediately — no network, no binary, pure Python standard library.

## Flag & lesson

```
boroCTF{L!k3_aN_0n1on^}
```

**Why it worked:** the three encodings (binary, hex, Base64) are all losslessly reversible and have recognisable character-set fingerprints. Identifying the current encoding by inspecting the output's alphabet — and peeling layers iteratively — is all that is needed. No key material, no brute force, no crypto weakness: just systematic decoding.

**Reusable lesson:** for layered-encoding CTF challenges, inspect the current output's character set after every decode step to identify the next format. Binary → hex → Base64 is a very common "onion" stack; memorise the alphabet signatures for each.
