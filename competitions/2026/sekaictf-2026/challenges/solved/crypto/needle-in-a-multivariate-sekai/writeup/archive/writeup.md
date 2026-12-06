# needLe in a multivariate sekai — Cryptography (500 pts)

**Flag:** `SEKAI{y0U_f0uND_th3_n33dL3!!!_https://youtu.be/Sloi-L5FHBY}`

## Challenge

> Do you/your agent have enough attention to find the needle in Z^n?

**Remote:** `nc needle-in-a-multivariate-sekai.chals.sekai.team 1337`

The server (`server.py`) loads `pk.sobj`, reads a space-separated 144-integer signature from stdin, and prints the flag if and only if the signature verifies against the message `b"STAGE OF SEKAI"`.

Handout:
```
crypto_needle-in-a-multivariate-sekai/
    gen.py          # keygen + generate 200 signatures
    sig.py          # Signature class (keygen / sign / verify)
    utils.py        # helpers: sample_unimodular, sample_discrete_gaussian, …
    pk.sobj         # Sage serialised 144×144 public matrix
    output.txt      # 200 valid signatures for "message 0" … "message 199"
    flag.txt        # SEKAI{dummy_flag}  (real one on the server)
    server.py       # nc entrypoint
```

## Recon

### The scheme (DEFI-variant)

`sig.py` implements a **DEFI**-style quadratic-form signature (cf. eprint 2024/679):

- **Public key:** $M = U^T M_{\text{block}} U \in \mathbb{Z}^{144 \times 144}$ (symmetric, positive-definite, integer entries), where $U$ is a random unimodular matrix (40 random row-operation steps, coefficient bound 2).
- **Block form:** with $n = m + 2k = 128 + 16 = 144$:

$$M_{\text{block}} = \begin{pmatrix} pI_8 & 0 & M_1^T \\ 0 & qI_8 & M_2^T \\ M_1 & M_2 & M_0 \end{pmatrix}$$

where $p, q \in [2^{79}, 2^{80}]$ are random primes, $M_1, M_2 \in \mathbb{Z}^{128 \times 8}$ have entries $\approx \pm 2^{73}$, the top 4 rows of $M_2$ are zero, and $M_0 = \operatorname{round}(M_1 M_1^T/p + M_2 M_2^T/q) + S$ for a small random symmetric $S$.

- **Signature for message `msg`:** an integer vector $s \in \mathbb{Z}^{144}$ satisfying

$$s^T M s = t, \quad t = \operatorname{int}(b\texttt{"\textbackslash x01"} + \texttt{sha256(msg)}) \approx 2^{257}$$

- **Verify:** check the quadratic form equation $s^T M s = t$.

The signing procedure samples a Gaussian vector $x_1 \in \mathbb{Z}^{128}$ in the $w$-block coordinates, then forces modular congruences $x_1 M_1 \equiv 0 \pmod{p}$ and $x_1 M_2 \equiv 0 \pmod{q}$ at four selected columns each, decomposes the remainder target as $a \cdot p + b \cdot q$ and uses Rabin–Shallit four-squares to fill the $r$- and $s'$-blocks, assembles $y = (d_1 \; d_2 \; x_1) \in \mathbb{Z}^{144}$ in trapdoor coordinates, and maps $s = U_{\text{inv}} \cdot y$ to public coordinates.

**Forge target:** $t^* = 125348866609429776720945646041927024183282140132282346680271832106488173680611$ (the hash for `b"STAGE OF SEKAI"`).

### Why ordinary lattice reduction fails

After LLL/BKZ-30 on $M$, all 144 Gram-diagonal entries sit at $\approx 2^{51\text{–}52}$. The trapdoor frame vectors (first 16 columns of $U_{\text{inv}}$) have $M$-norm $\approx 2^{80}$ — they are *deep-hole* directions, far above the lattice minimum. BKZ never surfaces them.

The dual lattice $(M^{-1})$ frame norm squared is $\approx 2^{-47}$ versus generic $\approx 2^{-40}$, a gap of only $\approx 2^7$. In 144 dimensions BKZ-50 (tested over 39 minutes) uniformly returned $\approx 2^{58\text{–}60}$-bit dual norms with no visible frame separation. The dual-BKZ lane is a dead end.

