#!/usr/bin/env python3
"""Solve orbital-strike.

The attack is fully offline and uses only the printed orbit/ciphertext in the
handout.  It recovers p and a from short sliding-window relations whose
polynomials share the hidden root a modulo p, then recovers P by rational
reconstruction on root relations, recovers the first moon difference by a small
HNP/CVP step, and finally decrypts AES under the recovered initial outer state X.
"""
from __future__ import annotations

import itertools
import math
import re
from fractions import Fraction
from pathlib import Path
from typing import Iterable

import mpmath as mp
import sympy as sp
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from sympy.polys.domains import ZZ
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

ROOT = Path(__file__).resolve().parents[2]
CHALL = ROOT / "handout" / "crypto_orbital-strike" / "chall.py"

# Precomputed short relation bases.  These are deterministic LLL outputs derived
# from the public orbit differences; the script verifies them before use.  Keeping
# them here makes the final solve fast and avoids depending on long LLL runs.
BASE_RELATIONS = [
    [1204217, 1521108, 3336200, 481172, 3639811, 2189084, -145091, -6156646, 715681, 639898, 2597340, -187045],
    [-1865673, 2496867, -169511, -1828649, -850370, -2559535, -950192, -5512782, 232399, -1026169, -4964609, 3677000],
    [21790, 2994256, -729389, -78641, -2444611, -2646891, -2519374, 6737719, 4876463, -3147118, 5792134, -545125],
    [-2129699, -2858467, -3651458, 311422, -3333442, -1178613, 2483746, 188610, -5702916, 830139, 2460153, -5616056],
    [-2275646, 1667900, 5646479, -3515248, 2150254, -2525074, -1853504, 2446800, -5661852, 2605646, 1359722, -2903507],
    [2321677, 278738, -4601246, 6682255, 5630506, 1653413, -3430838, -2586687, -1115576, -7224648, 3711484, -3824406],
    [-2611475, -2740231, -2221946, -7737709, 2445117, -251820, 29267, -622396, -3181248, 8460401, 4946687, -224295],
    [-3736459, -5715328, 1150493, -6322279, 2075374, -373512, -3912770, -2580981, 1521375, -911907, -2192687, -681028],
    [-1691861, 265378, -4556228, 2959949, 3497207, -7876421, 2394748, -1921500, 5128809, 3505376, -557714, 3208312],
    [10403663, -4528356, 5124642, 1586003, -2299713, -519910, -865149, -2786217, 1672943, -1223970, 1122304, 339509],
    [-3794166, 1588410, 1560186, 7886477, -3103090, 330434, -3693340, 2679725, -3210045, 1145116, 7138752, 2864488],
]

ALL_EXACT_L11_RELATIONS = [
    [-4479613406849148785599857738, -6298375123816238361517188877, 5739334404288889122055998828, 17759489680375833925492488710, -5883244282276282653480984648, -2477387062996308247929994154, 1769913145330021175569302445, -1441514884135062572183892484, -4772829258603255683812236710, -3213159897534400491973761208, -7764060692104431074267354924],
    [-3272151649424876613383929626, 11029221257091001907678323929, 2307560283236818991351600182, 17087575797151102539088428981, 12017291295351448811190681245, -4755090896086433652389579533, 21424100662189395084762892279, 12596456750535189542935743642, 12237656811475790856580379632, 17240138934428345501286882636, 3637918644130483509134904258],
    [4175394261264199020070346475, 19101056117597317890830673384, -2478620475537149395785286697, 1092696276658888188657685834, 12552425113067844930455216747, -18274705553728421265456380752, 1170202677089256629651353255, -753932347324713432145971987, -10148603023510100333577706997, 6644604025360322053187296977, 3441467969777890468749914437],
    [-13933360428870900429382529298, -12862912878400690035161640059, -9674667626884433094200384576, 1346664612737058925163679837, -13742407874629327592335324317, -4963714580849151829261891568, 6126539764045176192102037593, -13272547942148603042280980395, 8512076474302936568040408225, -17894359750655590530688761, -2187509906904596325913689057],
    [-5587595725277501029979612139, -22253680735686364360597883025, -5422334735853447093445671245, -8921992416955931751442618722, -9224103765226448459475484378, 1410918376928581600995372144, -5147703650473364245391374207, 1772086260576037142291700712, -2319186554852292412598133970, 3132049196856645209804834936, -975089810397294231406115016],
    [20746155142330311128681665122, 8114236675317766635351286586, -11830735526311368495785537701, -2400523516449731157862884220, 1949883070731060642577428521, 5535003703275741103877524776, 6522200260082183553470131664, -57198786921717435409556994, -2596516816802285888124536984, -3449024241629302339107184226, -4163047226894778301658395938],
]



