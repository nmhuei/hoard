#!/usr/bin/env python3
from __future__ import annotations

import argparse
import itertools
import math
import random
import re
import subprocess
from dataclasses import dataclass
from typing import Dict, Iterable, List, Sequence, Tuple

import sympy as sp
from fpylll import IntegerMatrix, LLL


Monomial = Tuple[int, ...]
Poly = Dict[Monomial, int]


def add_poly(a: Poly, b: Poly) -> Poly:
    out = dict(a)
    for m, c in b.items():
        out[m] = out.get(m, 0) + c
        if out[m] == 0:
            del out[m]
    return out


def mul_poly(a: Poly, b: Poly, nvars: int) -> Poly:
    out: Poly = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            m = tuple(ma[i] + mb[i] for i in range(nvars))
            out[m] = out.get(m, 0) + ca * cb
    return {m: c for m, c in out.items() if c}


def pow_poly(a: Poly, e: int, nvars: int) -> Poly:
    out: Poly = {tuple([0] * nvars): 1}
    base = a
    while e:
        if e & 1:
            out = mul_poly(out, base, nvars)
        e >>= 1
        if e:
            base = mul_poly(base, base, nvars)
    return out


def shift_poly(a: Poly, shift: Monomial, coeff: int, nvars: int) -> Poly:
    out: Poly = {}
    for m, c in a.items():
        out[tuple(m[i] + shift[i] for i in range(nvars))] = c * coeff
    return out


def centered_mod(c: int, n: int) -> int:
    c %= n
    if c > n // 2:
        c -= n
    return c


def normalize_mod_poly(poly: Poly, mod: int) -> Poly:
    return {m: centered_mod(c, mod) for m, c in poly.items() if c % mod}


def subst_biquad_for_pair(si: int, sj: int, xg: int, a: int, b: int, p: int, nvars: int, i: int, j: int, delta: int) -> Poly:
    # Variables are u_l in [0, 2*Delta], with exact x_l = state_l + u_l - Delta.
    zero = tuple([0] * nvars)

    def const(c: int) -> Poly:
        return {zero: c}

    def var(idx: int, base: int) -> Poly:
        m = [0] * nvars
        m[idx] = 1
        return {zero: base - delta, tuple(m): 1}

    X = var(i, si)
    Z = var(j, sj)
    C = const(xg)
    A = const(a)
    B = const(b)

    # F(X,Z)=0 for X=x(P), Z=x(P+G), after removing the exceptional (X-xg)^2 factor.
    terms: List[Poly] = []
    terms.append(mul_poly(mul_poly(X, X, nvars), mul_poly(Z, Z, nvars), nvars))
    terms.append(shift_poly(mul_poly(mul_poly(X, X, nvars), Z, nvars), zero, -2 * xg, nvars))
    terms.append(shift_poly(mul_poly(X, X, nvars), zero, xg * xg, nvars))
    terms.append(shift_poly(mul_poly(mul_poly(X, mul_poly(Z, Z, nvars), nvars), C, nvars), zero, -2, nvars))
    terms.append(shift_poly(mul_poly(mul_poly(X, Z, nvars), A, nvars), zero, -2, nvars))
    terms.append(shift_poly(mul_poly(X, Z, nvars), zero, -2 * xg * xg, nvars))
    terms.append(shift_poly(mul_poly(X, A, nvars), zero, -2 * xg, nvars))
    terms.append(shift_poly(X, zero, -4 * b, nvars))
    terms.append(shift_poly(mul_poly(Z, Z, nvars), zero, xg * xg, nvars))
    terms.append(shift_poly(mul_poly(Z, A, nvars), zero, -2 * xg, nvars))
    terms.append(shift_poly(Z, zero, -4 * b, nvars))
    terms.append(const(a * a - 4 * b * xg))

    out: Poly = {}
    for t in terms:
        out = add_poly(out, t)
    return normalize_mod_poly(out, p)


def build_lattice(polys: Sequence[Poly], mod: int, bounds: Sequence[int], m: int, shift_deg: int, max_power_sum: int | None = None):
    nvars = len(bounds)
    if max_power_sum is None:
        max_power_sum = m
    rows: List[Poly] = []
    power_ranges = itertools.product(range(m + 1), repeat=len(polys))
    for powers in power_ranges:
        s = sum(powers)
        if s > max_power_sum:
            continue
        base: Poly = {tuple([0] * nvars): mod ** (m - s)}
        for poly, power in zip(polys, powers):
            if power:
                base = mul_poly(base, pow_poly(poly, power, nvars), nvars)
        for shift in itertools.product(range(shift_deg + 1), repeat=nvars):
            rows.append(shift_poly(base, shift, 1, nvars))

    monomials = sorted(set().union(*(r.keys() for r in rows)), key=lambda x: (sum(x), x))
    col = {m0: idx for idx, m0 in enumerate(monomials)}
    mat = IntegerMatrix(len(rows), len(monomials))
    for r, poly in enumerate(rows):
        for mon, coeff in poly.items():
            scale = 1
            for e, bound in zip(mon, bounds):
                scale *= bound ** e
            mat[r, col[mon]] = coeff * scale
    return mat, monomials


