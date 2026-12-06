#!/usr/bin/env python3
from __future__ import annotations

import argparse
from typing import Dict, List, Sequence, Tuple

from fpylll import CVP, IntegerMatrix, LLL

import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("rl", HERE / "ec_lcg_recurrence_lattice.py")
rl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rl)

Mon = Tuple[int, ...]
Poly = Dict[Mon, int]


def centered(c: int, p: int) -> int:
    c %= p
    if c > p // 2:
        c -= p
    return c


def multiply_var(poly: Poly, idx: int, n: int) -> Poly:
    out: Poly = {}
    for mon, c in poly.items():
        m = list(mon)
        m[idx] += 1
        out[tuple(m)] = out.get(tuple(m), 0) + c
    return out


def split_const(poly: Poly, p: int):
    zero = tuple([0] * len(next(iter(poly))))
    const = centered(poly.get(zero, 0), p)
    terms = {m: centered(c, p) for m, c in poly.items() if m != zero and c % p}
    return terms, centered(-const, p)


def build_rows(states, p, a, b, gx, n: int, multiply: bool):
    rows = []
    rhs = []
    polys = [rl.recurrence_poly(states, i, gx, a, b, p, n) for i in range(1, n - 1)]
    for i, f in enumerate(polys, start=1):
        for poly in [f] + ([multiply_var(f, j, n) for j in (i - 1, i, i + 1)] if multiply else []):
            t, c = split_const(poly, p)
            rows.append(t)
            rhs.append(c)
    monomials = sorted(set().union(*(r.keys() for r in rows)), key=lambda m: (sum(m), m))
    # Ensure degree-1 variables are present and first in a recoverable way.
    for i in range(n):
        m = tuple(1 if j == i else 0 for j in range(n))
        if m not in monomials:
            monomials.insert(i, m)
    monomials = sorted(set(monomials), key=lambda m: (sum(m), m))
    return rows, rhs, monomials


def solve_cvp(rows: Sequence[Poly], rhs: Sequence[int], monomials: Sequence[Mon], p: int, delta: int, eq_mul: int, use_babai: bool):
    r = len(rows)
    ncols = len(monomials)
    max_deg = max(sum(m) for m in monomials)
    W = delta ** max_deg
    bounds = [delta ** sum(m) for m in monomials]
    weights = [max(1, W // bnd) for bnd in bounds]
    eq_weight = max(1, eq_mul)

    dim = ncols + r
    B = IntegerMatrix(ncols + r, dim)
    col_index = {m: j for j, m in enumerate(monomials)}
    # Variable rows.
    for j, mon in enumerate(monomials):
        B[j, j] = weights[j]
        for i, row in enumerate(rows):
            B[j, ncols + i] = centered(row.get(mon, 0), p) * eq_weight
    # Modulus rows.
    for i in range(r):
        B[ncols + i, ncols + i] = p * eq_weight

    target = [0] * ncols + [centered(x, p) * eq_weight for x in rhs]
    print(f"CVP lattice rows={B.nrows} cols={B.ncols} equations={r} monomials={ncols} max_deg={max_deg} eq_weight={eq_weight}", flush=True)
    LLL.reduction(B)
    close = CVP.babai(B, target) if use_babai else CVP.closest_vector(B, target)
    diff = [target[i] - int(close[i]) for i in range(dim)]
    vals = []
    for j in range(ncols):
        if diff[j] % weights[j] != 0:
            vals.append(None)
        else:
            vals.append(diff[j] // weights[j])
    residual = diff[ncols:]
    print("max first ratio", max(abs(vals[j]) / bounds[j] for j in range(ncols) if vals[j] is not None), flush=True)
    print("max residual", max(abs(x) for x in residual) if residual else 0, flush=True)
    return vals


def monomial_value(mon: Mon, errors: Sequence[int]) -> int:
    out = 1
    for i, e in enumerate(mon):
        if e:
            out *= errors[i] ** e
    return out


def diagnostic(rows: Sequence[Poly], rhs: Sequence[int], monomials: Sequence[Mon], p: int, delta: int, errors: Sequence[int], eq_mul: int):
    max_deg = max(sum(m) for m in monomials)
    W = delta ** max_deg
    eq_weight = max(1, eq_mul)
    vals = [monomial_value(m, errors) for m in monomials]
    first = []
    for mon, val in zip(monomials, vals):
        bnd = delta ** sum(mon)
        weight = max(1, W // bnd)
        first.append(abs(weight * val))
    residuals = []
    for row, b in zip(rows, rhs):
        acc = sum(row.get(mon, 0) * val for mon, val in zip(monomials, vals))
        residuals.append(centered(acc - b, p) * eq_weight)
    print("truth first max", max(first), "truth residual max", max(abs(x) for x in residuals), flush=True)


def verify_errors(errors, states, p, a, b, gx):
    xs = [states[i] + errors[i] for i in range(len(errors))]
    for i in range(1, len(errors) - 1):
        if ((xs[i - 1] + xs[i + 1]) * (xs[i] - gx) ** 2 - 2 * ((xs[i] + gx) * (xs[i] * gx + a) + 2 * b)) % p:
            return False
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("instance")
    ap.add_argument("--n", type=int, default=10)
    ap.add_argument("--multiply", action="store_true")
    ap.add_argument("--eq-mul", type=int, default=1)
    ap.add_argument("--babai", action="store_true")
    args = ap.parse_args()
    ns = rl.parse_instance(args.instance)
    p = int(ns["p"])
    a = int(ns["a"])
    b = int(ns["b"])
    delta = int(ns["Delta"])
    gx = int(ns["G"][0])
    states = list(map(int, ns["states"][: args.n]))
    rows, rhs, mons = build_rows(states, p, a, b, gx, args.n, args.multiply)
    if "errors" in ns:
        diagnostic(rows, rhs, mons, p, delta, ns["errors"][: args.n], args.eq_mul)
    vals = solve_cvp(rows, rhs, mons, p, delta, args.eq_mul, args.babai)
    deg1 = {}
    for j, mon in enumerate(mons):
        if sum(mon) == 1:
            idx = mon.index(1)
            deg1[idx] = vals[j]
    errors = [deg1.get(i) for i in range(args.n)]
    print("errors", errors)
    if all(e is not None and abs(e) <= delta for e in errors):
        print("verify", verify_errors(errors, states, p, a, b, gx))
        print("x0", states[0] + errors[0])
    if "errors" in ns:
        truth = ns["errors"][: args.n]
        print("truth", truth)
        print("match", errors == truth)


if __name__ == "__main__":
    main()
