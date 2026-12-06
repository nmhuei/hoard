# Not Your Time · Rev · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{N0t_nO+_tH3_FL@g}`

## Challenge

Offline binary `chal` (15.7 KB). The hint: "One of the trifecta of bitwise operations." Remote: none.

## Recon

`file chal` → 64-bit PIE ELF, not stripped. `objdump -d chal` or any disassembler reveals `main`:

1. Calls `scanf("%25s", buf)` — reads at most 25 characters.
2. Loops `i = 0 .. 0x18` (25 iterations).
3. At each iteration, loads `stored[i]`, applies `not eax` (bitwise NOT), masks to 8 bits with `and eax, 0xff`, and compares against `input[i]`.
4. Any mismatch → prints "Wrong flag" and exits; all match → prints "Correct flag!".

The 25 stored bytes in order:

```
9d 90 8d 90 bc ab b9 84 b1 cf 8b a0 91 b0 d4 a0 8b b7 cc a0 b9 b3 bf 98 82
```

## Vulnerability / key insight

The check is `input[i] == (~stored[i]) & 0xff` — bitwise NOT of each stored byte.

**NOT is its own inverse:** if `check = ~stored`, then `stored = ~check`. So to pass the check, supply `input[i] = (~stored[i]) & 0xff` for each byte. This is the "trifecta of bitwise operations" clue: AND / OR / XOR are the famous trio, and **NOT** is the fourth (and simplest) bitwise operation — the challenge is pointing directly at it.

General lesson: when a binary compares each input byte against a single transformation of a stored constant, ask: "Is this transformation invertible?" For NOT, the inverse is NOT itself. For XOR with key $k$, the inverse is XOR with $k$ again. Recognising the pattern in a small loop is the entire rev.

## Exploitation

Apply bitwise NOT to every stored byte, mask to 8 bits, and collect the characters.

```python
# solve/attempt-claude-01/solve.py
v = [0x9d,0x90,0x8d,0x90,0xbc,0xab,0xb9,0x84,0xb1,0xcf,
     0x8b,0xa0,0x91,0xb0,0xd4,0xa0,0x8b,0xb7,0xcc,0xa0,
     0xb9,0xb3,0xbf,0x98,0x82]
print(''.join(chr((~x) & 0xff) for x in v))
```

Running this prints `boroCTF{N0t_nO+_tH3_FL@g}` (25 chars).

Verified by feeding the flag back to the binary:

```
printf "boroCTF{N0t_nO+_tH3_FL@g}\n" | ./chal
# => Correct flag!
```

## Flag & lesson

```
boroCTF{N0t_nO+_tH3_FL@g}
```

The whole challenge collapses into two lines once you read the disassembly: spot the `not eax` instruction in the comparison loop, extract the stored bytes, and apply $f(b) = \lnot b \bmod 256$ to each. Inversion is trivial because $\lnot(\lnot b) = b$.

General takeaway for rev: whenever the check is `input[i] == f(stored[i])` for a simple, invertible bitwise $f$, just compute $f^{-1}$ of each stored byte. NOT, XOR-with-constant, ADD-with-constant, and ROT are all trivially invertible offline — no need to run the binary at all.