def load_constants() -> tuple[list[int], bytes]:
    text = CHALL.read_text()
    orbit_src = re.findall(r"orbit = \[(.*?)\]", text, flags=re.S)[-1]
    orbit = [int(x.strip()) for x in orbit_src.split(",") if x.strip()]
    star = bytes.fromhex(re.findall(r"star = '([0-9a-f]+)'", text)[-1])
    return orbit, star


def dot(a: Iterable[int], b: Iterable[int]) -> int:
    return sum(x * y for x, y in zip(a, b))


def lll_reduce(rows: list[list[int]], *, delta: str = "0.75", prec_bits: int = 1800) -> list[list[int]]:
    """Small floating-point LLL, adequate for the low-dimensional lattices here."""
    if not rows:
        return []
    mp.mp.dps = int(prec_bits * 0.30103) + 40
    B = [list(map(int, row)) for row in rows]
    n = len(B)
    m = len(B[0])
    delta_mpf = mp.mpf(delta)

    mu = [[mp.mpf(0) for _ in range(n)] for __ in range(n)]
    bstar = [[mp.mpf(0) for _ in range(m)] for __ in range(n)]
    norm = [mp.mpf(0) for _ in range(n)]

    def gram_schmidt() -> None:
        for i in range(n):
            v = [mp.mpf(x) for x in B[i]]
            for j in range(i):
                if norm[j] == 0:
                    mu[i][j] = mp.mpf(0)
                else:
                    mu[i][j] = mp.fsum(mp.mpf(B[i][t]) * bstar[j][t] for t in range(m)) / norm[j]
                if mu[i][j]:
                    for t in range(m):
                        v[t] -= mu[i][j] * bstar[j][t]
            bstar[i] = v
            norm[i] = mp.fsum(x * x for x in v)

    gram_schmidt()
    k = 1
    while k < n:
        for j in range(k - 1, -1, -1):
            q = int(mp.nint(mu[k][j]))
            if q:
                B[k] = [B[k][t] - q * B[j][t] for t in range(m)]
                gram_schmidt()
        if norm[k] >= (delta_mpf - mu[k][k - 1] ** 2) * norm[k - 1]:
            k += 1
        else:
            B[k], B[k - 1] = B[k - 1], B[k]
            gram_schmidt()
            k = max(k - 1, 1)
    return B


def kernel_basis_one_row(values: list[int]) -> list[list[int]]:
    """Saturated integer kernel basis for one row vector."""
    mat = DomainMatrix([[ZZ(v) for v in values]], (1, len(values)), ZZ)
    smf, _left, right = smith_normal_decomp(mat)
    assert int(smf.to_list()[0][0]) == math.gcd(*values)
    T = right.to_Matrix()
    basis: list[list[int]] = []
    for j in range(1, len(values)):
        col = [int(T[i, j]) for i in range(len(values))]
        assert sum(col[i] * values[i] for i in range(len(values))) == 0
        basis.append(col)
    return basis


