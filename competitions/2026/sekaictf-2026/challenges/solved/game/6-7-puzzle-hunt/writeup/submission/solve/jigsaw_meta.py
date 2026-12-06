from __future__ import annotations

from collections import defaultdict


# Coordinates are (x, y) in each discovered ASCII polyomino, with characters
# carried by the corresponding cells.
PIECES = {
    "J": [((0, 0), "S"), ((1, 0), "E"), ((2, 0), "K"), ((3, 0), "A"), ((2, 1), "I"), ((1, 2), "6"), ((2, 2), "7")],
    "I": [((0, 0), "{"), ((1, 0), "S"), ((1, 1), "E"), ((1, 2), "K"), ((1, 3), "A"), ((1, 4), "I"), ((1, 5), "}")],
    "G": [((0, 0), "C"), ((1, 0), "R"), ((0, 1), "_"), ((0, 2), "E"), ((1, 2), "_"), ((0, 3), "_"), ((1, 3), "S")],
    "S": [((2, 0), "I"), ((3, 0), "T"), ((4, 0), "S"), ((2, 1), "E"), ((0, 2), "N"), ((1, 2), "T"), ((2, 2), "E")],
    "A": [((1, 0), "I"), ((0, 1), "B"), ((1, 1), "B"), ((2, 1), "L"), ((0, 2), "_"), ((1, 2), "L"), ((2, 2), "I")],
    "W": [((2, 0), "_"), ((0, 1), "X"), ((1, 1), "Y"), ((2, 1), "_"), ((0, 2), "G"), ((1, 2), "E"), ((2, 2), "R")],
}


def norm(cells):
    minx = min(x for x, y in cells)
    miny = min(y for x, y in cells)
    return tuple(sorted((x - minx, y - miny) for x, y in cells))


def transform(items, k):
    out = []
    for (x, y), ch in items:
        if k == 0:
            nx, ny = x, y
        elif k == 1:
            nx, ny = -y, x
        elif k == 2:
            nx, ny = -x, -y
        elif k == 3:
            nx, ny = y, -x
        elif k == 4:
            nx, ny = -x, y
        elif k == 5:
            nx, ny = -y, -x
        elif k == 6:
            nx, ny = x, -y
        elif k == 7:
            nx, ny = y, x
        out.append(((nx, ny), ch))
    minx = min(x for (x, y), ch in out)
    miny = min(y for (x, y), ch in out)
    out = [((x - minx, y - miny), ch) for (x, y), ch in out]
    return out


def placements(name, W, H):
    seen = set()
    outs = []
    for k in range(8):
        items = transform(PIECES[name], k)
        shape = norm([xy for xy, ch in items])
        if shape in seen:
            continue
        seen.add(shape)
        maxx = max(x for (x, y), ch in items)
        maxy = max(y for (x, y), ch in items)
        for oy in range(H - maxy):
            for ox in range(W - maxx):
                cells = []
                for (x, y), ch in items:
                    cells.append(((x + ox, y + oy), ch))
                mask = sum(1 << (y * W + x) for (x, y), ch in cells)
                outs.append((mask, cells, k))
    return outs


def solve(W, H, allow_rot=True):
    names = list(PIECES)
    allmask = (1 << (W * H)) - 1
    pls = {name: placements(name, W, H) if allow_rot else [] for name in names}
    if not allow_rot:
        for name in names:
            items = transform(PIECES[name], 0)
            maxx = max(x for (x, y), ch in items)
            maxy = max(y for (x, y), ch in items)
            outs = []
            for oy in range(H - maxy):
                for ox in range(W - maxx):
                    cells = [((x + ox, y + oy), ch) for (x, y), ch in items]
                    mask = sum(1 << (y * W + x) for (x, y), ch in cells)
                    outs.append((mask, cells, 0))
            pls[name] = outs
    order = sorted(names, key=lambda n: len(pls[n]))
    out = []

    def rec(i, occ, chosen):
        if i == len(order):
            if occ == allmask:
                grid = [["?"] * W for _ in range(H)]
                for name, _mask, cells, k in chosen:
                    for (x, y), ch in cells:
                        grid[y][x] = ch
                text = "".join("".join(row) for row in grid)
                out.append((text, ["".join(row) for row in grid], chosen))
            return
        name = order[i]
        for mask, cells, k in pls[name]:
            if mask & occ:
                continue
            rec(i + 1, occ | mask, chosen + [(name, mask, cells, k)])

    rec(0, 0, [])
    return out


def main():
    for W, H in [(7, 6), (6, 7)]:
        sols = solve(W, H, allow_rot=True)
        print("dims", W, H, "solutions", len(sols))
        hits = []
        for text, rows, chosen in sols:
            score = 0
            for needle in ["SEKAI{", "SEKAI67", "BIGGER", "CR", "XY", "SENTE", "ITS"]:
                if needle in text:
                    score += 1
            if score:
                hits.append((score, text, rows, chosen))
        hits.sort(reverse=True, key=lambda x: x[0])
        for score, text, rows, chosen in hits[:30]:
            print("score", score, "text", text)
            print("\n".join(rows))
            print([(name, k) for name, _m, _c, k in chosen])
            print()


if __name__ == "__main__":
    main()
