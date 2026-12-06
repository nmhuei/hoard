#!/usr/bin/env python3
import hashlib
import operator
import os
import re
from pathlib import Path

P = 10000019
Q = 17
T = 42
N = 8
D = N * (N - 1) // 2
KDF_CONTEXT = b"Long-Khipu-Braids-v4.0"
NONCE = bytes.fromhex("7f8216546ff62ce246731fe8fb2d3384")
CIPHERTEXT = bytes.fromhex(
    "bf35c25852ca13f694e38bff3ff7c6597b99f5280995070401f71f5187ff0bc520459a8979d93b1012383c3d54140185ae8eea4feb53266421c018e1a434b4e739734be69d2a49b064fb6a6331"
)
TAG = bytes.fromhex("b369a66ed69d804c9ddad3cf2ecf316b")

ROOT = Path(__file__).resolve().parents[2] / "handout" / "dist-long_khipu_braids"
PARSE_SIGN = int(os.environ.get("PARSE_SIGN", "1"))
WORD_SIDE = os.environ.get("WORD_SIDE", "right")
SPECIAL_SIGN = int(os.environ.get("SPECIAL_SIGN", "-1"))


def mat_eye():
    return [[1 if i == j else 0 for j in range(D)] for i in range(D)]


def mat_mul(a, b):
    out = [[0] * D for _ in range(D)]
    for i, row in enumerate(a):
        oi = out[i]
        for k, aik in enumerate(row):
            if aik:
                bk = b[k]
                for j, bkj in enumerate(bk):
                    oi[j] = (oi[j] + aik * bkj) % P
    return out


def mat_inv(a):
    aug = [row[:] + [1 if i == j else 0 for j in range(D)] for i, row in enumerate(a)]
    for col in range(D):
        piv = None
        for r in range(col, D):
            if aug[r][col] % P:
                piv = r
                break
        if piv is None:
            raise ValueError("singular")
        aug[col], aug[piv] = aug[piv], aug[col]
        inv = pow(aug[col][col] % P, -1, P)
        aug[col] = [(x * inv) % P for x in aug[col]]
        for r in range(D):
            if r == col:
                continue
            f = aug[r][col] % P
            if f:
                aug[r] = [(x - f * y) % P for x, y in zip(aug[r], aug[col])]
    return [row[D:] for row in aug]


pair_to_idx = {}
idx_to_pair = []
for i in range(1, N + 1):
    for j in range(i + 1, N + 1):
        pair_to_idx[(i, j)] = len(idx_to_pair)
        idx_to_pair.append((i, j))


def add_col(m, col, pair, coeff):
    m[pair_to_idx[pair]][col] = (m[pair_to_idx[pair]][col] + coeff) % P


def sigma(k):
    # Bigelow/Krammer convention from the standard LK matrix formula.
    m = [[0] * D for _ in range(D)]
    q = Q % P
    t = T % P
    for col, (j, l) in enumerate(idx_to_pair):
        if k not in {j - 1, j, l - 1, l}:
            add_col(m, col, (j, l), 1)
        elif k == j - 1:
            add_col(m, col, (k, l), q)
            add_col(m, col, (k, j), q * q - q)
            add_col(m, col, (j, l), 1 - q)
        elif k == j and j != l - 1:
            add_col(m, col, (j + 1, l), 1)
        elif k == l - 1 and k != j:
            add_col(m, col, (j, k), q)
            add_col(m, col, (j, l), 1 - q)
            add_col(m, col, (k, l), -(q * q - q) * t)
        elif k == l:
            add_col(m, col, (j, l + 1), 1)
        elif k == j and j == l - 1:
            add_col(m, col, (j, l), SPECIAL_SIGN * t * q * q)
        else:
            raise AssertionError((k, j, l))
    return [[x % P for x in row] for row in m]


SIG = [None] + [sigma(i) for i in range(1, N)]
SIG_INV = [None] + [mat_inv(SIG[i]) for i in range(1, N)]


def parse_svg(path):
    text = path.read_text()
    words = []
    for g in re.findall(r'<g class="crossing">(.*?)</g>', text, flags=re.S):
        paths = re.findall(r'<path d="M ([0-9.]+) [0-9.]+ C .*?"', g)
        if len(paths) != 2:
            raise ValueError((path, len(paths), g[:120]))
        x0, x1 = (float(paths[0]), float(paths[1]))
        left = min(x0, x1)
        gen = round((left - 62.0) / 42.0) + 1
        # SVG paints later paths on top. Positive means the left/top strand is over.
        sign = PARSE_SIGN * (1 if x1 < x0 else -1)
        if not (1 <= gen <= 7):
            raise ValueError((path, gen, x0, x1))
        words.append((gen, sign))
    return words


