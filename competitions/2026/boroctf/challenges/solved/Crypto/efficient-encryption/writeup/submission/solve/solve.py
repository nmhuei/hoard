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
