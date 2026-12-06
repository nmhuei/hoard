#!/usr/bin/env python3
from __future__ import annotations

import argparse
import logging
import sys

from sage.all import var

import cuso


def load_instance(path):
    ns = {}
    exec(open(path, "r", encoding="utf-8").read(), {}, ns)
    return ns


def recurrence_expr(xm, x, xp, g, a, b):
    return (xm + xp) * (x - g) ** 2 - 2 * ((x + g) * (x * g + a) + 2 * b)


def solve(path: str, n: int, use_graph: bool, use_primal: bool | None):
    ns = load_instance(path)
    p = int(ns["p"])
    a = int(ns["a"])
    b = int(ns["b"])
    D = int(ns["Delta"])
    g = int(ns["G"][0])
    states = [int(x) for x in ns["states"][:n]]
    es = var(",".join(f"e{i}" for i in range(n)))
    if n == 1:
        es = (es,)
    relations = []
    for i in range(1, n - 1):
        xs = [states[j] + es[j] for j in range(n)]
        relations.append(recurrence_expr(xs[i - 1], xs[i], xs[i + 1], g, a, b))
    bounds = {es[i]: (-D, D) for i in range(n)}
    expected_solution = None
    if "errors" in ns:
        expected_solution = [{es[i]: int(ns["errors"][i]) for i in range(n)}]
        print("expected", expected_solution[0], flush=True)
    roots = cuso.find_small_roots(
        relations=relations,
        bounds=bounds,
        modulus=p,
        expected_solution=expected_solution,
        use_graph_optimization=use_graph,
        use_primal_strategy=use_primal,
    )
    print("roots", roots, flush=True)
    for root in roots:
        if all(es[i] in root for i in range(n)):
            print("x0", states[0] + int(root[es[0]]), flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("instance")
    ap.add_argument("--n", type=int, default=6)
    ap.add_argument("--graph", action="store_true")
    ap.add_argument("--primal", choices=["auto", "yes", "no"], default="auto")
    ap.add_argument("--log", default="INFO")
    args = ap.parse_args()
    logging.basicConfig(level=getattr(logging, args.log))
    use_primal = None if args.primal == "auto" else args.primal == "yes"
    solve(args.instance, args.n, args.graph, use_primal)


if __name__ == "__main__":
    main()
