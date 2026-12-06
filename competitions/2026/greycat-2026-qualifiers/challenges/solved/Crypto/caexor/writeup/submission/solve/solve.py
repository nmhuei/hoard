#!/usr/bin/env python3
"""
caexor  ·  crypto  ·  Grey Cat The Flag 2026 Quals
Author: Warri · 996 pts

Find a preimage s with caexor(s) == "gimmeflagthankuu",
s even-length, len>=24, not starting 'a', no '{|}'.

KEY STRUCTURE
-------------
A `word` is a 16-digit big-endian base-29 number  ->  the ring Z/29^16.
  `+`  = add mod 29^16      `*`  = multiply mod 29^16
  `^`  = per-digit (a^b)%29, but the message is 'a'*14 + chunk, so it only
         touches the two LOW digits (positions 14,15).
Round k:   h = (h + c) * f   (mod N=29^16)   ;   then xor-overwrite low 2 digits.

The xor-overwrite of the low 2 digits to a value w_k is EXACTLY an ADD with no
carry:   h_{k+1} = L(h_k) + m_k ,  m_k = w_k - (L(h_k) mod 841).
Hence the whole hash is AFFINE in the m_k:

    h_12 = K_add + sum_{k=0..11} f^{11-k} * m_k     (mod N)        [verified exact]

So:  solve the linear congruence  sum_k f^{11-k} m_k == TARGET - K_add (mod N)
for SMALL m_k (lattice CVP), forward-simulate, and keep the solution iff every
step is carry-free (w_k = L_low_k + m_k in [0,841)) and each low digit is
xor-reachable with a message digit in 0..25 (a..z, i.e. no '{|}').

12 unknowns * ~2 base-29 digits = 24 digits of freedom vs 16 target digits ->
~29^8 solutions; we enumerate small lattice perturbations until one is valid.

The minimum legal length is 24 (caexor asserts len>=24), so a length-24
preimage is the global shortest and is accepted for any remote LEN>=24.
"""
import sys, socket, time, random
from fractions import Fraction as Fr

N = 29**16

# ---------------- reference word class (verbatim from handout/chal.py) -------
class word:
    def __init__(self, n, s):
        self.len = n
        if type(s) == list:
            self.data = s.copy(); return
        assert all(i in "abcdefghijklmnopqrstuvwxyz{|}" for i in s) and len(s) == n
        self.data = [0]*self.len
        for i in range(len(s)): self.data[i] = ord(s[i]) - ord('a')
    def __add__(self, w):
        res = word(self.len, self.data)
        for i in range(w.len-1, -1, -1):
            res.data[i] += w.data[i]
            if res.data[i] >= 29:
                res.data[i] -= 29
                if i: res.data[i-1] += 1
        return res
    def __mul__(self, w):
        res = word(self.len, "a"*self.len)
        for i in range(w.len):
            tmp = word(self.len, self.data[i:] + [0]*i)
            for _ in range(w.data[-i-1]): res += tmp
        return res
    def __xor__(self, w):
        res = word(self.len, self.data)
        for i in range(w.len-1, -1, -1):
            res.data[i] = (res.data[i] ^ w.data[i]) % 29
        return res
    def __eq__(self, w):
        return w.len == self.len and all(self.data[i] == w.data[i] for i in range(self.len))
    def __str__(self):
        return ''.join(chr(ord('a')+i) for i in self.data)
def caexor(s):
    assert len(s) % 2 == 0 and len(s) >= 24
    h = word(16, "greyctfisawesome"); c = word(16, "cryptoisverycool"); f = word(16, "{|}helloworld{|}")
    for i in range(0, len(s), 2):
        h += c; h *= f; h ^= word(16, 'a'*14 + s[i:i+2])
    return h

# ---------------- integer model --------------------------------------------
def s2i(s):
    v = 0
    for ch in s: v = v*29 + (ord(ch)-97)
    return v
def i2d(v):
    d = [0]*16
    for i in range(15, -1, -1): d[i] = v % 29; v //= 29
    return d
c = s2i("cryptoisverycool"); f = s2i("{|}helloworld{|}")
h0 = s2i("greyctfisawesome"); target = s2i("gimmeflagthankuu")
def L(h): return (h + c)*f % N

n = 12
K_add = (pow(f, n, N)*h0 + (c*f % N)*sum(pow(f, k, N) for k in range(n))) % N
coef  = [pow(f, n-1-k, N) for k in range(n)]
R     = (target - K_add) % N
c0inv = pow(coef[0], -1, N)

