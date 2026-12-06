from __future__ import annotations

import base64
import hashlib
import hmac
import itertools
import json
from collections import defaultdict, deque
from dataclasses import dataclass
from pathlib import Path

from z3 import And, Bool, Distinct, If, Int, Or, PbEq, PbLe, Solver, Sum, sat


ROOT = Path(__file__).resolve().parent


CT = {
    "tapa": "QQ5rSlQJOalQ0Vu3BtRJFMZQVoi13dOeMmIqSrukvkFwKfVtRxHIfJHWKK92x7FTXYNKbTaRrGPSy60IM3NpnMGGbWfLP0oMvscrJ431CdnhWcXOK9pRpd6skF1ICZHUBYgQj4nSzdxz0Fd12I53xTejfAl0kKKIsJVfq9lca1S+o3LX9rhntUYax8C9rWR1QjGCj1ePVnRZSfUtEimhnn+DECPELG1216pfukWxefKrVNMVdcKprCOYFj6rf3n6C9Lgp1ZI7ZTkltouv+DB9ZaZmUsXtQ8YeS5jKCn9VChBGGuINDc/V7CVKXaVrkCLryRRDw1efUh6845NNao9",
    "nurikabe": "6JsIhz7FUpJ2J/g6KS9Vu6T7fKuI9YoR2XdWpRLSTqNro/ZuTEfzS2iTdeJogK8I78Ft+0tVpauEXxVSjc+VlHr9dvptjuhiYqAB+YOECGit38Q7dosXP3FZEZy71lGMVCdLnsK8lPx3+uJkkOOAz1zuyGqIT0OtQTko70l8177uZ5M1NXi3jfskMFfoiCOJ9kw6fgb8KQXDmxckuoPwDzGrnFcbaNkzkDIEL1pYe1+i+toDMGenrfX7xoKtzARNKwqD8PQ5jsXfByZImvEXOTVF7jfVChHU4ueUaPNTXn0GxfD6XooeRNP945GEf7mp4nN3dLT6ySZhntpY",
    "fillomino": "wkGMSzg2ZS3Bsl8qjO8sgtt+yS60LrlajV9OrjMMS+oQAAZuvg+MX2L+txJU4HAT4Kkdsxtlm+qAD39ja+K76XWNP5+p0y67BSlma3XKXgR4uQtZrsPI75G2qDrMd0UqhrlbA3l18I6wRKis28rCtpk1wesX02dD7BFvFZuhkNvQMf2ZZ2P31E6L1Hnqd45oIzle54zA1qu6uQPh5aj6rpkbIPEaFFq9QDpSfVgqDp9nkd2+cvwUr18UfuLGYghKUzPz42qwgvC/CgpXqpaXcC/q/A==",
    "shikaku": "6fJcaKjSapLAFYjBLkAuOpP7HTxtpUmPuPFSNzlduau5eHsAG6m884rz3toOJE4v8jNOFa+/PJrbprm/dt/Kgd29K2vxtQFM3EIRG5/c0TnUVrLBRvSXqyKn/WriYGNtrg7m3TepJmYdCzkPFrYDk2tSehpZJaOYk88ugCEWVzjfVD7ZB+5G0VssE5LlNsagMhZIEyKPQKUVHTKSFmwALjIf7R20A6TXIWoBFodB/Jt5HIyM8UE/HPGQY7CPPqAOs7JR+xMlvvs8ndWXBXQKRJvEnTpYVntIZmvldd0P3nMiSwQOiwnKL5UCPCxGbYwtteVKTyAQdzkYR7WbYpHnJvAbY7WX8BAcYdPQYw==",
    "skyscrapers": "+SWBsGLg+K9nNGX29aGJgvPWeq6cTE5Ft5cQ58UihOc6Ie0qVb8n0lNZ4i4QV79KIY3w8yqztQoNe2ExGPHBe4uEwJfUhu3TSR4NjZzekj+9bEA6k6xJpcYw2MRtL4pSS2u3FSA+RBO3n1OnSOBNpdr18oRPQgMydjzOP8o7L/nKq+fkOiEQCogdVQTNAzKTtzrjqw+3djiC/dYR2P/ZU94P+4P7q2zY9i5F9WKsxrJPgtWn3eR5RVs34MpTqiqpPO9XGfCrjybi1LR6+z7z87NrPjzSCiYP",
    "kakuro": "0fufz0S+MoX9WOpd6KZ004hIeWTRz6ccy/wSiOj/LOICIaMIz8H1XBX0kcx6iKkx6Plm1/kKNz9hzgT7SBpp2qEGcvccXvAv9etpDc0jfcQurCnNkg9pYyS7pej9ahxWaCl1wVrkVMqWJjWRrHhli8MNU90y/bH0C2AR5EqLBJcg/napUp9J8CfVPpEFJ5UeodKehJj/m5kpDTEKsfl9YOczxAJ08hSYPzEjG0VV3QGv8N8g0wWXmKV3xkNG5lR3eEgCFymvvZDbTDqp2yU2TePP7gGyH3NMlFOL",
}


