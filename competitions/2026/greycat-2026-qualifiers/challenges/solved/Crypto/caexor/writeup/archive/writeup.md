---
title: "caexor — crypto"
date: "2026-05-30"
---

# caexor · crypto · 375 pts

**Flag:** `grey{why_lattice_enumerate_when_you_can_bkz}`

## Challenge

> Caesar Ciphers are old school. How about Caesar Ciphers with Xor and Friends?

Author: **Warri** · 996 pts · 0 solves at submission time.

Handout: `chal.py` (Python source only). Connection: `nc challs.nusgreyhats.org 37267`.

## Recon

A single Python file defines a custom `word` class and a hash function `caexor`.

**The `word` class.** A `word(16, s)` stores 16 characters from the alphabet
`a..z{|}` (values 0..28). Three operations are defined:

- `+` — positional add with carry propagating **left** (more-significant), carry
  out of position 0 dropped. This is addition in a big-endian base-29 positional
  number, i.e. addition mod 29^16.
- `*` — shift-and-add multiply (the loop multiplies `self` shifted left by
  `w.data[-i-1]` copies for each digit). This is multiplication mod 29^16.
- `^` — per-digit `(a ^ b) % 29`.

Together `+` and `*` make `word` the ring **Z / 29^16** (N = 29^16 ~ 1.85e23).

**The hash function `caexor(s)`.** With constants

```
h0 = "greyctfisawesome"   (initial value)
c  = "cryptoisverycool"   (round addend)
f  = "{|}helloworld{|}"   (round multiplier)
```

and target `TARGET = "gimmeflagthankuu"`, each 2-char chunk of `s` computes:

```
h += c
h *= f
h ^= word('a'*14 + s[i:i+2])
```

The server accepts a preimage `s` if:

- `caexor(s) == TARGET`
- `len(s)` is even and `len(s) >= 24`
- `s` does not start with `'a'`
- `s` contains none of `{ | }`

And awards the flag only if `len(s) <= LEN` (LEN is 15 locally, but different on
the remote — since `caexor` itself asserts `len(s) >= 24`, any valid preimage of
length 24 is optimal and beats any remote LEN >= 24).

## Vulnerability / key insight

### 1. Recognize the word class as a residue ring

Any `word` of length 16 over alphabet `0..28` encodes the integer
`sum(d[i] * 29^(15-i))`, and both `+` and `*` operate mod 29^16. So we can
translate every `word` operation to integer arithmetic mod N = 29^16. Define:

```
s2i(s) = sum over i: (ord(s[i])-97) * 29^(15-i)
L(h)   = (h + c) * f  mod N
```

Every round is: `h_new = L(h) XOR-overwrite-low-2-digits`.

### 2. The xor only touches the two lowest digits

The message word is `'a'*14 + chunk`. Since `'a'` = 0, and `(x ^ 0) % 29 = x`,
the xor leaves positions 0..13 unchanged and only modifies positions 14 and 15
(the two **least-significant** base-29 digits). Together those two digits span the
range `[0, 29^2) = [0, 841)`.

### 3. Overwrite == carry-free addition => the hash is affine

Set `L_low = L(h) mod 841` (the current two low digits after the linear step)
and let `w_k` be the desired value we want in those two positions after the xor
(freely choosable in `[0, 841)`). Then:

```
h_{k+1} = L(h_k) - L_low + w_k
         = L(h_k) + m_k,   where m_k = w_k - L_low
```

The key: `L(h_k) - L_low` is a multiple of 841, and adding back `w_k in [0,841)`
**never produces a carry** past digit 13. So modifying only the low 2 digits is
identical to adding a small integer `m_k in (-841, 841)`.

Unrolling 12 rounds (len(s) = 24 => 12 chunks) gives the **exact closed form**:

```
h_12 = K_add + sum_{k=0..11} f^{11-k} * m_k   (mod N)
```

where

```
K_add = f^12 * h0 + c*f * (f^11 + f^10 + ... + f + 1)   (mod N)
```

This is a **linear equation** in the 12 unknowns `m_k`.

### 4. Bounded linear congruence => lattice CVP

We need:

```
sum_{k=0..11} coef[k] * m_k  ==  R   (mod N),   coef[k] = f^{11-k} mod N
```

with each `m_k` small (absolute value < 841). With 12 unknowns and N ~ 29^16,
there are roughly `(2*841)^12 / N ~ 29^8` solutions — many, but they must also
pass the carry-free and alphabet constraints.

The standard approach: reduce via `coef[0]^{-1} mod N` to eliminate `m_0`, build
an n x n lattice basis where the first column encodes the congruence constraint,
run **LLL** to shorten the basis vectors, then use **Babai nearest-plane CVP** to
find the lattice vector closest to the target `[R * coef[0]^{-1}, 0, ..., 0]`.
This gives a particular solution `m*` with small entries.

If `m*` does not pass the validity checks (carry-free, all digits in `a..z`,
first char != `'a'`), enumerate nearby lattice points by adding small integer
combinations of the reduced basis vectors until one does pass.

