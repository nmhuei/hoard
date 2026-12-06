#!/usr/bin/env python3
from __future__ import annotations

import argparse
import itertools
import math
import subprocess
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

import sympy as sp
from fpylll import IntegerMatrix, LLL


Monomial = Tuple[int, ...]
Poly = Dict[Monomial, int]


def add(a: Poly, b: Poly) -> Poly:
    out = dict(a)
    for m, c in b.items():
        out[m] = out.get(m, 0) + c
        if out[m] == 0:
            del out[m]
    return out


def mul(a: Poly, b: Poly, n: int) -> Poly:
    out: Poly = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            mon = tuple(ma[i] + mb[i] for i in range(n))
            out[mon] = out.get(mon, 0) + ca * cb
    return {m: c for m, c in out.items() if c}


def scalar(a: Poly, c: int) -> Poly:
    if c == 0:
        return {}
    return {m: v * c for m, v in a.items() if v * c}


def powp(a: Poly, e: int, n: int) -> Poly:
    out: Poly = {tuple([0] * n): 1}
    base = a
    while e:
        if e & 1:
            out = mul(out, base, n)
        e >>= 1
        if e:
            base = mul(base, base, n)
    return out


def shift(a: Poly, mon: Monomial, n: int) -> Poly:
    return {tuple(m[i] + mon[i] for i in range(n)): c for m, c in a.items()}


def centered(c: int, p: int) -> int:
    c %= p
    if c > p // 2:
        c -= p
    return c


def normalize(poly: Poly, p: int) -> Poly:
    return {m: centered(c, p) for m, c in poly.items() if c % p}


def const(c: int, n: int) -> Poly:
    return {tuple([0] * n): c}


def var(i: int, base: int, n: int) -> Poly:
    mon = [0] * n
    mon[i] = 1
    return {tuple([0] * n): base, tuple(mon): 1}


def recurrence_poly(states: Sequence[int], i: int, gx: int, a: int, b: int, p: int, n: int) -> Poly:
    xim1 = var(i - 1, states[i - 1], n)
    xi = var(i, states[i], n)
    xip1 = var(i + 1, states[i + 1], n)
    xig = add(xi, const(-gx, n))
    left = mul(add(xim1, xip1), mul(xig, xig, n), n)
    right = scalar(add(mul(add(xi, const(gx, n)), add(scalar(xi, gx), const(a, n)), n), const(2 * b, n)), -2)
    f = add(left, right)
    inv = pow((states[i] - gx) % p, -2, p)
    return normalize(scalar(f, inv), p)


def monomial_basis(n: int, base_deg: int, include_tail: int) -> List[Monomial]:
    mons = []
    for a in range(base_deg + 1):
        for b in range(base_deg + 1 - a):
            mon = [0] * n
            mon[0] = a
            mon[1] = b
            mons.append(tuple(mon))
            for j in range(2, min(n, 2 + include_tail)):
                mon2 = mon[:]
                mon2[j] += 1
                mons.append(tuple(mon2))
    return sorted(set(mons), key=lambda x: (sum(x), x))


def build(polys: Sequence[Poly], p: int, n: int, delta: int, m: int, base_deg: int, include_tail: int):
    shifts = monomial_basis(n, base_deg, include_tail)
    rows: List[Poly] = []

    # p^m * shifts
    for sh in shifts:
        rows.append(shift(const(p ** m, n), sh, n))

    if m >= 1:
        for f in polys:
            for sh in shifts:
                rows.append(shift(scalar(f, p ** (m - 1)), sh, n))
    if m >= 2:
        for i, f in enumerate(polys):
            for g in polys[i:]:
                fg = mul(f, g, n)
                for sh in shifts:
                    rows.append(shift(scalar(fg, p ** (m - 2)), sh, n))
    if m >= 3:
        for i, f in enumerate(polys):
            for j, g in enumerate(polys[i:], start=i):
                fg = mul(f, g, n)
                for h in polys[j:]:
                    fgh = mul(fg, h, n)
                    for sh in shifts:
                        rows.append(shift(fgh, sh, n))

    monomials = sorted(set().union(*(r.keys() for r in rows)), key=lambda x: (sum(x), x))
    col = {mon: c for c, mon in enumerate(monomials)}
    mat = IntegerMatrix(len(rows), len(monomials))
    for r, poly in enumerate(rows):
        for mon, coeff in poly.items():
            scale = delta ** sum(mon)
            mat[r, col[mon]] = coeff * scale
    return mat, monomials


