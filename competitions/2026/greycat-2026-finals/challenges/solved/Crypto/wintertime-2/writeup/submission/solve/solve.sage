import os
import re
import sys
from operator import xor
from hashlib import shake_256
from sage.repl.preparse import preparse_file

os.chdir("/work/handout/dist-wintertime2")
sys.path.insert(0, os.getcwd())
ns = dict(globals())
ns["__name__"] = "wintertime2_defs"
exec(preparse_file(open("chall.sage", "r").read()), ns)
globals().update(ns)

ct, pk, hint = load("chall.sobj")
xP2, xQ2, xPQ2, xP3, xQ3, xPQ3, dXA, dYA = pk
XA, YA = hint
EB, P2_B, Q2_B, X_B, Y_B, EAB, P2_AB, Q2_AB, cipher = ct

def to_ring(v, R):
    s = str(v).strip()
    j = R.gen()
    if s == "0":
        return R(0)
    if "*i + " in s:
        aa, bb = s.split("*i + ")
        return R(int(aa)) * j + R(int(bb))
    if s.endswith("*i"):
        return R(int(s[:-2])) * j
    if s.endswith("i"):
        aa = s[:-1]
        if aa in ("", "+"):
            return j
        if aa == "-":
            return -j
        return R(int(aa)) * j
    return R(int(s))

def kx(kp):
    R = kp.parent().curve().base_ring()
    X, Z = kp.XZ()
    return to_ring(X, R) / to_ring(Z, R)

def kpoint(kp):
    return kp.parent().curve().lift_x(kx(kp))

def fp2_coeffs(x):
    s = str(x).strip()
    if "*i + " in s:
        aa, bb = s.split("*i + ")
        return int(aa), int(bb)
    if s.endswith("*i"):
        return int(s[:-2]), 0
    if s.endswith("i"):
        aa = s[:-1]
        if aa in ("", "+"):
            return 1, 0
        if aa == "-":
            return -1, 0
        return int(aa), 0
    return 0, int(s)

def fp2_to_bytes(x):
    aa, bb = fp2_coeffs(x)
    n = (bb % p) + (aa % p) * p
    if n == 0:
        return b"\x00"
    return int(n).to_bytes((int(n).bit_length() + 7) // 8, "big")

def xor_stream(u, v, n):
    return shake_256(fp2_to_bytes(u) + fp2_to_bytes(v)).digest(n)

def roots_for_s(s):
    s = Integer(s) % (4*A)
    cand = [Integer(1)]
    for k in range(1, a + 2):
        mod = Integer(2) ** (k + 1)
        nxt = []
        for r in cand:
            for rr in (r, r + Integer(2) ** k):
                if (rr * (A - rr) - s) % mod == 0:
                    nxt.append(rr)
        cand = sorted(set(nxt))
    return [
        Integer(r) for r in cand
        if 0 < r < A
        and r % 2 == 1
        and r % 3 != 0
        and r % 5 != 0
        and (A - r) % 3 != 0
        and (A - r) % 5 != 0
    ]

delta = discrete_log_pari(dXA.weil_pairing(YA, C), XA.weil_pairing(YA, C), C)
assert delta * XA == dXA
assert delta * YA == dYA
print("delta", delta)

P2 = kpoint(xP2)
Q2 = kpoint(xQ2)
if (P2 - Q2)[0] != kx(xPQ2):
    Q2 = -Q2

pair = P2.weil_pairing(Q2, 4*A)
base = PA.weil_pairing(QA, 4*A)
s0 = discrete_log_pari(pair, base, 4*A)
print("pair leak", s0)

deg_candidates = set()
for s in (s0, (-s0) % (4*A)):
    deg_candidates.update(roots_for_s(s))
deg_candidates = sorted(deg_candidates)
print("deg candidates", len(deg_candidates))
for d in deg_candidates:
    print("candidate", d)

for deg in deg_candidates:
    print("trying", deg)
    kernel = (
        CouplePoint(-deg * P2_B, P2_AB),
        CouplePoint(-deg * Q2_B, Q2_AB),
    )
    Phi = EllipticProductIsogeny(kernel, a)
    UAB, VAB, WP = torsion_basis_with_pairing(EAB, C)
    U, V = eval_dimtwo_isog(Phi, A - deg, X_B, Y_B, C, RS=(UAB, VAB))
    U *= delta
    V *= delta
    key = xor_stream(U[0], V[0], len(cipher))
    msg = bytes([xor(cc, kk) for cc, kk in zip(cipher, key)])
    print("plain", msg)
    m = re.search(rb"grey\{[^}]*\}", msg)
    if m:
        print("FLAG", m.group(0).decode())
        break
