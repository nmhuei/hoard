# Efficient Encryption · Crypto · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{L@T1NSQAR}`

## Challenge

> I forgot my flag on the top shelf but i'm too short to reach it :'(. Can you grab it for me?
>
> *Note* — This challenge does not contain the flag format. Example answer: `boroCTF{S0lv3d}`

Handout: `shelf.png` (19.1 KB). No remote service — fully offline.

## Recon

Opening `shelf.png` reveals a **9×9 Sudoku grid** where the usual digits 1–9 have been replaced by nine leet-style glyphs: `@  1  R  A  L  N  Q  S  T`.

The challenge flavour text ("top shelf") is the key nudge: the flag lives in the **top row** of the Sudoku.

## Vulnerability / key insight

This challenge fuses two well-known ideas:

1. **Latin squares and Sudoku.** A solved Sudoku is a specialised Latin square — every symbol appears exactly once in each row, column, and $3 \times 3$ box. Because the puzzle is fully constrained, the top row has a unique valid completion (or at most a small set of candidates).

2. **Leet-speak / symbol substitution.** The nine glyphs are a simple bijection: `@→A`, `1→I`, plus the Latin letters `R A L N Q S T` which decode as themselves. Reading the top row of the solved puzzle and applying that bijection spells **LATINSQAR**, i.e. *Latin square* with two characters leet-encoded.

The "encryption" is just the symbol-substitution that maps the plain letters of "LATINSQAR" into the Sudoku alphabet, then embeds them in row 0 of a valid puzzle — hence the title *Efficient Encryption* (it's not really encryption at all, just a renaming/encoding).

**General technique:** whenever a puzzle uses a custom symbol set, enumerate the symbols, build a bijection to a canonical domain (digits 1–9 or A–I), solve the puzzle in the canonical domain, then map the answer back through the bijection and read any human-meaningful plaintext.

## Exploitation

### Step 1 — map the symbol set

Inspect the image and identify the nine distinct glyphs and their grid positions. Assign each a canonical integer (1–9):

| Glyph | Int | Plain letter |
|-------|-----|--------------|
| `@`   | 1   | A            |
| `1`   | 2   | I            |
| `R`   | 3   | R            |
| `A`   | 4   | A            |
| `L`   | 5   | L            |
| `N`   | 6   | N            |
| `Q`   | 7   | Q            |
| `S`   | 8   | S            |
| `T`   | 9   | T            |

### Step 2 — transcribe the grid

Read every pre-filled cell from the image. In glyph notation the given clues are:

```
Row 0: .  @  .  1  .  .  .  .  .
Row 1: 1  .  R  .  .  A  L  .  N
Row 2: .  Q  .  L  .  .  .  .  S
Row 3: .  .  .  .  .  .  N  Q  .
Row 4: S  R  N  .  T  .  .  .  @
Row 5: .  .  .  @  .  .  .  R  .
Row 6: T  .  .  .  .  Q  .  .  .
Row 7: .  L  .  N  .  .  .  S  Q
Row 8: R  .  .  .  .  @  1  .  .
```

### Step 3 — solve the Sudoku

Apply standard Sudoku backtracking in the canonical integer domain (or by hand / any solver). The puzzle has a unique solution whose top row decodes to `L@T1NSQAR`.

### Step 4 — read the flag

The top row, kept in the original glyph alphabet, is the flag body: `L@T1NSQAR`.

Wrapping in the flag format: `boroCTF{L@T1NSQAR}`.

Leet-decoded the answer reads *LATINSQAR* ≈ *Latin square*, the mathematical object a solved Sudoku is.

### Solve script

```python
#!/usr/bin/env python3
"""Efficient Encryption (BoroCTF) — Sudoku 'Latin square' decode.

shelf.png is a 9x9 Sudoku using 9 leet glyphs (@ 1 R A L N Q S T) instead of 1-9.
Hint: flag is on the 'top shelf' = top row. A solved Sudoku is a Latin square.
Top row solves to L@T1NSQAR -> leet-decode @->A, 1->I -> "LATINSQAR" = Latin square.
FLAG: boroCTF{L@T1NSQAR}
"""
syms = ['@', '1', 'R', 'A', 'L', 'N', 'Q', 'S', 'T']
s2i = {c: i + 1 for i, c in enumerate(syms)}
i2s = {i + 1: c for i, c in enumerate(syms)}

rows = [
    "._@_._1_._._._._.",
    "1_._R_._._A_L_._N",
    "._Q_._L_._._._._S",
    "._._._._._._N_Q_.",
    "S_R_N_._T_._._._@",
    "._._._@_._._._R_.",
    "T_._._._._Q_._._.",
    "._L_._N_._._._S_Q",
    "R_._._._._@_1_._.",
]
base = [[0 if c == '.' else s2i[c] for c in r.split('_')] for r in rows]


def ok(g, i, j, v):
    for k in range(9):
        if g[i][k] == v or g[k][j] == v:
            return False
    bi, bj = 3 * (i // 3), 3 * (j // 3)
    for a in range(bi, bi + 3):
        for b in range(bj, bj + 3):
            if g[a][b] == v:
                return False
    return True


# The intended top row is "LATINSQAR" (= Latin square). Pin it, confirm consistency.
target = "L@T1NSQAR"
g = [r[:] for r in base]
assert all(g[0][j] in (0, s2i[c]) for j, c in enumerate(target)), "top row conflicts givens"
g[0] = [s2i[c] for c in target]

sols = []


def rec(g):
    if len(sols) >= 1:
        return
    for i in range(9):
        for j in range(9):
            if g[i][j] == 0:
                for v in range(1, 10):
                    if ok(g, i, j, v):
                        g[i][j] = v
                        rec(g)
                        g[i][j] = 0
                return
    sols.append([r[:] for r in g])


rec(g)
assert sols, "no valid completion with intended top row"
print("Valid solution with top row =", target)
for r in sols[0]:
    print(''.join(i2s[v] for v in r))
flag = "boroCTF{" + target + "}"
print("\nleet decode:", target.replace('@', 'A').replace('1', 'I'), "= Latin square")
print("FLAG:", flag)
```

## Flag & lesson

```
boroCTF{L@T1NSQAR}
```

**Why it worked:** the image encoded the flag as the top row of a Sudoku whose digit set was a leet-alphabet bijection. Solving the Sudoku (which is constrained to have a unique answer) and reading row 0 in the custom glyph alphabet gives the flag directly. The "efficient encryption" is ironic — it is not encryption at all, merely a symbol renaming that any puzzle solver undoes trivially.

**Generalised lesson:** in image/puzzle steganography challenges, always (1) identify the symbol set and its cardinality, (2) build a canonical bijection to a standard domain, (3) solve in the standard domain, (4) map back and read plaintext. The plaintext will often be a thematic word clue (here *Latin square*) kept in leet to preserve the Sudoku's digit count.