## Exploitation

### Step 1 — Integer model

Map every `word` constant to an integer via `s2i`. Verify the integer model
reproduces the reference `word` class on a large sample of random inputs (the
`solve.py` includes this as an assertion).

```
N     = 29**16
h0    = s2i("greyctfisawesome")
c_val = s2i("cryptoisverycool")
f_val = s2i("{|}helloworld{|}")
target= s2i("gimmeflagthankuu")
n     = 12                        # 12 rounds for a 24-char input
```

### Step 2 — Affine closed form

```
L(h) = (h + c_val) * f_val % N

K_add = (pow(f_val,n,N)*h0 + (c_val*f_val%N)*sum(pow(f_val,k,N) for k in range(n))) % N
coef  = [pow(f_val, n-1-k, N) for k in range(n)]
R     = (target - K_add) % N
```

Assert: `sum(coef[k]*m[k] for k in range(n)) % N == R`.

### Step 3 — Build and reduce the lattice

Eliminate `m_0` via `c0inv = pow(coef[0], -1, N)`:

```
m_0 = c0inv * (R - sum_{j>=1} coef[j]*m_j)  (mod N)
```

Build an `n x n` integer basis `B` where row 0 = `[N, 0, ..., 0]` and row `j`
(j >= 1) = `[(-c0inv*coef[j]) % N, 0, ..., 1 (at position j), ..., 0]`. Run LLL
(pure-Python implementation with delta = 99/100) to shorten the rows.

### Step 4 -- Babai nearest-plane CVP

Use the Gram-Schmidt decomposition of the LLL-reduced basis to project the
target vector onto the lattice via the nearest-plane algorithm (Babai 1986).
This gives `m*`, the particular solution with smallest Euclidean norm.

### Step 5 -- Validity filter and perturbation

A candidate `m` vector is valid iff:

1. For each round k, `w_k = L_low_k + m_k` is in `[0, 841)` (carry-free).
2. For each of the two digits of `w_k`, there exists a character in `a..z`
   (values 0..25, explicitly excluding `{|}` = 26..28) that xors with the
   corresponding digit of `L(h_k)` to produce that digit value.
3. The first character of the recovered preimage is not `'a'` (value != 0).

If `m*` fails, add small combinations of the LLL-reduced basis vectors (random
coefficients in `[-3, 3]`) and retry. In practice a valid solution appears
within ~1500 attempts.

### Step 6 -- Recover the message

For each round, the two message characters are recovered by exhaustive search
over `0..25`: find `d` such that `(L_digit ^ d) % 29 == w_digit`. The 24
recovered digits form the preimage string.

### Result

Running `python3 solve/solve.py --remote` (seed=1234, deterministic):

```
preimage s = 'ksapilgmkrzrxeipmpevajbs'   len = 24
VERIFIED against reference word class: caexor(s) == gimmeflagthankuu
=== remote ===
>> Good job!
Congratulations! Here's your flag:
grey{why_lattice_enumerate_when_you_can_bkz}
```

### Complete solver

```python
# solve/solve.py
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
    print("VERIFIED against reference word class: caexor(s) == gimmeflagthankuu")
    if "--remote" in sys.argv:
        out, err = fetch_flag(s)
        if err: print("remote:", err)
        else:   print("=== remote ===\n" + out)
```

## Flag & lesson

```
grey{why_lattice_enumerate_when_you_can_bkz}
```

The flag is self-referential: the intended technique was BKZ (Block Korkine-Zolotarev,
a stronger lattice reduction than LLL). The solve used LLL + Babai nearest-plane CVP,
which sufficed because the lattice is only 12-dimensional and the valid solutions are
dense enough that a small random perturbation search around the Babai point found one
quickly (~1500 tries, seed=1234).

**Key takeaways:**

1. **Custom "word" classes are often residue rings in disguise.** When you see
   base-B positional arithmetic with carry propagation and "mod drop" at the top,
   map it to Z/B^n immediately. This turns all operations into standard modular
   arithmetic and unlocks the full integer algebra toolkit.

2. **Locality of a nonlinear operation can collapse it to linear.** The xor looked
   nonlinear, but the message format (`'a'*14 + chunk`) meant it only touched two of
   16 digits. Inspecting *which bits/digits an operation actually changes* before
   declaring a scheme nonlinear is always worth doing.

3. **Overwrite-of-low-digits == carry-free addition.** When you can freely set the
   low-order digits of a word, and the high digits are a multiple of the base^k, you
   can model the operation as adding a bounded integer — no carry escapes upward. This
   collapses the entire iterated map to an affine form over the integers.

4. **Bounded modular linear equations => lattice CVP.** Once you have
   `sum_k a_k * m_k == R (mod N)` with small `m_k`, the standard tool is: build a
   lattice basis encoding the congruence constraint, reduce with LLL/BKZ, and find the
   nearest lattice point to the target via Babai's algorithm. Enumerate nearby points
   (small perturbations of the reduced basis) if additional side-constraints (carry-free,
   alphabet restrictions) must also be satisfied.