def eval_word(word):
    m = mat_eye()
    for gen, sign in word:
        g = SIG[gen] if sign > 0 else SIG_INV[gen]
        m = mat_mul(g, m) if WORD_SIDE == "left" else mat_mul(m, g)
    return m


def eval_word_with(word, gens):
    invs = [None] + [mat_inv(g) for g in gens[1:]]
    m = mat_eye()
    for gen, sign in word:
        g = gens[gen] if sign > 0 else invs[gen]
        m = mat_mul(g, m) if WORD_SIDE == "left" else mat_mul(m, g)
    return m


def serialize_state(state):
    width = (P.bit_length() + 7) // 8
    return b"".join((int(x) % P).to_bytes(width, "big") for row in state for x in row)


def try_open(state):
    key = hashlib.sha256(KDF_CONTEXT + serialize_state(state)).digest()
    if hashlib.sha256(key + NONCE + CIPHERTEXT).digest()[:16] != TAG:
        return None
    stream = hashlib.shake_256(key + NONCE).digest(len(CIPHERTEXT))
    return bytes(operator.xor(a, b) for a, b in zip(CIPHERTEXT, stream))


def flatten(m):
    return [x for row in m for x in row]


def sparse_rref_nullspace(rows, ncols):
    pivots = {}
    for row in rows:
        row = {c: v % P for c, v in row.items() if v % P}
        while row:
            pc = min(row)
            if pc not in pivots:
                inv = pow(row[pc], -1, P)
                pivots[pc] = {c: (v * inv) % P for c, v in row.items()}
                break
            f = row[pc]
            prow = pivots[pc]
            for c, v in prow.items():
                nv = (row.get(c, 0) - f * v) % P
                if nv:
                    row[c] = nv
                elif c in row:
                    del row[c]
    pivot_cols = sorted(pivots)
    free_cols = [c for c in range(ncols) if c not in pivots]
    return pivots, pivot_cols, free_cols


def conjugator_from_standard(target, side):
    rows = []
    for a, b in zip(SIG[1:], target):
        # side="left": X*a = b*X, i.e. target = X standard X^-1.
        # side="right": a*X = X*b, i.e. target = X^-1 standard X.
        for r in range(D):
            for c in range(D):
                row = {}
                for k in range(D):
                    if side == "left":
                        v1 = a[k][c]
                        v2 = -b[r][k]
                    else:
                        v1 = a[r][k]
                        v2 = -b[k][c]
                    if v1:
                        idx = r * D + k if side == "left" else k * D + c
                        row[idx] = (row.get(idx, 0) + v1) % P
                    if v2:
                        idx = k * D + c if side == "left" else r * D + k
                        row[idx] = (row.get(idx, 0) + v2) % P
                rows.append(row)
    pivots, pivot_cols, free_cols = sparse_rref_nullspace(rows, D * D)
    print("conjugator", side, "rank", len(pivot_cols), "nullity", len(free_cols), flush=True)
    if not free_cols:
        return None
    # Try each free basis vector until it gives an invertible matrix.
    for fc in reversed(free_cols):
        vec = [0] * (D * D)
        vec[fc] = 1
        for pc in reversed(pivot_cols):
            row = pivots[pc]
            s = 0
            for c, v in row.items():
                if c != pc:
                    s = (s + v * vec[c]) % P
            vec[pc] = (-s) % P
        m = [vec[i * D:(i + 1) * D] for i in range(D)]
        try:
            mat_inv(m)
            return m
        except ValueError:
            pass
    return None