def b64(s: str) -> bytes:
    return base64.b64decode(s + "=" * ((4 - len(s) % 4) % 4))


def sjcl_decrypt(password: str, ct_b64: str) -> str:
    from Crypto.Cipher import AES

    salt = b64("sixseven+67=")
    iv = b64("sixsevenSIXSEVEN")
    key = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 6767, dklen=16)
    raw = b64(ct_b64)
    ciphertext, tag = raw[:-8], raw[-8:]
    cipher = AES.new(key, AES.MODE_CCM, nonce=iv, mac_len=8)
    cipher.update(b"")
    return cipher.decrypt_and_verify(ciphertext, tag).decode()


def decode_number16(s: str, ncells: int):
    vals = [None] * ncells
    i = n = 0
    while n < len(s) and i < ncells:
        c = s[n]
        if c.isdigit() or "a" <= c <= "f":
            vals[i] = int(c, 16)
            n += 1
            i += 1
        elif c == "-":
            vals[i] = int(s[n + 1 : n + 3], 16)
            n += 3
            i += 1
        elif c == "+":
            vals[i] = int(s[n + 1 : n + 4], 16)
            n += 4
            i += 1
        elif c == ".":
            vals[i] = -2
            n += 1
            i += 1
        elif "g" <= c <= "z":
            i += int(c, 36) - 15
            n += 1
        else:
            raise ValueError((s, n, c))
    return vals, s[n:]


