# coppersmith_fast.sage — FAST native univariate Coppersmith (no qemu needed).
#
# WHY THIS EXISTS: Sage's built-in small_roots / cuso / defund call FLINT's large-multiply
# (AVX) kernel, which SIGILLs under this box's Rosetta emulation. They DO work via the qemu
# path (`sandbox/sage --cop <dir> solve.sage`, ~60s start-up tax). This helper instead builds
# the Howgrave-Graham lattice with PURE-PYTHON integer arithmetic (no FLINT), reduces with
# Sage's .LLL() (which works natively), and extracts the root with mpmath — so it runs NATIVELY
# in <1s. Use it for the common univariate cases; for MULTIVARIATE (or if this fails to find a
# root near the theoretical bound), fall back to `sandbox/sage --cop` (small_roots / cuso).
#
# Run the self-test:   sandbox/sage toolkit coppersmith_fast.sage
# Use as a library:    load('/work/.../coppersmith_fast.sage')  then call the functions below.
#
# Covers (univariate, monic f, find x0 with f(x0) ≡ 0 mod b, b = N^beta | N):
#   - factor_with_known_high_bits(N, p_high, unknown_bits)   # RSA factor from known MSBs of p (beta=0.5)
#   - factor_with_known_low_bits(N, p_low, low_bits, p_bits) # RSA factor from known LSBs of p
#   - small_roots_mod_N(coeffs, N, X)                        # stereotyped msg / known-bits m, e small (beta=1)
#   - coppersmith_univariate(coeffs, N, X, m, t)             # general engine (coeffs low->high)

from sage.all import Matrix, ZZ

def _pmul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                r[i+j] += ai*bj
    return r

def _ppow(a, n):
    r = [1]
    for _ in range(int(n)):
        r = _pmul(r, a)
    return r

def _int_roots(coeffs_lh, X):
    """Integer roots x0 with |x0| <= X of a polynomial (coeffs low->high), FLINT-free.
    Exact: brackets sign changes on a geometric grid (0, ±2^k, ±X), then big-int bisection.
    Degree-independent and fast (no floats), so it handles e>=3 lattice polynomials."""
    coeffs_lh = [int(c) for c in coeffs_lh]
    while coeffs_lh and coeffs_lh[-1] == 0:
        coeffs_lh.pop()
    if len(coeffs_lh) < 2:
        return []
    Xi = int(X)

    def ev(x):  # exact Horner
        s = 0
        for c in reversed(coeffs_lh):
            s = s * x + c
        return s

    # sampling grid: 0, ±1, ±2, ±4, ... ±2^k (<=X), and ±X
    pts = {0, Xi, -Xi}
    k = 0
    while (1 << k) <= Xi:
        pts.add(1 << k); pts.add(-(1 << k)); k += 1
    pts = sorted(pts)

    roots = set()
    for a, b in zip(pts, pts[1:]):
        fa, fb = ev(a), ev(b)
        if fa == 0:
            roots.add(a)
        if fb == 0:
            roots.add(b)
        if fa == 0 or fb == 0 or fa * fb > 0:
            continue
        lo, hi, flo = a, b, fa            # opposite signs -> a simple real root in (a,b)
        while hi - lo > 1:
            mid = (lo + hi) // 2
            fm = ev(mid)
            if fm == 0:
                roots.add(mid); break
            if flo * fm < 0:
                hi = mid
            else:
                lo, flo = mid, fm
        for c in (lo, hi):
            if abs(c) <= Xi and ev(c) == 0:
                roots.add(c)
    return sorted(roots)

