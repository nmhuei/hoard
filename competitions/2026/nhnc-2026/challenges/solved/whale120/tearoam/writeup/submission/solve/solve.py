#!/usr/bin/env python3
"""TEARoam (NHNC 2026, whale120) -- CA private-key recovery.

Recovers the TEARoam federation CA's RSA private key via known-high-bits
Coppersmith, using `s` (the high ~516 bits of the secret prime `p`) decoded
from the 9 Lucas-sequence discrete-log leaks published in `gen_ca_log.txt`
(see writeup/archive/writeup.md "Vulnerability / key insight" for the BSGS+CRT
decoding of `s` from those triples -- that decoding step is not re-derived here,
`s` is given as the already-recovered constant).

Bound check: X = 2^508 vs Coppersmith's n^(1/4) = 2^512 for a degree-1, beta=0.5
polynomial -- only 4 bits of slack, forcing a large (m=87, t=88, dim=175)
Howgrave-Graham lattice reduced with `flatter` (plain LLL/BKZ is impractical at
this size; a quick small-m attempt, e.g. Sage's small_roots(epsilon=1/100),
finds nothing -- verified empirically).

Requires: the `flatter` binary on PATH (https://github.com/keeganryan/flatter).
Runtime: minutes (the 175x175 flatter reduction is the expensive step).
"""
import subprocess
import sys

sys.set_int_max_str_digits(0)

# TEARoam CA modulus (from radsecproxy/certs/ca.crt)
n = 17253232154735261892658403389395078893161518805541813834092249590052814764601052732745091262786329705308654716421340923472232665348575603779198197469287328789986597194345464229476503342807872766948410659221714503669919008447321758407800152062765728586648362650719420941046111367052660626444102272783969124749869239284216871425041073004357538837966273538919123051507456195596948582910245580466287185080700444656388035359671007183912277267018278036806603476189993361284347316530989294319722251232852976848349500936280079462375960612303616628499575602168982082039272819191063173231197934966006052259797808107678363651707

# s = p >> 508, recovered by BSGS+CRT over the 9 (r_i, a_i, f_i) leaks in gen_ca_log.txt
s = 177952335117050766702770246656441454225537853430470785425728983265259954662447302610987892392425324614524734211566013569344852309007183436461815221190819821
B = 1 << 508
c = (s * B) % n


# --- Howgrave-Graham lattice for f(x) = x + c (monic, deg 1), root x0 = p - c, |x0| < X ---
def poly_mul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                r[i + j] += ai * bj
    return r


def poly_pow(a, e):
    r = [1]
    for _ in range(e):
        r = poly_mul(r, a)
    return r


def build_lattice(n, c, X, m, t):
    f = [c, 1]
    rows = []
    for i in range(m):
        scaled = [coef * n ** (m - i) for coef in poly_pow(f, i)]
        rows.append(scaled)
    fm = poly_pow(f, m)
    for i in range(t):
        rows.append([0] * i + fm)
    ncols = max(len(r) for r in rows)
    return [[(r[k] if k < len(r) else 0) * (X ** k) for k in range(ncols)] for r in rows], ncols


def flatter_reduce(mat):
    text = "[" + " ".join("[" + " ".join(str(x) for x in row) + "]" for row in mat) + "]"
    out = subprocess.run(["flatter"], input=text, capture_output=True, text=True, timeout=1800).stdout
    rows, depth, cur = [], 0, ""
    for ch in out.strip()[1:-1]:
        if ch == "[":
            depth += 1
            cur = "" if depth == 1 else cur
        elif ch == "]":
            depth -= 1
            if depth == 0:
                rows.append([int(x) for x in cur.split()])
        else:
            cur += ch
    return rows


def int_roots(coeffs_lh, X):
    while coeffs_lh and coeffs_lh[-1] == 0:
        coeffs_lh.pop()

    def ev(x):
        r = 0
        for co in reversed(coeffs_lh):
            r = r * x + co
        return r

    pts = sorted({0, X, -X} | {sgn * (1 << k) for k in range(X.bit_length() + 1) for sgn in (1, -1)})
    roots = set()
    for a, b in zip(pts, pts[1:]):
        fa, fb = ev(a), ev(b)
        if fa == 0:
            roots.add(a)
        if fb == 0:
            roots.add(b)
        if fa == 0 or fb == 0 or fa * fb > 0:
            continue
        lo, hi, flo = a, b, fa
        while hi - lo > 1:
            mid = (lo + hi) // 2
            fm = ev(mid)
            if fm == 0:
                roots.add(mid)
                break
            if flo * fm < 0:
                hi = mid
            else:
                lo, flo = mid, fm
    return sorted(roots)


def recover_ca_key(m=87, t=88):
    mat, ncols = build_lattice(n, c, B, m, t)
    for row in flatter_reduce(mat):
        g = [row[k] // (B ** k) for k in range(ncols)]
        for x0 in int_roots(g, B):
            p = c + x0
            if 1 < p < n and n % p == 0:
                q = n // p
                e = 65537
                d = pow(e, -1, (p - 1) * (q - 1))
                return p, q, d
    return None


if __name__ == "__main__":
    result = recover_ca_key()
    if result is None:
        print("no root in this basis")
        raise SystemExit(1)
    p, q, d = result
    print("p =", p)
    print("q =", q)
    print("d =", d)
    print("n % p == 0:", n % p == 0)
