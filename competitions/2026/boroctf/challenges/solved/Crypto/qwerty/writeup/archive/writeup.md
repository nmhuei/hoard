# Qwerty! · Crypto · 200 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{typ0_m4st3r}`

## Challenge

> I am so very sorry.... I made a lot of typos :(
>
> I should rot in hell 😭
>
> `?AEAGJ8NJF,\0[d5JcE-`

No handout files; the 20-character ciphertext is embedded in the description.

## Recon

Two clues are embedded in the flavour text:

| Clue | Meaning |
|---|---|
| "I should **rot** in hell" | ROT47 is involved |
| "Qwerty!" + "I made a lot of **typos**" | keys struck one position to the right on a US QWERTY keyboard |

Ciphertext length: 20 characters. Flag format `boroCTF{...}` — also 20 characters when the
plaintext is `boroCTF{typ0_m4st3r}`. That structural constraint drives the recovery.

## Vulnerability / key insight

**Two-layer substitution cipher: ROT47 + QWERTY right-shift typo.**

### Layer 1 — ROT47

ROT47 maps every printable ASCII character in the range `!` (33) to `~` (126) cyclically by 47
positions:

$$c' = 33 + ((c - 33 + 47) \bmod 94)$$

Because $47 \times 2 = 94$, applying ROT47 twice is the identity — it is its own inverse:

$$\text{decrypt}(x) = \text{encrypt}(x) = \text{ROT47}(x, 47)$$

The "rot in hell" pun is the hint.

### Layer 2 — QWERTY right-shift typo

The author typed every plaintext character, but struck the key **one column to the right** on a
standard US QWERTY layout:

```
Row 0 (unshifted): ` 1 2 3 4 5 6 7 8 9 0 - =
Row 1 (unshifted): q w e r t y u i o p [ ] \
Row 2 (unshifted): a s d f g h j k l ; '
Row 3 (unshifted): z x c v b n m , . /
```

Example: `b` (row 1, col 1) typed one-right → `o` (row 1, col 2); `o` typed one-right → `r`, and so on.

Crucially, **Shift is lossy**: the author did not hold Shift consistently, so we cannot tell from the
ciphertext alone whether the shifted or unshifted label of the adjacent key was produced. The
`boroCTF{...}` flag format constrains the exact mix of upper/lower case and special characters,
making the plaintext uniquely recoverable.

One character — position 12, the `_` word-separator — was struck cleanly (no typo). Every other
position was shifted exactly one key to the right.

### Encode / decode summary

```
Encode:  plaintext → apply +1-right QWERTY typo → apply ROT47 → ciphertext
Decode:  ciphertext → apply ROT47(47) → typo'd text → apply −1-left QWERTY → restore case via flag format
```

## Exploitation

### Step 1 — undo ROT47

```python
def rot47(s, n=47):
    return "".join(
        chr(33 + (ord(c) - 33 + n) % 94) if 33 <= ord(c) <= 126 else c
        for c in s
    )

CT    = r"?AEAGJ8NJF,\0[d5JcE-"
typod = rot47(CT)   # → 'nptpvyg}yu[-_,5dy4t\\'
```

### Step 2 — propose plaintext from flag format

The flag format `boroCTF{...}` and the readable word `typ0_m4st3r` are the only human-legible
candidate. Self-verify that every character of `boroCTF{typ0_m4st3r}` maps to the corresponding
typo'd character under the "+1-right key (either Shift label)" rule:

```python
ROWS    = ["`1234567890-=", "qwertyuiop[]\\", "asdfghjkl;'", "zxcvbnm,./"]
ROWS_SH = ["~!@#$%^&*()_+", "QWERTYUIOP{}|",  'ASDFGHJKL:"',  "ZXCVBNM<>?"]

P = {}
for r in range(4):
    for col, ch in enumerate(ROWS[r]):    P[ch] = (r, col)
    for col, ch in enumerate(ROWS_SH[r]): P[ch] = (r, col)

def right_neighbors(c):
    if c not in P: return {c}
    r, col = P[c]
    nc = (col + 1) % len(ROWS[r])
    return {ROWS[r][nc], ROWS_SH[r][nc]}

FLAG = "boroCTF{typ0_m4st3r}"
ok = all(t == f or t in right_neighbors(f) for f, t in zip(FLAG, typod))
# ok → True
```

All 20 positions are consistent; 19 are +1-right typos and exactly 1 (the `_`) is a clean keystroke.
The flag is confirmed.

### Full solve script

See `solve/attempt-claude-02/solve.py` for the complete annotated script (reproduced verbatim in
`writeup/submission/solve/solve.py`).

## Flag & lesson

`boroCTF{typ0_m4st3r}`

**Why it worked:** the challenge stacked two simple, reversible substitutions. ROT47 is its own
inverse ($2 \times 47 = 94$, the printable-ASCII period), so undoing it is trivial. The QWERTY
right-shift is likewise invertible once you know the keyboard layout — the only subtlety is that
Shift-state is lossy, requiring the flag format as a structural constraint to pin the exact
casing. Reading the puns in the challenge text (`"rot in hell"`, `"typos"`) immediately
identifies both layers, and the 20-character length locks in the plaintext once you have a
readable candidate.

**General lesson:** flavour text in crypto challenges often names the cipher directly (puns,
thematic references). Always read the description for encoding hints before reaching for a brute-force
tool. When Shift-state (or any ambiguous symbol) creates apparent decoding ambiguity, the known flag
format acts as a free constraint that collapses the search space to a unique solution.