def coppersmith_univariate(coeffs, N, X, m=4, t=None):
    """General univariate Coppersmith. coeffs = monic f, LOW->HIGH integer list.
    Returns sorted list of integer roots x0 (|x0| <= X) of f modulo a divisor b=N^beta of N.
    Build the Howgrave-Graham lattice in pure Python (no FLINT), reduce with Sage .LLL()."""
    coeffs = [int(c) for c in coeffs]
    N = int(N); X = int(X)
    if t is None:
        t = m
    d = len(coeffs) - 1
    polys = []
    for i in range(m):
        sc = [c * N**(m-i) for c in _ppow(coeffs, i)]
        for j in range(d):
            polys.append([0]*j + sc)
    fm = _ppow(coeffs, m)
    for i in range(t):
        polys.append([0]*i + fm)
    ncols = max(len(p) for p in polys)
    rows = [[(p[k] if k < len(p) else 0) * (X**k) for k in range(ncols)] for p in polys]
    B = Matrix(ZZ, rows).LLL()
    roots = set()
    for r in range(B.nrows()):
        g = [int(B[r, k] // (X**k)) for k in range(ncols)]
        for x0 in _int_roots(g, X):
            roots.add(x0)
    return sorted(roots)

def factor_with_known_high_bits(N, p_high, unknown_bits, m=4, t=None):
    """Recover a factor of N given the high bits of p (low `unknown_bits` zeroed in p_high)."""
    X = 2**int(unknown_bits)
    for x0 in coppersmith_univariate([int(p_high), 1], N, X, m=m, t=t):
        cand = int(p_high) + x0
        if 1 < cand < int(N) and int(N) % cand == 0:
            return cand
    return None

def factor_with_known_low_bits(N, p_low, low_bits, p_bits, m=4, t=None):
    """Recover a factor of N given the low `low_bits` of p (p_low), with p ~ `p_bits` bits.
    f(x) = inv(2^low_bits) * (2^low_bits * x + p_low) = x + p_low*inv(2^low_bits)  (monic mod N)."""
    N = int(N)
    R = int(p_low); k = int(low_bits)
    inv = pow(2**k, -1, N)
    a = (R * inv) % N
    unknown = int(p_bits) - k
    X = 2**unknown
    for x0 in coppersmith_univariate([a, 1], N, X, m=m, t=t):
        # p = 2^k * x0 + p_low
        cand = (2**k) * x0 + R
        if 1 < cand < N and N % cand == 0:
            return cand
    return None

def small_roots_mod_N(coeffs, N, X, m=4, t=None):
    """Univariate Coppersmith with beta=1 (roots modulo N itself): stereotyped message,
    partially-known plaintext with small e, etc. coeffs = monic f LOW->HIGH."""
    return coppersmith_univariate(coeffs, N, X, m=m, t=t)

if __name__ == "__main__":
    from sage.all import random_prime, set_random_seed, Zmod, PolynomialRing, Integer, randint, power_mod
    import time
    print("== self-test: factor_with_known_high_bits (3 independent seeds) ==", flush=True)
    for seed in (7, 13, 99):
        set_random_seed(seed)
        p = int(random_prime(2**512, lbound=2**511)); q = int(random_prime(2**512, lbound=2**511)); N = p*q
        for unknown in (128, 180, 220):
            p_high = (p >> unknown) << unknown
            m = 3 if unknown <= 180 else 5
            t0 = time.time()
            f = factor_with_known_high_bits(N, p_high, unknown, m=m, t=m)
            print("  seed=%2d  unknown=%3d bits  m=%d  -> %s  (%.2fs)" %
                  (seed, unknown, m, "OK p-match" if f == p else ("recovered" if f else "FAIL"), time.time()-t0), flush=True)
    # remaining tests reuse the last seed's (p, q, N)
    print("== self-test: factor_with_known_low_bits (unknown high = 512-low must be < ~256) ==", flush=True)
    for low in (332, 400):
        p_low = p % (2**low)
        m = 5 if low == 332 else 3
        t0 = time.time()
        f = factor_with_known_low_bits(N, p_low, low, 512, m=m, t=m)
        print("  known low %3d bits (unknown %3d)  -> %s  (%.2fs)" %
              (low, 512-low, "OK p-match" if f == p else ("recovered" if f else "FAIL"), time.time()-t0), flush=True)
    print("== self-test: small_roots_mod_N (e=3 stereotyped) ==", flush=True)
    e = 3; unknown = 200
    msg = randint(2**899, 2**900); c = power_mod(msg, e, N)
    m_high = (msg >> unknown) << unknown; X = 2**unknown
    # f(x) = (m_high + x)^e - c, monic? leading coeff of x^e is 1 -> monic. build low->high:
    base = _ppow([m_high, 1], e)          # (m_high + x)^e
    base[0] -= c                          # subtract c
    t0 = time.time()
    roots = small_roots_mod_N(base, N, X, m=4, t=4)
    ok = any((m_high + r) == msg for r in roots)
    print("  e=3 unknown=%d bits -> %s  (%.2fs)" % (unknown, "OK msg-match" if ok else "FAIL", time.time()-t0), flush=True)