def main():
    print("conventions", {"PARSE_SIGN": PARSE_SIGN, "WORD_SIDE": WORD_SIDE, "SPECIAL_SIGN": SPECIAL_SIGN}, flush=True)
    words_bob = [parse_svg(ROOT / "cords" / f"bob_P_{i}.svg") for i in range(1, N)]
    words_alice = [parse_svg(ROOT / "cords" / f"alice_E_{i}.svg") for i in range(1, N)]
    print("bob word lengths", [len(w) for w in words_bob], flush=True)
    print("alice word lengths", [len(w) for w in words_alice], flush=True)
    print("evaluating LK words", flush=True)
    bm = [eval_word(w) for w in words_bob]
    em = [eval_word(w) for w in words_alice]

    def check_relations(name, mats):
        ok = True
        for i in range(7):
            for j in range(i + 2, 7):
                if mat_mul(mats[i], mats[j]) != mat_mul(mats[j], mats[i]):
                    print(name, "far relation fail", i + 1, j + 1, flush=True)
                    ok = False
                    return
        for i in range(6):
            lhs = mat_mul(mat_mul(mats[i], mats[i + 1]), mats[i])
            rhs = mat_mul(mat_mul(mats[i + 1], mats[i]), mats[i + 1])
            if lhs != rhs:
                print(name, "adjacent relation fail", i + 1, flush=True)
                ok = False
                return
        print(name, "satisfies braid relations:", ok, flush=True)

    check_relations("standard", SIG[1:])
    check_relations("bob", bm)
    check_relations("alice", em)
    print("solving conjugators", flush=True)
    conj = {}
    for who, mats in [("bob", bm), ("alice", em)]:
        for side in ["left", "right"]:
            x = conjugator_from_standard(mats, side)
            if x is not None:
                conj[(who, side)] = x
                print("invertible conjugator", who, side, flush=True)
    print("testing direct states", flush=True)

    candidates = []
    candidates += [("bob_P_%d" % (i + 1), x) for i, x in enumerate(bm)]
    candidates += [("alice_E_%d" % (i + 1), x) for i, x in enumerate(em)]
    sub_b_in_a = [eval_word_with(w, [None] + em) for w in words_bob]
    sub_a_in_b = [eval_word_with(w, [None] + bm) for w in words_alice]
    candidates += [(f"bobword{i}_over_alice", x) for i, x in enumerate(sub_b_in_a, 1)]
    candidates += [(f"aliceword{i}_over_bob", x) for i, x in enumerate(sub_a_in_b, 1)]
    prod = mat_eye()
    for x in sub_b_in_a:
        prod = mat_mul(x, prod)
    candidates.append(("product bobwords over alice", prod))
    prod = mat_eye()
    for x in sub_a_in_b:
        prod = mat_mul(x, prod)
    candidates.append(("product alicewords over bob", prod))
    for i, (x, y) in enumerate(zip(sub_b_in_a, sub_a_in_b), 1):
        candidates.append((f"subpair{i} AofB*BofA", mat_mul(x, y)))
        candidates.append((f"subpair{i} BofA*AofB", mat_mul(y, x)))
    for i, b in enumerate(bm):
        for j, e in enumerate(em):
            candidates.append((f"E{j+1}*P{i+1}", mat_mul(e, b)))
            candidates.append((f"P{i+1}*E{j+1}", mat_mul(b, e)))
            candidates.append((f"E{j+1}^-1*P{i+1}*E{j+1}", mat_mul(mat_mul(mat_inv(e), b), e)))
            candidates.append((f"E{j+1}*P{i+1}*E{j+1}^-1", mat_mul(mat_mul(e, b), mat_inv(e))))

    for name, st in candidates:
        pt = try_open(st)
        if pt:
            print("FOUND", name, pt)
            return

    print("testing conjugator states", flush=True)
    for name, st in conj.items():
        for label, m in [
            (f"{name}", st),
            (f"{name}^-1", mat_inv(st)),
        ]:
            pt = try_open(m)
            if pt:
                print("FOUND", label, pt)
                return
    for (bn, bs), b in list(conj.items()):
        for (an, a_s), a in list(conj.items()):
            if bn == an:
                continue
            ai = mat_inv(a)
            bi = mat_inv(b)
            combo = [
                (f"{bn}:{bs}*{an}:{a_s}", mat_mul(b, a)),
                (f"{an}:{a_s}*{bn}:{bs}", mat_mul(a, b)),
                (f"{an}:{a_s}*{bn}:{bs}^-1", mat_mul(a, bi)),
                (f"{bn}:{bs}*{an}:{a_s}^-1", mat_mul(b, ai)),
                (f"comm {an}:{a_s},{bn}:{bs}", mat_mul(mat_mul(mat_mul(a, b), ai), bi)),
                (f"comm {bn}:{bs},{an}:{a_s}", mat_mul(mat_mul(mat_mul(b, a), bi), ai)),
                (f"{an}:{a_s}^-1*{bn}:{bs}", mat_mul(ai, b)),
                (f"{bn}:{bs}^-1*{an}:{a_s}", mat_mul(bi, a)),
                (f"{bn}:{bs}^-1*{an}:{a_s}^-1", mat_mul(bi, ai)),
                (f"{an}:{a_s}^-1*{bn}:{bs}^-1", mat_mul(ai, bi)),
            ]
            for name, st in combo:
                pt = try_open(st)
                if pt:
                    print("FOUND", name, pt)
                    return
    print("no direct candidate opened")


if __name__ == "__main__":
    main()
