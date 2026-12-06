#!/usr/bin/env python3
from itertools import combinations_with_replacement
from pathlib import Path

P = 5
S = 4
N_DIGITS = 5


def digits(v, base=S, n=N_DIGITS):
    out = []
    for _ in range(n):
        out.append(v % base)
        v //= base
    return out


def modinv(a, p=P):
    return pow(a % p, p - 2, p)


def solve_linear_mod(mat, rhs, p=P):
    a = [row[:] + [b % p] for row, b in zip(mat, rhs)]
    nrow, ncol = len(a), len(mat[0])
    pivots = []
    r = 0
    for c in range(ncol):
        pivot = None
        for i in range(r, nrow):
            if a[i][c] % p:
                pivot = i
                break
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inv = modinv(a[r][c], p)
        a[r] = [(x * inv) % p for x in a[r]]
        for i in range(nrow):
            if i != r and a[i][c] % p:
                f = a[i][c] % p
                a[i] = [(x - f * y) % p for x, y in zip(a[i], a[r])]
        pivots.append(c)
        r += 1
        if r == nrow:
            break
    for row in a:
        if all(x % p == 0 for x in row[:ncol]) and row[ncol] % p:
            return None
    sol = [0] * ncol
    for row_i, col in enumerate(pivots):
        sol[col] = a[row_i][ncol] % p
    return sol


def monomial_exponents(max_degree):
    exps = [(0, 0, 0, 0, 0)]
    for degree in range(1, max_degree + 1):
        for combo in combinations_with_replacement(range(N_DIGITS), degree):
            e = [0] * N_DIGITS
            for idx in combo:
                e[idx] += 1
            exps.append(tuple(e))
    return exps


def eval_features(ds, exps):
    row = []
    for exp in exps:
        v = 1
        for d, e in zip(ds, exp):
            v = (v * pow(d, e, P)) % P
        row.append(v)
    return row


def fit_degree(xs, ys, degree):
    exps = monomial_exponents(degree)
    mat = [eval_features(x, exps) for x in xs]
    sol = solve_linear_mod(mat, ys)
    if sol is None:
        return None, exps
    preds = [sum(c * f for c, f in zip(sol, row)) % P for row in mat]
    ok = sum(a == b for a, b in zip(preds, ys))
    return (sol, ok, preds), exps


def main():
    lut_path = Path("inputs/lut")
    lut = list(map(int, lut_path.read_text().split()))
    xs = [digits(i) for i in range(len(lut))]
    out_digits = [digits(y) for y in lut]
    lines = [f"lut_len={len(lut)} permutation={sorted(lut)==list(range(len(lut)))}"]
    for od in range(N_DIGITS):
        ys = [d[od] for d in out_digits]
        lines.append(f"output_digit={od}")
        for degree in range(1, 6):
            fit, exps = fit_degree(xs, ys, degree)
            if fit is None:
                lines.append(f"  degree<={degree}: inconsistent features={len(exps)}")
                continue
            sol, ok, _ = fit
            lines.append(f"  degree<={degree}: exact={ok==len(xs)} accuracy={ok}/{len(xs)} features={len(exps)}")
            if ok == len(xs):
                terms = [(coef, exp) for coef, exp in zip(sol, exps) if coef]
                lines.append(f"    exact_terms={terms[:80]}")
                break
    Path("affine_lut_bypass_report.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