# ---------------- pure-python LLL + Babai CVP -------------------------------
def dot(a, b): return sum(x*y for x, y in zip(a, b))
def lll(B, delta=Fr(99, 100)):
    B = [row[:] for row in B]; nn = len(B)
    Bs = [None]*nn; Bn = [Fr(0)]*nn; mu = [[Fr(0)]*nn for _ in range(nn)]
    def recompute():
        for i in range(nn):
            v = [Fr(x) for x in B[i]]
            for j in range(i):
                mu[i][j] = Fr(dot([Fr(x) for x in B[i]], Bs[j]))/Bn[j]
                v = [v[k]-mu[i][j]*Bs[j][k] for k in range(nn)]
            Bs[i] = v; Bn[i] = dot(v, v)
    recompute(); k = 1
    while k < nn:
        for j in range(k-1, -1, -1):
            q = round(mu[k][j])
            if q: B[k] = [B[k][t]-q*B[j][t] for t in range(nn)]; recompute()
        if Bn[k] >= (delta - mu[k][k-1]**2)*Bn[k-1]: k += 1
        else: B[k], B[k-1] = B[k-1], B[k]; recompute(); k = max(k-1, 1)
    return B

def make_solver():
    B = [[0]*n for _ in range(n)]
    B[0][0] = N
    for j in range(1, n):
        B[j][j] = 1; B[j][0] = (-(c0inv*coef[j])) % N
    Bred = lll([row[:] for row in B])
    Bs = []; Bn = [Fr(0)]*n
    for i in range(n):
        v = [Fr(x) for x in Bred[i]]
        for j in range(i):
            muij = Fr(dot([Fr(x) for x in Bred[i]], Bs[j]))/Bn[j]
            v = [v[k]-muij*Bs[j][k] for k in range(n)]
        Bs.append(v); Bn[i] = dot(v, v)
    def babai(t):
        b = [Fr(x) for x in t]; cb = [0]*n
        for i in range(n-1, -1, -1):
            cb[i] = round(Fr(dot(b, Bs[i]))/Bn[i])
            b = [b[k]-cb[i]*Fr(Bred[i][k]) for k in range(n)]
        v = [0]*n
        for i in range(n):
            for k in range(n): v[k] += cb[i]*Bred[i][k]
        return v
    return Bred, babai

# ---------------- recover message + validity check --------------------------
def recover_digit(tv, tgt):
    for d in range(26):                      # 0..25 = a..z (excludes { | })
        if (tv ^ d) % 29 == tgt: return d
    return None
def check(m):
    h = h0; chars = []
    for k in range(n):
        t = L(h); Llow = t % 841; w = Llow + m[k]
        if not (0 <= w < 841): return None   # carry -> overwrite != add -> invalid
        td = i2d(t)
        d14 = recover_digit(td[14], w // 29)
        d15 = recover_digit(td[15], w % 29)
        if d14 is None or d15 is None: return None
        chars += [d14, d15]
        h = t - Llow + w
    if h != target or chars[0] == 0: return None
    return chars

def solve(seed=1234, budget=400000):
    random.seed(seed)
    Bred, babai = make_solver()
    m0 = [(R*c0inv) % N] + [0]*(n-1)
    mstar = [m0[k] + babai([-m0[k] if k == 0 else 0 for k in range(n)])[k] for k in range(n)]
    assert sum(coef[k]*mstar[k] for k in range(n)) % N == R
    res = check(mstar)
    if res: return ''.join(chr(97+d) for d in res)
    for _ in range(budget):
        eps = [random.randint(-3, 3) for _ in range(n)]
        m = [mstar[k] + sum(eps[i]*Bred[i][k] for i in range(n)) for k in range(n)]
        if max(abs(x) for x in m) >= 841: continue
        res = check(m)
        if res: return ''.join(chr(97+d) for d in res)
    return None

def fetch_flag(s, host="challs.nusgreyhats.org", port=37267, timeout=10):
    try:
        sock = socket.create_connection((host, port), timeout=timeout)
    except Exception as e:
        return None, f"connect failed: {e!r}"
    sock.settimeout(timeout); buf = b""
    try:
        time.sleep(0.4)
        try: buf += sock.recv(4096)
        except Exception: pass
        sock.sendall(s.encode() + b"\n"); time.sleep(1.0)
        end = time.time() + 8
        while time.time() < end:
            try:
                d = sock.recv(4096)
                if not d: break
                buf += d
            except socket.timeout: break
    finally:
        sock.close()
    return buf.decode(errors='replace'), None

if __name__ == "__main__":
    s = solve()
    assert s is not None, "no preimage found (increase budget)"
    print("preimage s =", repr(s), "  len =", len(s))
    assert caexor(s) == word(16, "gimmeflagthankuu"), "FAILED vs reference word class"
    assert not s.startswith('a') and all(ch not in s for ch in '{|}')
    print("VERIFIED against reference word class: caexor(s) == gimmeflagthankuu  ✓")
    if "--remote" in sys.argv:
        out, err = fetch_flag(s)
        if err: print("remote:", err)
        else:   print("=== remote ===\n" + out)
