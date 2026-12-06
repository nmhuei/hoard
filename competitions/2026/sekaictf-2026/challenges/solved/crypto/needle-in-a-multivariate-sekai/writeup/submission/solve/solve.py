#!/usr/bin/env python3
"""Forge a valid signature for b"STAGE OF SEKAI" using the recovered trapdoor form.

The trapdoor form is stored in q_coviter9.pkl.  It was recovered locally from the
200 sample signatures by covariance BKZ in this attempt.  This script uses the
same signing logic as handout/sig.py, generalized to the recovered coordinate
ordering, and prints a public signature accepted by server.py.
"""
import hashlib
import math
import pickle
import random
import sys
from pathlib import Path

from parse_data import load_pk

MSG = b"STAGE OF SEKAI"
TARGET = int.from_bytes(b"\x01" + hashlib.sha256(MSG).digest(), "big")
TRAPDOOR = Path(__file__).with_name("q_coviter9.pkl")
ROOT = Path(__file__).resolve().parents[2]
PK_PATH = ROOT / "handout" / "crypto_needle-in-a-multivariate-sekai" / "pk.sobj"


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def mat_vec(M, x):
    return [sum(M[i][j] * x[j] for j in range(len(x))) for i in range(len(M))]


def quad(G, x):
    return sum(x[i] * sum(G[i][j] * x[j] for j in range(len(x))) for i in range(len(x)))


def closest_congruent(n, p, r):
    rem = (n - r) % p
    return n - rem if rem * 2 <= p else n - rem + p


def solve_linear_mod(A, b, mod):
    """Solve row-vector x*A = b over F_mod for a square A."""
    # Convert to A^T x^T = b^T.
    m = len(A)
    aug = [[A[col][row] % mod for col in range(m)] + [b[row] % mod] for row in range(m)]
    for c in range(m):
        piv = None
        for r in range(c, m):
            if aug[r][c] % mod:
                piv = r
                break
        if piv is None:
            raise ValueError("singular modular system")
        if piv != c:
            aug[c], aug[piv] = aug[piv], aug[c]
        inv = pow(aug[c][c], -1, mod)
        for j in range(c, m + 1):
            aug[c][j] = (aug[c][j] * inv) % mod
        for r in range(m):
            if r == c:
                continue
            f = aug[r][c] % mod
            if f:
                for j in range(c, m + 1):
                    aug[r][j] = (aug[r][j] - f * aug[c][j]) % mod
    return [aug[i][m] % mod for i in range(m)]


def det_mod(A, mod):
    M = [row[:] for row in A]
    n = len(M)
    det = 1
    for c in range(n):
        piv = None
        for r in range(c, n):
            if M[r][c] % mod:
                piv = r
                break
        if piv is None:
            return 0
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            det = -det
        pv = M[c][c] % mod
        det = (det * pv) % mod
        inv = pow(pv, -1, mod)
        for r in range(c + 1, n):
            f = (M[r][c] * inv) % mod
            if f:
                for j in range(c, n):
                    M[r][j] = (M[r][j] - f * M[c][j]) % mod
    return det % mod



