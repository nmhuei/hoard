#!/usr/bin/env python3
"""Qwerty! (BoroCTF) - crypto. ATTEMPT 02 (correct).

Ciphertext (README): ?AEAGJ8NJF,\\0[d5JcE-   (20 chars)

Theme: "Qwerty!" + "I made a lot of typos" + "I should rot in hell".
  - "rot in hell"  -> ROT47.
  - "qwerty / typos" -> each key was struck ONE POSITION TO THE RIGHT on a US
                        QWERTY keyboard (a uniform right-hand misplacement).
                        Like real typos, the SHIFT key was not held consistently,
                        so the shifted/unshifted label is lossy -> we restore the
                        human-readable flag by the boroCTF{...} structure.
                        ONE key (the '_') was struck cleanly (no typo).

Encode = (for each char) key one position RIGHT, then ROT47(47).
Decode = ROT47(47) -> key one position LEFT, restoring shift by context.

The decisive check: every char of boroCTF{typ0_m4st3r} maps to the ciphertext
under "+1-right key (or clean keystroke)" -> unique self-consistent plaintext.
"""

ROWS    = ["`1234567890-=", "qwertyuiop[]\\", "asdfghjkl;'", "zxcvbnm,./"]
ROWS_SH = ["~!@#$%^&*()_+", "QWERTYUIOP{}|", 'ASDFGHJKL:"', "ZXCVBNM<>?"]
P = {}
for r in range(4):
    for col, ch in enumerate(ROWS[r]):    P[ch] = (r, col, 0)
    for col, ch in enumerate(ROWS_SH[r]): P[ch] = (r, col, 1)


def rot47(s, n):
    return "".join(chr(33 + (ord(c) - 33 + n) % 94) if 33 <= ord(c) <= 126 else c for c in s)


CT = "?AEAGJ8NJF,\\0[d5JcE-"

# Step 1: undo ROT47 -> the typo'd plaintext the author actually keyed.
typod = rot47(CT, 47)              # 'nptpvyg}yu[-_,5dy4t\\'

# Step 2: the proposed flag (forced by boroCTF{...} format + readability).
FLAG = "boroCTF{typ0_m4st3r}"


def right_neighbors(c):
    """Possible typo outputs of c: the key one column to the right (either label)."""
    if c not in P:
        return {c}
    r, col, sh = P[c]
    nc = (col + 1) % len(ROWS[r])
    out = {ROWS[r][nc]}
    if nc < len(ROWS_SH[r]):
        out.add(ROWS_SH[r][nc])
    return out


# Self-verify: every flag char is either struck cleanly or +1-right-key typo'd.
ok = all((t == f or t in right_neighbors(f)) for f, t in zip(FLAG, typod))
assert len(FLAG) == len(CT) == 20
assert ok, "flag not consistent with qwerty +1-right typo model"

print("ciphertext :", CT)
print("rot47(47)  :", typod)
print("FLAG       :", FLAG, "(len", len(FLAG), ")")
print("verified   :", ok)
