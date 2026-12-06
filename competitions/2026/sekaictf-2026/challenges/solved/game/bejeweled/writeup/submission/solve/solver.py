#!/usr/bin/env python3
"""Match-3 move finder for Bejeweled board (12 rows x 7 cols)."""
NR, NC = 12, 7

def has_match(g):
    """Return set of (r,c) that are part of any horizontal/vertical run >=3."""
    matched = set()
    for r in range(NR):
        run = 1
        for c in range(1, NC):
            if g[r][c] == g[r][c-1] and g[r][c] not in (" ", ""):
                run += 1
            else:
                if run >= 3:
                    for k in range(c-run, c): matched.add((r, k))
                run = 1
        if run >= 3:
            for k in range(NC-run, NC): matched.add((r, k))
    for c in range(NC):
        run = 1
        for r in range(1, NR):
            if g[r][c] == g[r-1][c] and g[r][c] not in (" ", ""):
                run += 1
            else:
                if run >= 3:
                    for k in range(r-run, r): matched.add((k, c))
                run = 1
        if run >= 3:
            for k in range(NR-run, NR): matched.add((k, c))
    return matched

def find_moves(g):
    """Yield (r1,c1,r2,c2,num_matched) for every swap that produces a match."""
    moves = []
    for r in range(NR):
        for c in range(NC):
            for dr, dc in ((0,1),(1,0)):
                r2, c2 = r+dr, c+dc
                if r2 >= NR or c2 >= NC:
                    continue
                if g[r][c] == g[r2][c2]:
                    continue
                g[r][c], g[r2][c2] = g[r2][c2], g[r][c]
                m = has_match(g)
                g[r][c], g[r2][c2] = g[r2][c2], g[r][c]
                if m:
                    moves.append((r, c, r2, c2, len(m)))
    return moves

def best_move(g):
    moves = find_moves(g)
    if not moves:
        return None
    moves.sort(key=lambda x: -x[4])
    return moves[0]

# ---- cascade-aware evaluation ----
# Treat the board as known gems; cells with value None are "unknown" (refilled) and
# never participate in a match. We simulate match->clear->gravity repeatedly using only
# known gems, giving a LOWER BOUND on the cascade triggered by a swap.

def _matches_known(g):
    matched = set()
    for r in range(NR):
        run = 1
        for c in range(1, NC):
            if g[r][c] is not None and g[r][c] == g[r][c-1]:
                run += 1
            else:
                if run >= 3:
                    for k in range(c-run, c): matched.add((r,k))
                run = 1
        if run >= 3:
            for k in range(NC-run, NC): matched.add((r,k))
    for c in range(NC):
        run = 1
        for r in range(1, NR):
            if g[r][c] is not None and g[r][c] == g[r-1][c]:
                run += 1
            else:
                if run >= 3:
                    for k in range(r-run, r): matched.add((k,c))
                run = 1
        if run >= 3:
            for k in range(NR-run, NR): matched.add((k,c))
    return matched

def _gravity(g):
    for c in range(NC):
        col = [g[r][c] for r in range(NR) if g[r][c] is not None]
        col = [None]*(NR-len(col)) + col
        for r in range(NR):
            g[r][c] = col[r]

def eval_cascade(grid, r1, c1, r2, c2):
    """Return (total_cleared, cascade_steps) for the swap, simulating known-gem cascades."""
    g = [[grid[r][c] for c in range(NC)] for r in range(NR)]
    g[r1][c1], g[r2][c2] = g[r2][c2], g[r1][c1]
    total = 0
    steps = 0
    while True:
        m = _matches_known(g)
        if not m:
            break
        total += len(m)
        steps += 1
        for (r,c) in m:
            g[r][c] = None
        _gravity(g)
    return total, steps

def best_move_cascade(grid):
    """Pick the swap maximising guaranteed cascade clears (tie: more steps, then bigger first match).
    Only candidates that form an immediate match can trigger a cascade, so evaluate just those."""
    cand = find_moves(grid)        # (r1,c1,r2,c2,first_match_cells)
    if not cand:
        return None
    ngrid = [[(grid[r][c] if grid[r][c] not in (" ", "") else None) for c in range(NC)] for r in range(NR)]
    best = None
    best_key = None
    for (r1, c1, r2, c2, _n) in cand:
        total, steps = eval_cascade(ngrid, r1, c1, r2, c2)
        if total == 0:
            continue
        key = (total, steps, _n)
        if best_key is None or key > best_key:
            best_key = key
            best = (r1, c1, r2, c2, total, steps)
    return best

if __name__ == "__main__":
    # quick self-test
    test = [list("♣●♢♠▲♡◼") for _ in range(12)]
    test[0] = list("♣♣●♢♠▲♡")
    print(find_moves(test)[:5])