def row_polys(mat: IntegerMatrix, monomials: Sequence[Monomial], delta: int, limit: int) -> List[Poly]:
    LLL.reduction(mat)
    out: List[Poly] = []
    seen = set()
    for r in range(mat.nrows):
        poly: Poly = {}
        for c, mon in enumerate(monomials):
            v = int(mat[r, c])
            if not v:
                continue
            sc = delta ** sum(mon)
            if v % sc:
                continue
            poly[mon] = v // sc
        if not poly:
            continue
        key = tuple(sorted(poly.items()))
        if key in seen:
            continue
        seen.add(key)
        out.append(poly)
        if len(out) >= limit:
            break
    return out


def eval_poly(poly: Poly, vals: Sequence[int]) -> int:
    acc = 0
    for mon, coeff in poly.items():
        term = coeff
        for e, val in zip(mon, vals):
            if e:
                term *= val ** e
        acc += term
    return acc


def to_expr(poly: Poly, xs: Sequence[sp.Symbol]) -> sp.Expr:
    expr = 0
    for mon, coeff in poly.items():
        term = sp.Integer(coeff)
        for x, e in zip(xs, mon):
            if e:
                term *= x ** e
        expr += term
    return sp.expand(expr)


def parse_instance(path: str):
    ns: dict = {}
    exec(open(path, "r", encoding="utf-8").read(), {}, ns)
    return ns


def try_sympy(rows: Sequence[Poly], original: Sequence[Poly], p: int, delta: int, n: int):
    xs = sp.symbols("e0:%d" % n)
    exprs = []
    for row in rows:
        if max(sum(m) for m in row) == 0:
            continue
        expr = to_expr(row, xs)
        # Skip obvious modulus multiples with no root-selecting value.
        exprs.append(expr)
    for take in range(min(4, len(exprs)), min(16, len(exprs)) + 1):
        try:
            G = sp.groebner(exprs[:take], *xs, order="lex")
            if not G.is_zero_dimensional:
                continue
            sols = sp.solve_poly_system(list(G.polys), *xs)
        except Exception:
            continue
        good = []
        for sol in sols:
            vals = tuple(int(v) for v in sol)
            if not all(-delta <= v <= delta for v in vals):
                continue
            if all(eval_poly(f, vals) % p == 0 for f in original):
                good.append(vals)
        if good:
            return good
    return []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("instance")
    ap.add_argument("--n", type=int, default=8)
    ap.add_argument("--m", type=int, default=2)
    ap.add_argument("--base-deg", type=int, default=2)
    ap.add_argument("--include-tail", type=int, default=0)
    ap.add_argument("--rows", type=int, default=80)
    ap.add_argument("--no-solve", action="store_true")
    args = ap.parse_args()

    ns = parse_instance(args.instance)
    p = int(ns["p"])
    a = int(ns["a"])
    b = int(ns["b"])
    delta = int(ns["Delta"])
    gx = int(ns["G"][0])
    states = list(map(int, ns["states"]))
    n = args.n
    polys = [recurrence_poly(states, i, gx, a, b, p, n) for i in range(1, n - 1)]
    mat, mons = build(polys, p, n, delta, args.m, args.base_deg, args.include_tail)
    print(f"lattice rows={mat.nrows} cols={mat.ncols} n={n} polys={len(polys)} m={args.m} base_deg={args.base_deg} include_tail={args.include_tail}", flush=True)
    rows = row_polys(mat, mons, delta, args.rows)
    print("short rows:", len(rows), "degrees:", [max(sum(m) for m in r) for r in rows[:20]], flush=True)
    if "errors" in ns:
        root = tuple(ns["errors"][:n])
        print("known-root eval bits:", [(abs(eval_poly(r, root)).bit_length() if eval_poly(r, root) else 0) for r in rows[:20]], flush=True)
        print("known-root zero:", [eval_poly(r, root) == 0 for r in rows[:20]], flush=True)
    if args.no_solve:
        return
    roots = try_sympy(rows, polys, p, delta, n)
    print("roots", roots)
    for r in roots:
        print("x0 =", states[0] + r[0])


if __name__ == "__main__":
    main()