def lll_polys(mat: IntegerMatrix, monomials: Sequence[Monomial], bounds: Sequence[int], limit: int) -> List[Poly]:
    try:
        payload = "[[" + "]\n[".join(" ".join(str(int(mat[i, j])) for j in range(mat.ncols)) for i in range(mat.nrows)) + "]]"
        ret = subprocess.check_output(["flatter"], input=payload.encode(), timeout=10)
        vals = list(map(int, re.findall(rb"-?\d+", ret)))
        if len(vals) == mat.nrows * mat.ncols:
            flat = IntegerMatrix(mat.nrows, mat.ncols)
            it = iter(vals)
            for i in range(mat.nrows):
                for j in range(mat.ncols):
                    flat[i, j] = next(it)
            mat = flat
        else:
            LLL.reduction(mat)
    except Exception:
        LLL.reduction(mat)
    out: List[Poly] = []
    for r in range(min(limit, mat.nrows)):
        poly: Poly = {}
        for c, mon in enumerate(monomials):
            val = int(mat[r, c])
            if not val:
                continue
            scale = 1
            for e, bound in zip(mon, bounds):
                scale *= bound ** e
            if val % scale == 0:
                coeff = val // scale
            else:
                # Keep rational rows out; integer divisibility should hold for our construction.
                coeff = val // scale
            if coeff:
                poly[mon] = coeff
        if poly:
            out.append(poly)
    return out


def poly_to_sympy(poly: Poly, xs: Sequence[sp.Symbol]) -> sp.Expr:
    expr = 0
    for mon, coeff in poly.items():
        term = sp.Integer(coeff)
        for x, e in zip(xs, mon):
            if e:
                term *= x ** e
        expr += term
    return sp.expand(expr)


def verify_pair_relation(x: int, z: int, xg: int, a: int, b: int, p: int) -> bool:
    return (
        x * x * z * z
        - 2 * x * x * z * xg
        + x * x * xg * xg
        - 2 * x * z * z * xg
        - 2 * x * z * a
        - 2 * x * z * xg * xg
        - 2 * x * a * xg
        - 4 * x * b
        + z * z * xg * xg
        - 2 * z * a * xg
        - 4 * z * b
        + a * a
        - 4 * b * xg
    ) % p == 0


def recover_with_groebner(row_polys: Sequence[Poly], original_polys: Sequence[Poly], p: int, bounds: Sequence[int], delta: int):
    xs = sp.symbols("x0:%d" % len(bounds))
    exprs = [poly_to_sympy(poly, xs) for poly in row_polys[:8]]
    roots = []
    for take in range(2, min(6, len(exprs)) + 1):
        try:
            G = sp.groebner(exprs[:take], *xs, order="lex")
        except Exception:
            continue
        if not G.is_zero_dimensional:
            continue
        try:
            sols = sp.solve_poly_system(list(G.polys), *xs)
        except Exception:
            continue
        for sol in sols:
            vals = tuple(int(v) for v in sol)
            if all(0 <= vals[i] < bounds[i] for i in range(len(vals))):
                ok = True
                for poly in original_polys:
                    acc = 0
                    for mon, coeff in poly.items():
                        term = coeff
                        for val, e in zip(vals, mon):
                            term *= val ** e
                        acc += term
                    if acc % p != 0:
                        ok = False
                        break
                if ok:
                    roots.append(vals)
        if roots:
            return roots
    return roots


def parse_instance(path: str):
    ns: dict = {}
    text = open(path, "r", encoding="utf-8").read()
    exec(text, {}, ns)
    return ns


def solve_instance(p: int, a: int, b: int, gx: int, gy: int, states: Sequence[int], delta: int, nvars: int, m: int, shift_deg: int):
    bounds = tuple([2 * delta + 1] * nvars)
    polys = [
        subst_biquad_for_pair(states[i], states[i + 1], gx, a, b, p, nvars, i, i + 1, delta)
        for i in range(nvars - 1)
    ]
    mat, monomials = build_lattice(polys, p, bounds, m=m, shift_deg=shift_deg)
    print(f"lattice rows={mat.nrows} cols={mat.ncols} nvars={nvars} m={m} shift_deg={shift_deg}", flush=True)
    rows = lll_polys(mat, monomials, bounds, limit=20)
    print("lll row degrees:", [max(sum(mon) for mon in row) for row in rows[:8]], flush=True)
    roots = recover_with_groebner(rows, polys, p, bounds, delta)
    return roots


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("instance")
    ap.add_argument("--nvars", type=int, default=3)
    ap.add_argument("--m", type=int, default=1)
    ap.add_argument("--shift-deg", type=int, default=1)
    args = ap.parse_args()
    inst = parse_instance(args.instance)
    p = int(inst["p"])
    a = int(inst["a"])
    b = int(inst["b"])
    delta = int(inst["Delta"])
    gx, gy = map(int, inst["G"])
    states = list(map(int, inst["states"]))
    roots = solve_instance(p, a, b, gx, gy, states, delta, args.nvars, args.m, args.shift_deg)
    print("roots", roots)
    for root in roots:
        x0 = states[0] + root[0] - delta
        print("x0 =", x0)


if __name__ == "__main__":
    main()
