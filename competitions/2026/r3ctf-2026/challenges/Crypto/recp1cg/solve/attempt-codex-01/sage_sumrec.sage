load("solve/attempt-codex-01/coppersmith_defund.sage")

import sys, ast

def load_instance(path):
    ns = {}
    exec(open(path).read(), {}, ns)
    return ns

def centered(v, p):
    v = ZZ(v % p)
    if v > p//2:
        v -= p
    return v

def try_index(ns, idx, mval, dval):
    p = ZZ(ns["p"])
    a = ZZ(ns["a"])
    b = ZZ(ns["b"])
    D = ZZ(ns["Delta"])
    g = ZZ(ns["G"][0])
    S = [ZZ(x) for x in ns["states"]]
    R = Integers(p)
    P.<e,t> = PolynomialRing(R)
    X = S[idx] + e
    f = (S[idx-1] + S[idx+1] + t) * (X - g)^2 - 2*((X + g)*(X*g + a) + 2*b)
    f *= inverse_mod(ZZ((S[idx] - g)^2 % p), p)
    print("idx", idx, "m", mval, "d", dval)
    roots = small_roots(f, (D, 2*D), m=mval, d=dval)
    print("roots", roots)
    if "errors" in ns:
        truth = (ZZ(ns["errors"][idx]), ZZ(ns["errors"][idx-1]) + ZZ(ns["errors"][idx+1]))
        print("truth", truth, "hit", truth in roots)
    return roots

if len(sys.argv) < 5:
    print("usage: sage sage_sumrec.sage INSTANCE IDX M D")
    sys.exit(1)

ns = load_instance(sys.argv[1])
idx = int(sys.argv[2])
mval = int(sys.argv[3])
dval = int(sys.argv[4])
try_index(ns, idx, mval, dval)