def is_probable_prime(n):
    """Fast Miller-Rabin probable-prime test, sufficient for randomized four_squares."""
    if n < 2:
        return False
    small = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
    for p in small:
        if n == p:
            return True
        if n % p == 0:
            return False
    d = n - 1
    s = 0
    while d % 2 == 0:
        s += 1
        d //= 2
    # A mix of small fixed bases and pseudorandom bases is quick for ~180-bit inputs.
    bases = small + [random.randrange(2, n - 2) for _ in range(8)]
    for a in bases:
        if a >= n:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def sqrt_minus_one_prime(p):
    """Return r with r^2 = -1 mod p for prime p == 1 mod 4."""
    a = 2
    while True:
        # Find a quadratic non-residue; then a^((p-1)/4) is sqrt(-1).
        if pow(a, (p - 1) // 2, p) == p - 1:
            r = pow(a, (p - 1) // 4, p)
            if (r * r + 1) % p == 0:
                return r
        a += 1


def two_squares_prime(p):
    if p == 2:
        return 1, 1
    if p % 4 != 1:
        raise ValueError("prime must be 1 mod 4")
    r = sqrt_minus_one_prime(p)
    a, b = p, r
    lim = math.isqrt(p)
    while b > lim:
        a, b = b, a % b
    c2 = p - b * b
    c = math.isqrt(c2)
    if b * b + c * c != p:
        # Try the conjugate root.
        a, b = p, p - r
        while b > lim:
            a, b = b, a % b
        c2 = p - b * b
        c = math.isqrt(c2)
    if b * b + c * c != p:
        raise ValueError("Cornacchia failed")
    return b, c


def four_squares(n, max_trials=50000):
    if n < 0:
        raise ValueError("negative four-square input")
    if n == 0:
        return [0, 0, 0, 0]
    orig = n
    r = 1
    while n % 4 == 0:
        n //= 4
        r *= 2
    nf = float(n)
    sqrtn = math.sqrt(nf)
    # Randomized Rabin-Shallit style: find n = a^2 + b^2 + prime(1 mod 4).
    for _ in range(max_trials):
        xs = [random.gauss(0.0, 1.0) for _ in range(4)]
        norm = math.sqrt(sum(x * x for x in xs)) or 1.0
        a = int(round(xs[0] / norm * sqrtn))
        b = int(round(xs[1] / norm * sqrtn))
        n0 = n - a * a - b * b
        if n0 <= 0 or n0 % 4 != 1:
            continue
        if not is_probable_prime(n0):
            continue
        c, d = two_squares_prime(int(n0))
        vals = [r * a, r * b, r * c, r * d]
        if sum(x * x for x in vals) == orig:
            random.shuffle(vals)
            return vals
    raise RuntimeError("four_squares failed")


def two_squares_easy(n):
    """Fast representation for n = 4^e * prime(1 mod 4), else None."""
    if n < 0:
        return None
    if n == 0:
        return (0, 0)
    scale = 1
    while n % 4 == 0:
        n //= 4
        scale *= 2
    if n == 1:
        return (scale, 0)
    if n % 4 != 1 or not is_probable_prime(n):
        return None
    a, b = two_squares_prime(n)
    return (scale * a, scale * b)


def extract_trapdoor(G):
    n = len(G)
    diag = [G[i][i] for i in range(n)]
    # The recovered form has exactly 16 repeated 80-bit diagonal entries: 8*p and 8*q.
    high = [i for i, d in enumerate(diag) if d.bit_length() >= 78]
    if len(high) != 16:
        raise ValueError(f"expected 16 high diagonal coordinates, got {len(high)}")
    vals = sorted(set(diag[i] for i in high))
    if len(vals) != 2:
        raise ValueError(f"expected two high diagonal values, got {vals}")
    groups = {v: [i for i in high if diag[i] == v] for v in vals}
    if any(len(g) != 8 for g in groups.values()):
        raise ValueError("high diagonal groups are not 8 and 8")
    low = [i for i in range(n) if i not in high]

    # In the original trapdoor, M2 has four all-zero rows.  This identifies the q block.
    zero_counts = {}
    for v, hs in groups.items():
        zrows = []
        for li in low:
            if all(G[h][li] == 0 for h in hs):
                zrows.append(li)
        zero_counts[v] = zrows
    q_val = None
    for v, zrows in zero_counts.items():
        if len(zrows) == 4:
            q_val = v
    if q_val is None:
        raise ValueError(f"could not identify q block zero rows: {zero_counts}")
    p_val = vals[0] if vals[1] == q_val else vals[1]
    q_idxs = groups[q_val]
    p_idxs = groups[p_val]
    A_low = zero_counts[q_val]  # rows safe to alter after q congruences
    rest_low = [i for i in low if i not in A_low]

    # M1/M2 as low x 8 matrices in this coordinate order.
    M1_full = [[G[p_idxs[j]][li] for j in range(8)] for li in low]
    M2_full = [[G[q_idxs[j]][li] for j in range(8)] for li in low]
    low_pos = {li: r for r, li in enumerate(low)}
    A = [low_pos[i] for i in A_low]
    # Choose any B rows and selected columns making the q and p systems invertible.
    import itertools
    p_selected = None
    for cols in itertools.combinations(range(8), 4):
        mat = [[M1_full[r][c] % p_val for c in cols] for r in A]
        if det_mod(mat, p_val):
            p_selected = list(cols)
            break
    if p_selected is None:
        raise ValueError("no invertible p-selected columns")
    B = None
    q_selected = None
    for rows in itertools.combinations([low_pos[i] for i in rest_low], 4):
        # Try a few row sets; in practice the first invertible one appears immediately.
        for cols in itertools.combinations(range(8), 4):
            mat = [[M2_full[r][c] % q_val for c in cols] for r in rows]
            if det_mod(mat, q_val):
                B = list(rows)
                q_selected = list(cols)
                break
        if B is not None:
            break
    if B is None:
        raise ValueError("no invertible q rows/columns")
    M0 = [[G[low[i]][low[j]] for j in range(128)] for i in range(128)]
    return {
        "p": p_val,
        "q": q_val,
        "p_idxs": p_idxs,
        "q_idxs": q_idxs,
        "low": low,
        "A": A,
        "B": B,
        "p_selected": p_selected,
        "q_selected": q_selected,
        "M1": M1_full,
        "M2": M2_full,
        "M0": M0,
    }


def sign_in_trapdoor(G, td, seed=1000):
    random.seed(seed)
    p, q = td["p"], td["q"]
    M1, M2, M0 = td["M1"], td["M2"], td["M0"]
    A, B = td["A"], td["B"]
    p_selected, q_selected = td["p_selected"], td["q_selected"]
    k = 8
    m = 128
    # Slightly conservative Gaussian width copied from the handout formula.
    u = round(math.sqrt(TARGET // (2 * k * max(p, q))))

    for attempt in range(10000):
        x1 = [round(random.gauss(0.0, u)) for _ in range(m)]
        # Force q congruences by modifying B rows.
        rhs_q = []
        for c in q_selected:
            s = sum(x1[r] * M2[r][c] for r in range(m) if r not in B)
            rhs_q.append((-s) % q)
        A_q = [[M2[r][c] % q for c in q_selected] for r in B]
        sol_q = solve_linear_mod(A_q, rhs_q, q)
        for rr, sol in zip(B, sol_q):
            x1[rr] = closest_congruent(x1[rr], q, sol)

        # Force p congruences by modifying A rows.  These rows are zero in M2, so q stays fixed.
        rhs_p = []
        for c in p_selected:
            s = sum(x1[r] * M1[r][c] for r in range(m) if r not in A)
            rhs_p.append((-s) % p)
        A_p = [[M1[r][c] % p for c in p_selected] for r in A]
        sol_p = solve_linear_mod(A_p, rhs_p, p)
        for rr, sol in zip(A, sol_p):
            x1[rr] = closest_congruent(x1[rr], p, sol)

        c1 = [sum(x1[r] * M1[r][j] for r in range(m)) for j in range(k)]
        c2 = [sum(x1[r] * M2[r][j] for r in range(m)) for j in range(k)]
        if any(c1[j] % p for j in p_selected) or any(c2[j] % q for j in q_selected):
            raise AssertionError("congruence construction failed")
        o1 = [c1[j] // p for j in p_selected]
        o2 = [c2[j] // q for j in q_selected]
        M0x = [sum(M0[i][j] * x1[j] for j in range(m)) for i in range(m)]
        xM0x = sum(x1[i] * M0x[i] for i in range(m))
        t1 = TARGET - xM0x + sum(v * v for v in o1) * p + sum(v * v for v in o2) * q
        if t1 <= 0:
            continue

        for _ in range(1000):
            d1 = [round(random.gauss(0.0, u)) for _ in range(k)]
            d2 = [round(random.gauss(0.0, u)) for _ in range(k)]
            t0 = t1
            for j in range(k):
                if j not in p_selected:
                    t0 -= d1[j] * d1[j] * p + 2 * d1[j] * c1[j]
                if j not in q_selected:
                    t0 -= d2[j] * d2[j] * q + 2 * d2[j] * c2[j]
            if t0 <= 0:
                continue

            # Find nonnegative a,b with a*p + b*q = t0.
            base_a = (t0 * pow(p, -1, q)) % q
            max_k = (t0 - base_a * p) // (p * q)
            if max_k < 0:
                continue
            sq_a = sq_b = None
            # Look for a*p + b*q = t0 where both a and b are easy sums of two squares
            # (possibly after removing powers of four).  The k range is huge, so random
            # search succeeds quickly and avoids expensive generic four-square factoring.
            for _kk_try in range(300000):
                kk = random.randint(0, max_k)
                a = base_a + kk * q
                b = (t0 - a * p) // q
                if a < 0 or b < 0 or a * p + b * q != t0:
                    continue
                ta = two_squares_easy(a)
                if ta is None:
                    continue
                tb = two_squares_easy(b)
                if tb is None:
                    continue
                sq_a = [ta[0], ta[1], 0, 0]
                sq_b = [tb[0], tb[1], 0, 0]
                random.shuffle(sq_a)
                random.shuffle(sq_b)
                break
            if sq_a is None:
                continue
            d1_try = d1[:]
            d2_try = d2[:]
            for pos, j in enumerate(p_selected):
                d1_try[j] = sq_a[pos] - o1[pos]
            for pos, j in enumerate(q_selected):
                d2_try[j] = sq_b[pos] - o2[pos]
            # Assemble vector in recovered H coordinate order.
            x = [0] * 144
            for col, idx in enumerate(td["p_idxs"]):
                x[idx] = d1_try[col]
            for col, idx in enumerate(td["q_idxs"]):
                x[idx] = d2_try[col]
            for r, idx in enumerate(td["low"]):
                x[idx] = x1[r]
            if quad(G, x) == TARGET:
                return x
        if attempt % 100 == 0:
            print(f"attempt {attempt}: still sampling", file=sys.stderr)
    raise RuntimeError("failed to sign")


def main():
    data = pickle.load(open(TRAPDOOR, "rb"))
    G = data["G"]
    V = data["T"]  # H = V^T Q V; public signature is V*x.
    td = extract_trapdoor(G)
    print(f"recovered p={td['p']} q={td['q']}", file=sys.stderr)
    print(f"p_idxs={td['p_idxs']} q_idxs={td['q_idxs']}", file=sys.stderr)
    print(f"A={td['A']} B={td['B']} p_selected={td['p_selected']} q_selected={td['q_selected']}", file=sys.stderr)
    x = sign_in_trapdoor(G, td)
    assert quad(G, x) == TARGET
    # Convert trapdoor coordinates to public coordinates: H = V^T Q V.
    sig = [sum(V[row][col] * x[col] for col in range(144)) for row in range(144)]
    Q = load_pk(str(PK_PATH))
    public_val = quad(Q, sig)
    print(f"trapdoor_value={quad(G, x)}", file=sys.stderr)
    print(f"public_value={public_val}", file=sys.stderr)
    print(f"valid={public_val == TARGET}", file=sys.stderr)
    if public_val != TARGET:
        raise SystemExit("internal verification failed")
    print(" ".join(map(str, sig)))


if __name__ == "__main__":
    main()