## Vulnerability / key insight

### The signature-covariance attack

Given 200 legitimate signatures $s^{(0)}, \ldots, s^{(199)}$ (each in public coordinates), the signing procedure ties each signature to the hidden trapdoor block through the modular-congruence step. Specifically, the $w$-block component of every signature satisfies

$$x_1^{(i)} M_1 \equiv 0 \pmod{p_{\text{sel}}} \quad \text{and} \quad x_1^{(i)} M_2 \equiv 0 \pmod{q_{\text{sel}}}$$

for four randomly chosen column indices each. This correlates the coordinate statistics of the signatures with the hidden basis.

**Key idea.** Represent each signature $s^{(i)}$ in a candidate orthogonal basis $T$ (a $144 \times 144$ unimodular integer change-of-basis matrix). For each row $t_r$ of $T$, form the projected sample coordinates

$$b_r^{(i)} = \sum_j (T)_{rj} \cdot s^{(i)}_j$$

and compute the scaled squared length of the projected sample row:

$$\ell_r = \frac{1}{2^{86}} \sqrt{\sum_{i=0}^{199} (b_r^{(i)})^2}$$

In the *hidden* coordinate frame, the 16 frame rows correspond to $(r, s')$ block coordinates and draw from a Gaussian of width $\approx 2^{86}$; projected lengths $\ell_r \approx 1$. The 128 $w$-block rows have larger widths. A basis $T$ that aligns with the hidden frame therefore produces a cluster of exactly 16 rows with $\ell_r \approx 1$ and 128 rows with larger $\ell_r$.

**Recovery procedure.** Start from the identity (public-frame) basis. Encode the scaled projected coordinates as a $144 \times 200$ integer matrix $A$ by rounding $b_r^{(i)} / 2^{86} \cdot \mu$ for a scaling multiplier $\mu$. Run `fpylll` LLL followed by iterative BKZ-30 on $A$ (tracking the unimodular change $U$), accumulating the row-operation product $T \leftarrow U \cdot T$ after each call. Repeat, re-encoding $A$ from the updated $T$, until the length statistics converge to $(\min, \text{median}, \max) \approx (3.97, 4.15, 4.66)$ — hidden-coordinate scale.

Once $T$ converges, compute the change-of-basis form

$$G = T^{-T} \cdot Q \cdot T^{-1}$$

(where $Q$ is the public form decoded from `pk.sobj`). Because $T \approx U$ (up to column permutations inside the frame/w blocks), $G$ exposes the block structure directly: exactly 16 high diagonal entries clustering at two repeated $\approx 80$-bit prime values and 128 low entries, with the M2-zero rows visible as entire zero rows in the high-column off-diagonal.

### Why this works (general lesson)

The DEFI signing algorithm is a **Gaussian preimage sampler** that non-uniformly correlates sample coordinates with hidden sublattice structure. Aggregating 200 such samples produces an empirical **covariance matrix** whose eigenvectors approximate the hidden orthogonal basis. Reducing the matrix of projected sample coordinates forces those eigenvectors to the surface — this is the same principle as the LWE/SIS "sample statistics" attacks, applied here to a quadratic-form signature over $\mathbb{Z}$.

The recovered basis directly inverts the public quadratic form into trapdoor-shaped form, revealing both primes and the full frame. At that point the scheme is entirely broken: signing reduces to a textbook four-squares decomposition.

## Exploitation

### Step 1 — Recover the trapdoor form via covariance BKZ

Starting from the prior BKZ checkpoint (`cov_cont9999_best.pkl`, median $\ell \approx 9.52$), repeatedly call `fpy_cov_continue_any.py` (see below) with BKZ-30 and 1–5 loop passes:

```
python fpy_cov_continue_any.py cov_cont9999_best.pkl 2000 30 5 fpy_coviter2_b30.pkl
python fpy_cov_continue_any.py fpy_coviter2_b30.pkl  2000 30 5 fpy_coviter3_b30.pkl
# … repeat through coviter9
```

After 9 iterations the length statistics reach $(\min, \text{med}, \max) \approx (3.97, 4.15, 4.66)$.

### Step 2 — Transform the public form

```
python transform_q_by_cov.py fpy_coviter9_b30.pkl q_coviter9.pkl
```

`transform_q_by_cov.py` computes $T^{-1}$ via `sympy` (integer unimodular inversion), then forms $G = T^{-T} Q T^{-1}$ using exact integer arithmetic. The output `q_coviter9.pkl` stores `{'G': G, 'T': T_inv}`.

Inspect the diagonal: 16 entries with bit-length $\geq 78$, split into two groups of 8 each with values $p = 642378732174354748066531$ and $q = 822744272433445084406581$ (both $\approx 80$ bits, both prime). The remaining 128 diagonal entries are small ($< 2^{55}$).

### Step 3 — Forge the signature (`solve.py`)

With the trapdoor form in hand, `solve.py`:

1. Calls `extract_trapdoor(G)` to locate the $p$-block indices, $q$-block indices, M2-zero rows (the 4 all-zero rows in the $q$-block off-diagonal), and find invertible $4 \times 4$ submatrices $M_1[A, p_{\text{sel}}]$ and $M_2[B, q_{\text{sel}}]$.
2. Calls `sign_in_trapdoor(G, td)` which reproduces the original signing algorithm generalized to the recovered coordinate ordering: sample Gaussian $x_1$ in trapdoor $w$-coordinates, enforce $q$-congruences at rows $B$, enforce $p$-congruences at rows $A$ (safe because $A$ rows are zero in $M_2$), reduce $t_1$, then search for a split $a \cdot p + b \cdot q = t_0$ where both $a$ and $b$ are easy two-squares sums (randomized search over $k \in [0, t_0/(pq)]$, accepting when `two_squares_easy(a)` and `two_squares_easy(b)` both succeed).
3. Assembles $x \in \mathbb{Z}^{144}$ in trapdoor coordinates, asserts $G[x] = t^*$, then maps back: $\text{sig} = T \cdot x$ (the stored $T^{-1}$ acts as $T$ here — see the pkl layout), yielding a public-coordinate integer vector.
4. Independently verifies $\text{sig}^T Q \, \text{sig} = t^*$ against `pk.sobj` before printing.

```python
# solve/attempt-gpt-05/solve.py  (condensed core — full script in submission/solve/)

def extract_trapdoor(G):
    """Identify the two 80-bit prime blocks and the M2-zero rows."""
    diag = [G[i][i] for i in range(len(G))]
    high = [i for i, d in enumerate(diag) if d.bit_length() >= 78]  # exactly 16
    # group by diagonal value → p-block (8 cols) and q-block (8 cols)
    # identify q-block by M2-zero rows (4 low-coord rows whose off-diag is all zero
    # within the q-block columns)
    ...

def sign_in_trapdoor(G, td, seed=1000):
    """Reproduce the handout signing algorithm in recovered trapdoor coordinates."""
    # sample x1 ~ Gaussian(0, u) in the 128 low coordinates
    # enforce x1*M2[:,q_sel] ≡ 0 (mod q) at B rows (closest_congruent)
    # enforce x1*M1[:,p_sel] ≡ 0 (mod p) at A rows (M2-zero rows, so q stays fixed)
    # compute t1 = TARGET - x1*M0*x1 + ||o1||²*p + ||o2||²*q
    # search for a,b: a*p + b*q = t0, two_squares_easy(a) and two_squares_easy(b) succeed
    # assemble x ∈ Z^144 in trapdoor coord order, verify quad(G, x) == TARGET
    # return x
```

### Step 4 — Submit to the service

```
python solve.py > forged_signature.txt
python get_flag.py     # connects to needle-in-a-multivariate-sekai.chals.sekai.team:1337
```

`get_flag.py` reads `forged_signature.txt` and sends the 144 space-separated integers over TCP. The server checks $s^T M s = t^*$ and prints the flag.

### Full solve script

The complete `solve.py` (400 lines):

```python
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
    a = 2
    while True:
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
    A_low = zero_counts[q_val]
    rest_low = [i for i in low if i not in A_low]

    M1_full = [[G[p_idxs[j]][li] for j in range(8)] for li in low]
    M2_full = [[G[q_idxs[j]][li] for j in range(8)] for li in low]
    low_pos = {li: r for r, li in enumerate(low)}
    A = [low_pos[i] for i in A_low]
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
        "p": p_val, "q": q_val,
        "p_idxs": p_idxs, "q_idxs": q_idxs,
        "low": low, "A": A, "B": B,
        "p_selected": p_selected, "q_selected": q_selected,
        "M1": M1_full, "M2": M2_full, "M0": M0,
    }


def sign_in_trapdoor(G, td, seed=1000):
    random.seed(seed)
    p, q = td["p"], td["q"]
    M1, M2, M0 = td["M1"], td["M2"], td["M0"]
    A, B = td["A"], td["B"]
    p_selected, q_selected = td["p_selected"], td["q_selected"]
    k = 8
    m = 128
    u = round(math.sqrt(TARGET // (2 * k * max(p, q))))

    for attempt in range(10000):
        x1 = [round(random.gauss(0.0, u)) for _ in range(m)]
        rhs_q = [(-sum(x1[r] * M2[r][c] for r in range(m) if r not in B)) % q
                 for c in q_selected]
        A_q = [[M2[r][c] % q for c in q_selected] for r in B]
        sol_q = solve_linear_mod(A_q, rhs_q, q)
        for rr, sol in zip(B, sol_q):
            x1[rr] = closest_congruent(x1[rr], q, sol)

        rhs_p = [(-sum(x1[r] * M1[r][c] for r in range(m) if r not in A)) % p
                 for c in p_selected]
        A_p = [[M1[r][c] % p for c in p_selected] for r in A]
        sol_p = solve_linear_mod(A_p, rhs_p, p)
        for rr, sol in zip(A, sol_p):
            x1[rr] = closest_congruent(x1[rr], p, sol)

        c1 = [sum(x1[r] * M1[r][j] for r in range(m)) for j in range(k)]
        c2 = [sum(x1[r] * M2[r][j] for r in range(m)) for j in range(k)]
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
            base_a = (t0 * pow(p, -1, q)) % q
            max_k = (t0 - base_a * p) // (p * q)
            if max_k < 0:
                continue
            sq_a = sq_b = None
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
            x = [0] * 144
            for col, idx in enumerate(td["p_idxs"]):
                x[idx] = d1_try[col]
            for col, idx in enumerate(td["q_idxs"]):
                x[idx] = d2_try[col]
            for r, idx in enumerate(td["low"]):
                x[idx] = x1[r]
            if quad(G, x) == TARGET:
                return x
    raise RuntimeError("failed to sign")


def main():
    data = pickle.load(open(TRAPDOOR, "rb"))
    G = data["G"]
    V = data["T"]   # H = V^T Q V  →  public sig = V * x
    td = extract_trapdoor(G)
    x = sign_in_trapdoor(G, td)
    assert quad(G, x) == TARGET
    sig = [sum(V[row][col] * x[col] for col in range(144)) for row in range(144)]
    Q = load_pk(str(PK_PATH))
    public_val = quad(Q, sig)
    print(f"valid={public_val == TARGET}", file=sys.stderr)
    if public_val != TARGET:
        raise SystemExit("internal verification failed")
    print(" ".join(map(str, sig)))


if __name__ == "__main__":
    main()
```

## Flag + lesson

`SEKAI{y0U_f0uND_th3_n33dL3!!!_https://youtu.be/Sloi-L5FHBY}`

The DEFI quadratic-form signature leaks its trapdoor through sample covariance. Although the hidden frame vectors are invisible to any standard short-vector algorithm on $M$ or $M^{-1}$ (deep-hole, gap too small for BKZ in 144 dimensions), the signing procedure's Gaussian preimage sampler non-uniformly weights coordinate directions along the frame. Rotating the $144 \times 200$ projected-sample matrix into short rows via iterative `fpylll` BKZ-30 on the scaled statistics matrix recovers a basis that, when used to transform $Q$, exposes the block-diagonal trapdoor structure directly — two repeated 80-bit primes on the diagonal, M2-zero rows in plain sight. The lesson: **quadratic-form / lattice-trapdoor schemes can be broken through sample-coordinate statistics (a covariance/BKZ attack) even when classic lattice-reduction on the public form yields no useful information**. The technique generalises to any scheme whose signing oracle is an orthogonal Gaussian preimage sampler whose coordinate variances differ across blocks.
