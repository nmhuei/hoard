#!/usr/bin/env python3
from __future__ import annotations

import argparse
import math
from typing import Dict, Sequence, Tuple

import sympy as sp

import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("ec_cop", HERE / "ec_lcg_coppersmith.py")
ec = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ec)

Poly = Dict[Tuple[int, int], int]


def centered(c: int, p: int) -> int:
    c %= p
    if c > p // 2:
        c -= p
    return c


def parse_instance(path: str):
    ns: dict = {}
    exec(open(path, "r", encoding="utf-8").read(), {}, ns)
    return ns


def add(a, b):
    return ec.add_poly(a, b)


def mul(a, b):
    return ec.mul_poly(a, b, 2)


def scalar(a, c):
    return {m: v * c for m, v in a.items() if v * c}


def const(c):
    return {(0, 0): c}


def var(idx, base=0):
    if idx == 0:
        return {(0, 0): base, (1, 0): 1}
    return {(0, 0): base, (0, 1): 1}


def normalize(poly, p):
    return {m: centered(c, p) for m, c in poly.items() if c % p}


def sumrec_poly(states, i, gx, a, b, p) -> Poly:
    # Variables: e = e_i, t = e_{i-1}+e_{i+1}.
    X = var(0, states[i])
    T = var(1, states[i - 1] + states[i + 1])
    XmG = add(X, const(-gx))
    lhs = mul(T, mul(XmG, XmG))
    rhs = scalar(add(mul(add(X, const(gx)), add(scalar(X, gx), const(a))), const(2 * b)), -2)
    f = add(lhs, rhs)
    inv = pow((states[i] - gx) % p, -2, p)
    return normalize(scalar(f, inv), p)


def small_roots_bivar(poly: Poly, p: int, bx: int, by: int, m: int, d: int, max_rows: int = 30):
    bounds = (bx, by)
    mat, monomials = ec.build_lattice([poly], p, bounds, m=m, shift_deg=d, max_power_sum=m)
    print(f"  lattice rows={mat.nrows} cols={mat.ncols} m={m} d={d}", flush=True)
    rows = ec.lll_polys(mat, monomials, bounds, limit=max_rows)
    x, y = sp.symbols("x y")
    f_expr = ec.poly_to_sympy(poly, (x, y))
    roots = set()
    for row in rows:
        h = ec.poly_to_sympy(row, (x, y))
        if h == 0 or h.as_poly(x, y).total_degree() == 0:
            continue
        try:
            res = sp.resultant(f_expr, h, y)
        except Exception:
            continue
        if res == 0:
            continue
        res_poly = sp.Poly(sp.factor(res), x)
        candidates = set()
        try:
            coeff, factors = sp.factor_list(res_poly.as_expr())
            for fac, _exp in factors:
                P = sp.Poly(fac, x)
                if P.degree() == 1:
                    a1, a0 = P.all_coeffs()
                    if a1 and (-a0) % a1 == 0:
                        candidates.add(int((-a0) // a1))
        except Exception:
            pass
        # Fallback: numerical integer roots for low degree.
        if not candidates and res_poly.degree() <= 12:
            for r in sp.nroots(res_poly.as_expr(), n=30, maxsteps=200):
                if abs(sp.im(r)) < sp.Rational(1, 10) ** 20:
                    rr = int(round(float(sp.re(r))))
                    candidates.add(rr)
        for ex in candidates:
            if not (-bx <= ex <= bx):
                continue
            # f is linear in y after construction; solve exactly modulo p, then center.
            acc0 = 0
            acc1 = 0
            for (mx, my), c in poly.items():
                if my == 0:
                    acc0 = (acc0 + c * pow(ex, mx, p)) % p
                elif my == 1:
                    acc1 = (acc1 + c * pow(ex, mx, p)) % p
                else:
                    acc1 = None
                    break
            if acc1 is None or acc1 % p == 0:
                continue
            ty = centered((-acc0 * pow(acc1, -1, p)) % p, p)
            if -by <= ty <= by:
                roots.add((ex, ty))
    return sorted(roots)


def recover(ns, m: int, d: int):
    p = int(ns["p"])
    a = int(ns["a"])
    b = int(ns["b"])
    delta = int(ns["Delta"])
    gx = int(ns["G"][0])
    states = list(map(int, ns["states"]))
    recovered = {}
    for i in range(1, len(states) - 1):
        print(f"i={i}", flush=True)
        poly = sumrec_poly(states, i, gx, a, b, p)
        roots = small_roots_bivar(poly, p, delta, 2 * delta, m, d)
        print(f"  roots={roots[:5]} count={len(roots)}", flush=True)
        recovered[i] = roots
    return recovered


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("instance")
    ap.add_argument("--m", type=int, default=2)
    ap.add_argument("--d", type=int, default=4)
    args = ap.parse_args()
    ns = parse_instance(args.instance)
    roots = recover(ns, args.m, args.d)
    if "errors" in ns:
        errors = ns["errors"]
        ok = True
        for i, rs in roots.items():
            truth = (errors[i], errors[i - 1] + errors[i + 1])
            hit = truth in rs
            ok &= hit
            print("truth", i, truth, "hit", hit)
        print("all-hit", ok)
    # If enough interior errors are unique, reconstruct x0.
    singles = {i: rs[0] for i, rs in roots.items() if len(rs) == 1}
    if 1 in singles and 2 in singles:
        e0 = singles[1][1] - singles[2][0]
        print("candidate_e0", e0)
        print("candidate_x0", ns["states"][0] + e0)


if __name__ == "__main__":
    main()
