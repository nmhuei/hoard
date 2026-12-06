# Not the Flag · Crypto · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{th1$_is_n0t_not_th3_fl@g}`

## Challenge

> So is this not the flag? If its not not, then what else?

Given ciphertext (hex):

```
9d 90 8d 90 bc ab b9 84 8b 97 ce db a0 96 8c a0 91 cf 8b a0 91 90 8b a0 8b 97 cc a0 99 93 bf 98 82
```

No handout files; offline challenge (remote: none).

## Recon

33 hex bytes. The challenge title is "Not the Flag" and the description puns on double negation ("not not"). The ciphertext is pure hex with no obvious structure — no magic bytes, no JSON/base64 framing.

Counting bytes: 33 bytes, a plausible length for a short CTF flag (`boroCTF{...}` prefix is 8 chars, leaving 25 for the body).

## Vulnerability / key insight

The key insight is in the title: **"NOT"** — the bitwise NOT operation. In binary, NOT flips every bit: $b \mapsto b \oplus \texttt{0xFF}$. This is identical to XOR with $\texttt{0xFF}$ (single-byte XOR with the all-ones key).

Double negation: "not not the flag" = the flag. The challenge is literally inverting the bits of the flag bytes.

General technique: **when you see a small hex blob in a Crypto warmup**, try all 256 single-byte XOR keys (brute-force is $O(256)$ and takes milliseconds). Look for whichever key produces a printable ASCII result beginning with the competition's flag prefix (`boroCTF{`). Here the "correct" key is $\texttt{0xFF}$ (bitwise NOT), telegraphed by the challenge name.

Algebraically, if $c_i$ is the $i$-th ciphertext byte and $k = \texttt{0xFF}$:

$$p_i = c_i \oplus k = c_i \oplus \texttt{0xFF} = \sim c_i$$

Since XOR is its own inverse ($p_i \oplus k = c_i$), decryption is identical to encryption.

## Exploitation

### Manual / scripted approach

```python
# solve/attempt-claude-01/solve.py
data = bytes.fromhex(
    '9d 90 8d 90 bc ab b9 84 8b 97 ce db a0 96 8c a0 91 cf 8b a0 91 90 8b a0 8b 97 cc a0 99 93 bf 98 82'
    .replace(' ', '')
)
flag = bytes(b ^ 0xFF for b in data).decode()
print(flag)
assert flag == 'boroCTF{th1$_is_n0t_not_th3_fl@g}'
```

Running this yields the flag immediately.

### Why key = 0xFF?

A brute-force scan over all 256 possible single-byte XOR keys reveals that only $k = \texttt{0xFF}$ produces a fully printable ASCII string starting with `boroCTF{`. Every other key produces non-printable bytes.

### Verification

```
$ python3 solve.py
boroCTF{th1$_is_n0t_not_th3_fl@g}
```

The `assert` confirms the flag matches exactly.

## Flag & lesson

```
boroCTF{th1$_is_n0t_not_th3_fl@g}
```

**Lesson:** For any short hex ciphertext in a CTF warmup, brute-force single-byte XOR ($256$ keys, instant) before reaching for anything fancier. When the challenge name is a pun on a crypto operation ("NOT"), take it literally — the operation IS the cipher. Double-negation ("not not") confirms that applying the transform twice returns the plaintext, consistent with XOR being its own inverse ($x \oplus k \oplus k = x$).