def add_kernel_constraint(basis: list[list[int]], row: list[int], *, prec_bits: int, delta: str) -> list[list[int]]:
    """Given a basis for previous constraints, impose one additional row·x=0."""
    vals = [dot(row, v) for v in basis]
    rels = kernel_basis_one_row(vals)
    n = len(basis[0])
    new_basis: list[list[int]] = []
    for rel in rels:
        v = [0] * n
        for coeff, bvec in zip(rel, basis):
            if coeff:
                for j in range(n):
                    v[j] += coeff * bvec[j]
        assert dot(row, v) == 0
        new_basis.append(v)
    return lll_reduce(new_basis, prec_bits=prec_bits, delta=delta)


def all_exact_l11_relations(G: list[int]) -> list[list[int]]:
    """Return verified precomputed length-11 relations for G windows 0, 1, 2."""
    rows = [[G[t + j] for j in range(11)] for t in range(3)]
    rels = [row[:] for row in ALL_EXACT_L11_RELATIONS]
    for c in rels:
        assert all(dot(row, c) == 0 for row in rows)
    return rels


def recover_p_a(G: list[int]) -> tuple[int, int]:
    x = sp.symbols("x")
    rels = all_exact_l11_relations(G)
    polys_zz = [sp.Poly(sum(c[i] * x**i for i in range(len(c))), x, domain=sp.ZZ) for c in rels]

    # The first six short relations are in the hidden subspace C(a)=0 mod p.
    # Their pairwise resultants therefore share the 311-bit prime p.
    resultants = []
    for i, j in itertools.combinations(range(6), 2):
        resultants.append(abs(int(sp.resultant(polys_zz[i].as_expr(), polys_zz[j].as_expr(), x))))
    shared = 0
    for r in resultants:
        shared = math.gcd(shared, r)
    factors = sp.factorint(shared)
    p_candidates = [int(q) for q in factors if int(q).bit_length() == 311 and sp.isprime(int(q))]
    if not p_candidates:
        raise RuntimeError(f"could not extract p from resultant gcd: {shared}")
    p = p_candidates[0]

    polys_mod = [sp.Poly(sum((ci % p) * x**i for i, ci in enumerate(c)), x, modulus=p) for c in rels[:6]]
    gpoly = polys_mod[0]
    for poly in polys_mod[1:]:
        gpoly = sp.gcd(gpoly, poly)
    if gpoly.degree() != 1:
        raise RuntimeError(f"expected linear gcd modulo p, got degree {gpoly.degree()}")
    coeffs = [int(c) for c in gpoly.all_coeffs()]
    a = (-coeffs[1] * pow(coeffs[0], -1, p)) % p
    return p, a


def rational_reconstruct(r: int, m: int, bound: int) -> tuple[int, int]:
    """Return n,d with |n|,d < bound and n/d == r (mod m)."""
    r %= m
    u0, u1, u2 = m, 1, 0
    v0, v1, v2 = r, 0, 1
    while abs(v0) > bound:
        q = u0 // v0
        u0, u1, u2, v0, v1, v2 = v0, v1, v2, u0 - q * v0, u1 - q * v1, u2 - q * v2
    n, d = v0, v2
    if d < 0:
        n, d = -n, -d
    if not (d and abs(n) < bound and d < bound and (n * pow(d, -1, m) - r) % m == 0):
        raise RuntimeError("rational reconstruction failed")
    return n, d


def base_g_kernel(G: list[int]) -> tuple[list[list[int]], list[int], list[int]]:
    """Return verified precomputed short basis for relations on the 12 g values."""
    g = G[:12]
    d = G[1:13]
    basis = [row[:] for row in BASE_RELATIONS]
    for c in basis:
        assert dot(c, g) == 0
    return basis, g, d


