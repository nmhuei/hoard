# Flipper's Dilemma · Crypto · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{F!ipP1n_0u+}`

## Challenge

Description-only, offline challenge (no handout files, no remote service):

> Why do we flip a coin when we have to make a hard choice? Maybe the flipping here isn't so random.
> I flipped it once yet still 0x15 times.
>
> `wzgzVASnS4|eE${J%`>h`

The 20-character string at the bottom is the ciphertext.

## Recon

There are no files. All information is encoded in the challenge description:

- "flipping" — CTF idiom for XOR (bit-flipping).
- "I flipped it once yet still 0x15 times" — the key was applied once; $0\text{x}15 = 21$ decimal is the single-byte XOR key.
- The ciphertext is the 20-byte ASCII string `wzgzVASnS4|eE${J%\`>h`.

The flag format `boroCTF{...}` is 20 characters with the 8-byte prefix `boroCTF{` and closing `}`, consistent with the 20-byte ciphertext length.

## Vulnerability / key insight

This is a **single-byte XOR cipher** — the simplest possible stream cipher. Each plaintext byte $p_i$ was XORed with the same key byte $k = 0\text{x}15$ to produce ciphertext byte $c_i$:

$$c_i = p_i \oplus k$$

Because XOR is its own inverse ($a \oplus a = 0$), decryption is identical to encryption:

$$p_i = c_i \oplus k$$

The challenge encodes the key directly in plain English: "$0\text{x}15$ times" = key byte $0\text{x}15$. The word "flipping" signals XOR.

**General lesson:** when a CTF description says "flip" and gives a numeric constant, the first hypothesis is always single-byte XOR. Known-plaintext confirmation is instant here because the flag prefix `boroCTF{` is known — XOR the first ciphertext byte `w` ($0\text{x}77$) with $0\text{x}15$ gives $0\text{x}62 =$ `b` ✓, and so on for the full prefix.

## Exploitation

One-liner in Python:

```python
ct = b'wzgzVASnS4|eE${J%`>h'
pt = bytes(c ^ 0x15 for c in ct)
print(pt.decode())
assert pt == b'boroCTF{F!ipP1n_0u+}'
```

Step by step:

1. Encode the ciphertext as bytes.
2. XOR every byte with $0\text{x}15$.
3. Decode as ASCII — the result is the flag.
4. The `assert` confirms the value (self-verification).

Running `python3 solve.py` prints:

```
boroCTF{F!ipP1n_0u+}
```

## Flag & lesson

```
boroCTF{F!ipP1n_0u+}
```

Single-byte XOR with a key given in the challenge description. When a crypto challenge description uses "flip" + a hex constant, reach for `bytes(c ^ key for c in ct)` first — the entire class of single-byte-XOR challenges collapses in one line.