def decode_tapa(s: str, ncells: int):
    vals = [None] * ncells
    c = i = 0
    while i < len(s) and c < ncells:
        ca = s[i]
        if "0" <= ca <= "8":
            vals[c] = [int(ca)]
        elif ca == "9":
            vals[c] = [1, 1, 1, 1]
        elif ca == ".":
            vals[c] = [-2]
        elif "a" <= ca <= "f":
            num = int(s[i : i + 2], 36)
            val = []
            if 360 <= num < 396:
                num -= 360
                val = [num // 6, num % 6]
            elif 396 <= num < 460:
                num -= 396
                val = [num // 16, (num % 16) // 4, num % 4]
            elif 460 <= num < 476:
                num -= 460
                val = [num // 8, (num % 8) // 4, (num % 4) // 2, num % 2]
            vals[c] = [(-2 if x == 0 else x) for x in val]
            i += 1
        elif "g" <= ca <= "z":
            c += int(ca, 36) - 16
        else:
            raise ValueError((s, i, ca))
        c += 1
        i += 1
    return vals, s[i:]


def neighbors(cell, h, w):
    r, c = cell
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < h and 0 <= nc < w:
            yield nr, nc


def connected(cells: set[tuple[int, int]], h: int, w: int) -> bool:
    if not cells:
        return False
    seen = {next(iter(cells))}
    q = deque(seen)
    while q:
        cur = q.popleft()
        for nb in neighbors(cur, h, w):
            if nb in cells and nb not in seen:
                seen.add(nb)
                q.append(nb)
    return seen == cells


def cell_token_bool(grid):
    return "".join(str(int(v)) for row in grid for v in row)


def border_token_from_regions(regions, h, w):
    bits = []
    # Coordinates follow pzpr getBits("border"): by=1..maxby-1, bx=1..maxbx-1,
    # skipping crossings and keeping odd/even border positions.
    for by in range(1, 2 * h):
        for bx in range(1, 2 * w):
            if bx % 2 == 0 and by % 2 == 0:
                continue
            if (bx + by) % 2 != 1:
                continue
            if by % 2 == 1 and bx % 2 == 0:
                r = (by - 1) // 2
                c = bx // 2 - 1
                bits.append(int(regions[r][c] != regions[r][c + 1]))
            elif by % 2 == 0 and bx % 2 == 1:
                r = by // 2 - 1
                c = (bx - 1) // 2
                bits.append(int(regions[r][c] != regions[r + 1][c]))
    return "".join(map(str, bits))


def pprint_grid(grid):
    return "\n".join(" ".join(str(x) for x in row) for row in grid)


def tapa_runs(bits):
    if sum(bits) == 0:
        return [0]
    if sum(bits) == len(bits):
        return [len(bits)]
    runs = []
    n = len(bits)
    for i, b in enumerate(bits):
        if b and not bits[(i - 1) % n]:
            k = 0
            while bits[(i + k) % n]:
                k += 1
            runs.append(k)
    return sorted(runs)


def solve_tapa():
    vals, _ = decode_tapa("q6h6g7g7o7j6m6j6l7j6r7j7j7g7j7q", 100)
    h = w = 10
    clues = {(i // w, i % w): v for i, v in enumerate(vals) if v is not None}
    s = Solver()
    x = [[Bool(f"t_{r}_{c}") for c in range(w)] for r in range(h)]
    for (r, c), clue in clues.items():
        s.add(x[r][c] == False)
        nbs = [
            (r - 1, c - 1),
            (r - 1, c),
            (r - 1, c + 1),
            (r, c + 1),
            (r + 1, c + 1),
            (r + 1, c),
            (r + 1, c - 1),
            (r, c - 1),
        ]
        valid = []
        target = sorted([v for v in clue if v >= 0])
        wildcard = sum(1 for v in clue if v < 0)
        for pat in itertools.product([0, 1], repeat=8):
            ok = True
            for bit, (nr, nc) in zip(pat, nbs):
                if not (0 <= nr < h and 0 <= nc < w) and bit:
                    ok = False
                    break
            if not ok:
                continue
            runs = tapa_runs(list(pat))
            if wildcard:
                if len(runs) == len(clue) and all(v in runs for v in target):
                    valid.append(pat)
            elif sorted(runs) == target:
                valid.append(pat)
        s.add(
            Or(
                *[
                    And(
                        *[
                            (x[nr][nc] == bool(bit))
                            if 0 <= nr < h and 0 <= nc < w
                            else True
                            for bit, (nr, nc) in zip(pat, nbs)
                        ]
                    )
                    for pat in valid
                ]
            )
        )
    for r in range(h - 1):
        for c in range(w - 1):
            s.add(PbLe([(x[r + dr][c + dc], 1) for dr in (0, 1) for dc in (0, 1)], 3))
    while s.check() == sat:
        m = s.model()
        grid = [[bool(m.eval(x[r][c])) for c in range(w)] for r in range(h)]
        shaded = {(r, c) for r in range(h) for c in range(w) if grid[r][c]}
        if connected(shaded, h, w):
            return grid, cell_token_bool(grid)
        s.add(Or(*[x[r][c] != grid[r][c] for r in range(h) for c in range(w)]))
    raise RuntimeError("no tapa solution")


def gen_connected_shapes(seed, size, allowed, h, w):
    allowed = set(allowed)
    seen = set()
    out = []

    def rec(cells):
        if len(cells) == size:
            key = tuple(sorted(cells))
            if key not in seen:
                seen.add(key)
                out.append(frozenset(cells))
            return
        frontier = set()
        for cell in cells:
            frontier.update(nb for nb in neighbors(cell, h, w) if nb in allowed and nb not in cells)
        for nb in sorted(frontier):
            # Basic reachability pruning.
            rem_allowed = allowed - cells
            q = deque([nb])
            reach = set(cells)
            reach.add(nb)
            while q and len(reach) < size:
                cur = q.popleft()
                for nxt in neighbors(cur, h, w):
                    if nxt in rem_allowed and nxt not in reach:
                        reach.add(nxt)
                        q.append(nxt)
            if len(reach) >= size:
                rec(cells | {nb})

    rec({seed})
    return out


def exact_one(s, vars_):
    s.add(PbEq([(v, 1) for v in vars_], 1))


def solve_nurikabe():
    vals, _ = decode_number16("zp6s7x7k6g6j6n7t", 100)
    h = w = 10
    clues = [(i // w, i % w, v) for i, v in enumerate(vals) if v is not None]
    clue_cells = {(r, c) for r, c, _ in clues}
    shape_vars = []
    shapes_by_clue = []
    s = Solver()
    for idx, (r, c, n) in enumerate(clues):
        allowed = {(rr, cc) for rr in range(h) for cc in range(w)} - (clue_cells - {(r, c)})
        shapes = gen_connected_shapes((r, c), n, allowed, h, w)
        vars_ = [Bool(f"n_{idx}_{j}") for j in range(len(shapes))]
        exact_one(s, vars_)
        shape_vars.extend(vars_)
        shapes_by_clue.append((shapes, vars_))
        print(f"nurikabe clue {idx} {(r,c,n)} shapes={len(shapes)}")
    cell_cover = defaultdict(list)
    for clue_idx, (shapes, vars_) in enumerate(shapes_by_clue):
        for shp, v in zip(shapes, vars_):
            for cell in shp:
                cell_cover[cell].append(v)
    for cell, vars_ in cell_cover.items():
        s.add(PbLe([(v, 1) for v in vars_], 1))
    # No 2x2 all shaded, i.e. each 2x2 has at least one island cell.
    for r in range(h - 1):
        for c in range(w - 1):
            cov = []
            for cell in ((r, c), (r + 1, c), (r, c + 1), (r + 1, c + 1)):
                cov.extend(cell_cover[cell])
            s.add(Or(*cov))
    attempts = 0
    while s.check() == sat:
        attempts += 1
        m = s.model()
        unshaded = set()
        selected = []
        for clue_idx, (shapes, vars_) in enumerate(shapes_by_clue):
            for shp, v in zip(shapes, vars_):
                if bool(m.eval(v)):
                    selected.append((clue_idx, shp, v))
                    unshaded.update(shp)
                    break
        lazy_conflicts = []
        for ai in range(len(selected)):
            _, ashape, avar = selected[ai]
            expanded = set(ashape)
            for cell in ashape:
                expanded.update(neighbors(cell, h, w))
            for bi in range(ai + 1, len(selected)):
                _, bshape, bvar = selected[bi]
                if expanded & set(bshape):
                    lazy_conflicts.append((avar, bvar))
        if lazy_conflicts:
            for avar, bvar in lazy_conflicts:
                s.add(Or(avar == False, bvar == False))
            continue
        shaded = {(r, c) for r in range(h) for c in range(w)} - unshaded
        if connected(shaded, h, w):
            grid = [[(r, c) in shaded for c in range(w)] for r in range(h)]
            print("nurikabe attempts", attempts)
            return grid, cell_token_bool(grid)
        s.add(Or(*[v == False for _, _, v in selected]))
    raise RuntimeError("no nurikabe solution")


def solve_shikaku():
    vals, _ = decode_number16("g6j7r6j6y7l66h7m7k6g6i6g66r6m6", 100)
    h = w = 10
    clues = [(i // w, i % w, v) for i, v in enumerate(vals) if v is not None]
    clue_cells = {(r, c) for r, c, _ in clues}
    candidates = []
    for idx, (r, c, n) in enumerate(clues):
        rects = []
        for rh in range(1, n + 1):
            if n % rh:
                continue
            rw = n // rh
            for r0 in range(r - rh + 1, r + 1):
                for c0 in range(c - rw + 1, c + 1):
                    if not (0 <= r0 and r0 + rh <= h and 0 <= c0 and c0 + rw <= w):
                        continue
                    cells = {(rr, cc) for rr in range(r0, r0 + rh) for cc in range(c0, c0 + rw)}
                    if cells & (clue_cells - {(r, c)}):
                        continue
                    rects.append(cells)
        candidates.append(rects)
        print(f"shikaku clue {idx} {(r,c,n)} rects={len(rects)}")
    order = sorted(range(len(clues)), key=lambda i: len(candidates[i]))
    used = set()
    chosen = [None] * len(clues)

    def rec(k):
        if k == len(order):
            return len(used) == h * w
        idx = order[k]
        for cells in candidates[idx]:
            if cells & used:
                continue
            chosen[idx] = cells
            used.update(cells)
            if rec(k + 1):
                return True
            used.difference_update(cells)
            chosen[idx] = None
        return False

    if not rec(0):
        raise RuntimeError("no shikaku solution")
    reg = [[None] * w for _ in range(h)]
    for idx, cells in enumerate(chosen):
        for r, c in cells:
            reg[r][c] = idx
    return reg, border_token_from_regions(reg, h, w)


def visibility(seq):
    mx = 0
    cnt = 0
    for x in seq:
        if x > mx:
            mx = x
            cnt += 1
    return cnt


def decode_ex_number16(s: str, n: int):
    vals = [None] * n
    e = 0
    t = 0
    while t < len(s) and e < n:
        c = s[t]
        if c.isdigit() or "a" <= c <= "f":
            vals[e] = int(c, 16)
        elif c == ".":
            vals[e] = -2
        elif c == "-":
            vals[e] = int(s[t + 1 : t + 3], 16)
            t += 2
        elif "g" <= c <= "z":
            e += int(c, 36) - 16
        e += 1
        t += 1
    return vals


def solve_skyscrapers():
    raw = decode_ex_number16("6g66n77j77n66g6", 32)
    groups = [raw[i * 8 : (i + 1) * 8] for i in range(4)]
    perms = list(itertools.permutations(range(1, 9)))
    solutions = []
    names = ["top", "bottom", "left", "right"]
    # Try the common pzpr consecutive group layouts.
    for perm_groups in itertools.permutations(range(4)):
        clue = dict(zip(names, [groups[i] for i in perm_groups]))
        row_opts = []
        for r in range(8):
            opts = []
            for p in perms:
                if clue["left"][r] is not None and visibility(p) != clue["left"][r]:
                    continue
                if clue["right"][r] is not None and visibility(reversed(p)) != clue["right"][r]:
                    continue
                opts.append(p)
            row_opts.append(opts)
        grid = []
        used_cols = [set() for _ in range(8)]

        def rec(r):
            if r == 8:
                for c in range(8):
                    col = [grid[rr][c] for rr in range(8)]
                    if clue["top"][c] is not None and visibility(col) != clue["top"][c]:
                        return
                    if clue["bottom"][c] is not None and visibility(reversed(col)) != clue["bottom"][c]:
                        return
                solutions.append((tuple(tuple(row) for row in grid), clue, perm_groups))
                return
            for p in row_opts[r]:
                if any(p[c] in used_cols[c] for c in range(8)):
                    continue
                grid.append(p)
                for c in range(8):
                    used_cols[c].add(p[c])
                rec(r + 1)
                for c in range(8):
                    used_cols[c].remove(p[c])
                grid.pop()

        rec(0)
    # Also try top, interleaved left/right, bottom.
    inter = [None] * 4
    inter[0] = raw[:8]
    inter[1] = raw[24:32]
    for lr_order in [(0, 1), (1, 0)]:
        left = [raw[8 + 2 * i + lr_order[0]] for i in range(8)]
        right = [raw[8 + 2 * i + lr_order[1]] for i in range(8)]
        for bottom_reversed in [False, True]:
            bottom = raw[24:32]
            if bottom_reversed:
                bottom = list(reversed(bottom))
            clue = {"top": raw[:8], "bottom": bottom, "left": left, "right": right}
            row_opts = []
            for r in range(8):
                opts = [
                    p
                    for p in perms
                    if (clue["left"][r] is None or visibility(p) == clue["left"][r])
                    and (clue["right"][r] is None or visibility(reversed(p)) == clue["right"][r])
                ]
                row_opts.append(opts)
            grid = []
            used_cols = [set() for _ in range(8)]

            def rec2(r):
                if r == 8:
                    for c in range(8):
                        col = [grid[rr][c] for rr in range(8)]
                        if clue["top"][c] is not None and visibility(col) != clue["top"][c]:
                            return
                        if clue["bottom"][c] is not None and visibility(reversed(col)) != clue["bottom"][c]:
                            return
                    solutions.append((tuple(tuple(row) for row in grid), clue, ("inter", lr_order, bottom_reversed)))
                    return
                for p in row_opts[r]:
                    if any(p[c] in used_cols[c] for c in range(8)):
                        continue
                    grid.append(p)
                    for c in range(8):
                        used_cols[c].add(p[c])
                    rec2(r + 1)
                    for c in range(8):
                        used_cols[c].remove(p[c])
                    grid.pop()

            rec2(0)
    uniq = {}
    for grid, clue, layout in solutions:
        token = "".join(str(v + 1) for row in grid for v in row)
        uniq[token] = (grid, clue, layout)
    print("skyscrapers candidate layouts", len(solutions), "unique tokens", len(uniq))
    return uniq


def decval(c: str) -> int:
    if "0" <= c <= "9" or "a" <= c <= "j":
        return int(c, 36)
    if "A" <= c <= "Z":
        return int(c, 36) + 10
    return -1


def decode_kakuro():
    s = "..-6m.....77m6-..6-77l-6l7-6-m..-7o7-...76o7-.66m.-7l67l....-6m.....-7m...667667"
    w = h = 9
    cells = []
    c = i = a = 0
    while i < len(s) and c < w * h:
        ca = s[i]
        if "k" <= ca <= "z":
            skip = int(ca, 36) - 19
            cells += [None] * skip
            c += skip
            i += 1
        else:
            if ca == ".":
                cells.append(("block", -1, -1))
                i += 1
            else:
                # qnum2 first, qnum second in pzpr. Treat as down, right.
                cells.append(("block", decval(ca), decval(s[i + 1])))
                i += 2
            c += 1
        if c >= w * h:
            a = i
            break
    rest = s[a:]
    top_cols = [c for c in range(w) if cells[c] is None]
    left_rows = [r for r in range(h) if cells[r * w] is None]
    top = {}
    left = {}
    k = 0
    for c in top_cols:
        top[c] = decval(rest[k])
        k += 1
    for r in left_rows:
        left[r] = decval(rest[k])
        k += 1
    return cells, top, left


def solve_kakuro():
    cells, top, left = decode_kakuro()
    h = w = 9
    x = [[None] * w for _ in range(h)]
    s = Solver()
    for r in range(h):
        for c in range(w):
            if cells[r * w + c] is None:
                x[r][c] = Int(f"k_{r}_{c}")
                s.add(x[r][c] >= 1, x[r][c] <= 9)
    runs = []
    # right/across runs
    for r in range(h):
        if r in left:
            c = 0
            run = []
            while c < w and cells[r * w + c] is None:
                run.append(x[r][c])
                c += 1
            runs.append((left[r], run))
        for c in range(w):
            cell = cells[r * w + c]
            if cell is not None:
                _, down, right = cell
                if right > 0:
                    run = []
                    cc = c + 1
                    while cc < w and cells[r * w + cc] is None:
                        run.append(x[r][cc])
                        cc += 1
                    runs.append((right, run))
    # down runs
    for c in range(w):
        if c in top:
            r = 0
            run = []
            while r < h and cells[r * w + c] is None:
                run.append(x[r][c])
                r += 1
            runs.append((top[c], run))
        for r in range(h):
            cell = cells[r * w + c]
            if cell is not None:
                _, down, right = cell
                if down > 0:
                    run = []
                    rr = r + 1
                    while rr < h and cells[rr * w + c] is None:
                        run.append(x[rr][c])
                        rr += 1
                    runs.append((down, run))
    for total, run in runs:
        if not run:
            continue
        s.add(Sum(run) == total)
        s.add(Distinct(run))
    if s.check() != sat:
        raise RuntimeError("no kakuro")
    m = s.model()
    grid = [[0] * w for _ in range(h)]
    for r in range(h):
        for c in range(w):
            if x[r][c] is not None:
                grid[r][c] = m.eval(x[r][c]).as_long()
    token = "".join(str((grid[r][c] if grid[r][c] else -1) + 1) for r in range(h) for c in range(w))
    return grid, token


def solve_fillomino():
    vals, _ = decode_number16(
        "l6h76g76g76i7i6k6o77n77g7i6k6g667h76g766h776g7h7g7h6g6i7g7g",
        100,
    )
    h = w = 10
    clues = {(i // w, i % w): v for i, v in enumerate(vals) if v is not None}
    allcells = {(r, c) for r in range(h) for c in range(w)}
    by_size = {6: [], 7: []}
    seen_global = set()
    for seed in sorted(allcells):
        for n in (6, 7):
            allowed = {cell for cell in allcells if clues.get(cell, n) == n}
            for shp in gen_connected_shapes(seed, n, allowed, h, w):
                if not any(cell in clues for cell in shp):
                    continue
                if any(clues[cell] != n for cell in shp if cell in clues):
                    continue
                key = (n, tuple(sorted(shp)))
                if key in seen_global:
                    continue
                seen_global.add(key)
                by_size[n].append(shp)
    shapes = [(6, shp) for shp in by_size[6]] + [(7, shp) for shp in by_size[7]]
    print("fillomino shapes", {k: len(v) for k, v in by_size.items()}, "total", len(shapes))
    s = Solver()
    vars_ = [Bool(f"f_{i}") for i in range(len(shapes))]
    cover = defaultdict(list)
    for i, (n, shp) in enumerate(shapes):
        for cell in shp:
            cover[cell].append(vars_[i])
    for cell in allcells:
        if not cover[cell]:
            raise RuntimeError(f"fillomino uncovered candidate cell {cell}")
        exact_one(s, cover[cell])
    # Adjacent different regions cannot have the same number.
    cell_to_shapes = defaultdict(list)
    for i, (n, shp) in enumerate(shapes):
        for cell in shp:
            cell_to_shapes[cell].append(i)
    for i, (n, shp) in enumerate(shapes):
        expanded = set()
        for cell in shp:
            expanded.update(neighbors(cell, h, w))
        for nb in expanded - set(shp):
            for j in cell_to_shapes[nb]:
                if j <= i:
                    continue
                n2, _ = shapes[j]
                if n2 == n:
                    s.add(Or(vars_[i] == False, vars_[j] == False))
    if s.check() != sat:
        raise RuntimeError("no fillomino")
    m = s.model()
    reg = [[None] * w for _ in range(h)]
    nums = [[0] * w for _ in range(h)]
    rid = 0
    for i, (n, shp) in enumerate(shapes):
        if bool(m.eval(vars_[i])):
            for r, c in shp:
                reg[r][c] = rid
                nums[r][c] = n
            rid += 1
    if any(reg[r][c] is None for r in range(h) for c in range(w)):
        raise RuntimeError("fillomino incomplete")
    return nums, reg, border_token_from_regions(reg, h, w)


def try_decrypt(name, token):
    try:
        return sjcl_decrypt(token, CT[name])
    except Exception as e:
        return None


def main():
    results = {}

    grid, token = solve_tapa()
    results["tapa"] = {"token": token, "grid": [["#" if v else "." for v in row] for row in grid], "secret": try_decrypt("tapa", token)}
    print("tapa", token, results["tapa"]["secret"])

    grid, token = solve_nurikabe()
    results["nurikabe"] = {"token": token, "grid": [["#" if v else "." for v in row] for row in grid], "secret": try_decrypt("nurikabe", token)}
    print("nurikabe", token, results["nurikabe"]["secret"])

    reg, token = solve_shikaku()
    results["shikaku"] = {"token": token, "regions": reg, "secret": try_decrypt("shikaku", token)}
    print("shikaku", token, results["shikaku"]["secret"])

    sky = solve_skyscrapers()
    sky_hits = []
    for token, (grid, clue, layout) in sky.items():
        secret = try_decrypt("skyscrapers", token)
        if secret is not None:
            sky_hits.append((token, grid, clue, layout, secret))
            print("skyscrapers HIT", layout, secret)
    results["skyscrapers"] = [
        {"token": t, "grid": g, "clue": c, "layout": l, "secret": sec}
        for t, g, c, l, sec in sky_hits
    ]
    if not sky_hits:
        print("skyscrapers no decrypt hit")

    grid, token = solve_kakuro()
    results["kakuro"] = {"token": token, "grid": grid, "secret": try_decrypt("kakuro", token)}
    print("kakuro", token, results["kakuro"]["secret"])

    nums, reg, token = solve_fillomino()
    results["fillomino"] = {"token": token, "nums": nums, "regions": reg, "secret": try_decrypt("fillomino", token)}
    print("fillomino", token, results["fillomino"]["secret"])

    (ROOT / "solve_results.json").write_text(json.dumps(results, indent=2, default=str))
    print("wrote", ROOT / "solve_results.json")


if __name__ == "__main__":
    main()