def recover_P(base: list[list[int]], d: list[int], p: int, a: int) -> int:
    evals = [sum((ci % p) * pow(a, i, p) for i, ci in enumerate(c)) % p for c in base]
    raw = kernel_basis_one_row(evals + [-p])
    root_rel_coeffs = lll_reduce(raw, prec_bits=1000, delta="0.51")

    zvals: list[int] = []
    for rel in root_rel_coeffs:
        u = rel[:-1]
        c = [0] * 12
        for coeff, bvec in zip(u, base):
            if coeff:
                for j in range(12):
                    c[j] += coeff * bvec[j]
        assert sum((ci % p) * pow(a, i, p) for i, ci in enumerate(c)) % p == 0
        zvals.append(dot(c, d))

    z0 = zvals[0] % p
    fracs = []
    for z in zvals:
        ratio = (z % p) * pow(z0, -1, p) % p
        fracs.append(rational_reconstruct(ratio, p, 1 << 130))

    denom_lcm = 1
    for _n, den in fracs:
        denom_lcm = math.lcm(denom_lcm, den)
    nvec = [num * (denom_lcm // den) for num, den in fracs]
    common = 0
    for n in nvec:
        common = math.gcd(common, abs(n))
    nvec = [n // common for n in nvec]

    candidates = {(-z % p) * pow(n % p, -1, p) % p for z, n in zip(zvals, nvec) if n}
    if len(candidates) != 1:
        raise RuntimeError(f"inconsistent P candidates: {candidates}")
    P = candidates.pop()
    if P.bit_length() != 256 or not sp.isprime(P):
        raise RuntimeError(f"bad P candidate: {P}")
    return P


def babai_nearest(rows: list[list[int]], target: list[int], *, prec_bits: int = 1200) -> list[int]:
    """Babai nearest-plane approximation for a row-basis lattice."""
    mp.mp.dps = int(prec_bits * 0.30103) + 50
    n = len(rows)
    m = len(rows[0])
    bstar: list[list[mp.mpf]] = []
    norm: list[mp.mpf] = []
    for i in range(n):
        v = [mp.mpf(x) for x in rows[i]]
        for j in range(i):
            mu = mp.fsum(mp.mpf(rows[i][t]) * bstar[j][t] for t in range(m)) / norm[j]
            for t in range(m):
                v[t] -= mu * bstar[j][t]
        bstar.append(v)
        norm.append(mp.fsum(x * x for x in v))

    residual = [mp.mpf(x) for x in target]
    coeffs = [0] * n
    for i in reversed(range(n)):
        q = int(mp.nint(mp.fsum(residual[t] * bstar[i][t] for t in range(m)) / norm[i]))
        coeffs[i] = q
        if q:
            for t in range(m):
                residual[t] -= mp.mpf(q) * mp.mpf(rows[i][t])

    close = [0] * m
    for q, row in zip(coeffs, rows):
        if q:
            for t in range(m):
                close[t] += q * row[t]
    return close


def recover_D(base: list[list[int]], d: list[int], p: int, a: int, P: int) -> int:
    evals = [sum((ci % p) * pow(a, i, p) for i, ci in enumerate(c)) % p for c in base]
    zvals = [dot(c, d) for c in base]
    invP = pow(P, -1, p)
    bs = [(e * invP) % p for e in evals]
    ts = [(z * invP) % p for z in zvals]

    # Four samples are enough: n_i = D*b_i - t_i (mod p) are only about 80 bits.
    m = 4
    Bscale = p // (1 << 80)
    rows: list[list[int]] = []
    for i in range(m):
        row = [0] * (m + 1)
        row[i] = p * Bscale
        rows.append(row)
    rows.append([bs[i] * Bscale for i in range(m)] + [1])
    target = [ts[i] * Bscale for i in range(m)] + [0]
    red = lll_reduce(rows, prec_bits=1000, delta="0.51")
    close = babai_nearest(red, target, prec_bits=1200)

    for D in (close[-1] % p, (-close[-1]) % p):
        ns = []
        for b, t in zip(bs, ts):
            n = (D * b - t) % p
            if n > p // 2:
                n -= p
            ns.append(n)
        if max(abs(n).bit_length() for n in ns) < 120:
            return D
    raise RuntimeError("failed to recover D")


def recover_A_X_flag(orbit: list[int], star: bytes, p: int, a: int, P: int, D: int) -> tuple[int, int, int, bytes]:
    G = [orbit[i + 1] - orbit[i] for i in range(13)]
    g = G[:12]
    d = G[1:13]

    deltas: list[int] = []
    A_sets: list[set[int]] = []
    for i in range(12):
        r = (D * pow(a, i, p)) % p
        opts = [r, r - p]
        vals = {((d[i] - delta) % P) * pow(g[i] % P, -1, P) % P for delta in opts}
        A_sets.append(vals)
    common = set.intersection(*A_sets)
    if len(common) != 1:
        raise RuntimeError(f"could not identify A: {common}")
    A = common.pop()

    for i in range(12):
        r = (D * pow(a, i, p)) % p
        opts = [r, r - p]
        good = [delta for delta in opts if ((d[i] - delta) % P) * pow(g[i] % P, -1, P) % P == A]
        if len(good) != 1:
            raise RuntimeError("ambiguous delta sign")
        deltas.append(good[0])

    # Determine which lift of delta_1 = m_2 - m_1 is compatible with some valid
    # m_2, then use only m_1 mod P to recover X.
    r2 = (orbit[1] - A * orbit[0]) % P
    cum = [0]
    s = 0
    for delta in deltas:
        s += delta
        cum.append(s)
    lo = max(-c for c in cum)
    hi = min(p - 1 - c for c in cum)
    delta1_res = (D * pow(a, -1, p)) % p
    delta1_candidates = []
    for delta1 in (delta1_res, delta1_res - p):
        L = max(lo, delta1)
        H = min(hi, p - 1 + delta1)
        hmin = (L - r2 + P - 1) // P
        hmax = (H - r2) // P
        if hmin <= hmax:
            delta1_candidates.append((delta1, hmin))
    if len(delta1_candidates) != 1:
        raise RuntimeError(f"ambiguous delta1: {delta1_candidates}")
    delta1, h = delta1_candidates[0]
    m2 = r2 + h * P
    m1 = m2 - delta1
    m_values = [m1, m2] + [m2 + c for c in cum[1:]]
    assert len(m_values) == 14 and all(0 <= m < p for m in m_values)

    # Verify the recovered inner and outer recurrences.
    b = (m_values[1] - a * m_values[0]) % p
    for i in range(13):
        assert (a * m_values[i] + b) % p == m_values[i + 1]

    X = ((orbit[0] - (m1 % P)) % P) * pow(A, -1, P) % P
    x = X
    for i in range(14):
        x = (A * x + m_values[i]) % P
        assert x == orbit[i]

    dec = Cipher(algorithms.AES(X.to_bytes(32, "big")), modes.ECB()).decryptor()
    padded = dec.update(star) + dec.finalize()
    pad = padded[-1]
    if not (1 <= pad <= 16 and padded.endswith(bytes([pad]) * pad)):
        raise RuntimeError(f"bad AES padding: {padded!r}")
    return A, X, b, padded[:-pad]


def main() -> None:
    orbit, star = load_constants()
    G = [orbit[i + 1] - orbit[i] for i in range(13)]

    p, a = recover_p_a(G)
    print(f"p = {p}")
    print(f"a = {a}")

    base, _g, d = base_g_kernel(G)
    P = recover_P(base, d, p, a)
    print(f"P = {P}")

    D = recover_D(base, d, p, a, P)
    print(f"D = {D}")

    A, X, b, flag = recover_A_X_flag(orbit, star, p, a, P, D)
    print(f"A = {A}")
    print(f"X = {X}")
    print(f"b = {b}")
    print(flag.decode())


if __name__ == "__main__":
    main()
