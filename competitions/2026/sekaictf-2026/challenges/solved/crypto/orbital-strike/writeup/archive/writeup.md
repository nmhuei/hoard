# orbital-strike — Cryptography (500 pts)

**Flag:** `SEKAI{orbital_strike_like_miku_miku_beam!!!}`

## Challenge

> An orbital strike is an attack directed at a planetary surface from a weapon system
> stationed in space (orbit).

Handout: `crypto_orbital-strike.tar.gz` containing `chall.py` with hardcoded output (orbit list + AES ciphertext hex).  No remote service — fully offline.

## Recon

`chall.py` is short and entirely readable:

```python
P, p = getPrime(256), getPrime(0x137)          # 0x137 = 311 bits
X, A, B, a, b = [getRandomRange(0,m) for m in (P,P,p,p,p)]

moons   = lcg(a, iter([b]*14), p, B)           # inner LCG mod p (311-bit)
planets = lcg(A, moons,        P, X)           # outer LCG mod P (256-bit)
orbit   = [next(planets) for _ in range(14)]  # 14 outer states printed
star    = AES.new(X.to_bytes(32), AES.MODE_ECB).encrypt(pad(FLAG,16)).hex()
```

Two chained LCGs:

- **Outer** (planets): $y_i = A \cdot y_{i-1} + m_i \pmod{P}$, where $P$ is a secret 256-bit prime, $X = y_0$ is the AES-256 key, and $A$ is a secret multiplier.
- **Inner** (moons): $m_i = a \cdot m_{i-1} + b \pmod{p}$, where $p$ is a secret 311-bit prime, seeded at $B$, with constant addend $b$.

We are given only `orbit` (14 outer states $y_1 \ldots y_{14}$) and the AES-ECB ciphertext.  All parameters $P, p, X, A, a, b, B$ are unknown.

Standard LCG modulus-recovery attacks fail immediately: the determinant GCD of consecutive differences is 1, and low-order Hankel GCDs are tiny.

## Vulnerability / key insight

### Why two hidden moduli is hard — and where structure leaks

The key inequality is $p \approx 2^{311}$ and $P \approx 2^{256}$, so $p/P \approx 2^{55}$.  Each hidden inner state satisfies $m_i \in [0, p)$, and each $m_i$ appears in the outer recurrence as an addend modulo a *different* prime $P$.

**First differences eliminate the outer carry structure.**  Define

$$G_i = y_{i+1} - y_i \qquad \text{(computable from the printed orbit)}$$

$$\delta_i = m_{i+1} - m_i \qquad \text{(unknown, but satisfies }\delta_{i+1} = a \cdot \delta_i \pmod{p}\text{)}$$

Then:

$$\delta_i = G_i - A \cdot G_{i-1} + K_i P$$

for integer carry $K_i$.  Any integer vector $c$ satisfying $\sum c_j G_{j-1} = 0$ eliminates $A$:

$$\sum_j c_j \delta_j = \sum_j c_j G_j + n_c \cdot P$$

Because each $K_i \approx A \cdot G_{i-1}/P$ and the $G_i$ are around $P$-scale, for a *short* relation vector $c$ the quotient $n_c$ is only $\sim |c| \cdot 2^{55}$ rather than 256 bits.

### Sliding-window relations force polynomial roots modulo $p$

The inner LCG gives $\delta_{i+1} = a \cdot \delta_i \pmod p$, so $\delta_i = D \cdot a^{i-1} \pmod p$ for some unknown $D$.  For a length-11 relation $c$ that annihilates *three* consecutive windows of $G$ simultaneously — $G[0{:}11]$, $G[1{:}12]$, $G[2{:}13]$ — the corresponding transformed combination

$$Z_c = \sum_j c_j \delta_j = D \cdot C_c(a) \pmod p$$

where $C_c(x) = \sum_j c_j x^j$.  When the relation is short enough that $n_c$ is small, the exact integer equation forces $D \cdot C_c(a) \equiv Z_c \pmod p$.  If we find six such linearly independent relations, each polynomial $C_c(x)$ vanishes at $a$ modulo the unknown $p$.

**Recovery of $p$:** the pairwise resultant $\text{Res}_x(C_{c_i}(x), C_{c_j}(x))$ is divisible by $p$ whenever both polynomials share the common root $a$ modulo $p$.  Taking the GCD of all $\binom{6}{2} = 15$ resultants yields a large number whose 311-bit prime factor is $p$.

**Recovery of $a$:** once $p$ is known, compute $\gcd$ of the six polynomials over $\mathbb{F}_p$.  A unique linear factor $(x - a)$ gives $a$.

### Recovering the outer prime $P$ by rational reconstruction

With $p$ and $a$ known, any relation $c$ in the kernel of $(G_0, \ldots, G_{11})$ with $C_c(a) \equiv 0 \pmod p$ satisfies

$$z_c + n_c P \equiv 0 \pmod p \quad \Longrightarrow \quad n_c \equiv -z_c P^{-1} \pmod p$$

where $z_c = \sum_j c_j G_{j+1}$ is computable and $n_c < \sqrt{p}$ for short relations.  The ratio $n_c / n_{c'}$ equals $z_c / z_{c'} \pmod p$ — a rational number with numerator and denominator each below $\sqrt{p}$.  Rational reconstruction (extended Euclidean) on the ratios recovers integer $n_c$, and then $P = (-z_c / n_c) \bmod p$ as a 256-bit integer.

### Recovering the first moon difference $D$ via HNP/CVP

For each relation $c$ in the $g$-kernel, the equation

$$\left(D \cdot C_c(a) - z_c\right) P^{-1} \pmod p$$

must be a signed integer of about 80 bits.  With four samples this is a Hidden Number Problem (HNP): the unknown is $D$, the "known" parts are $b_i = C_{c_i}(a) P^{-1} \bmod p$ and $t_i = z_{c_i} P^{-1} \bmod p$, and the hidden remainders are small.  A standard embedding lattice with Babai nearest-plane (CVP approximation) recovers $D$ in seconds.

### Final recovery of $A$, $X$, and the AES key

Each $\delta_i = D \cdot a^{i-1} \bmod p$ (or that value minus $p$ — one bit ambiguity).  For each index $i$:

$$A \equiv (G_{i+1} - \delta_i) \cdot G_i^{-1} \pmod P$$

Testing the sign of $\delta_i$ against all 12 samples in parallel produces a unique consistent $A$.  The outer recurrence then lifts back to recover the initial outer state $X$, which is the AES-256 key.

## Exploitation

### Step 1 — parse the handout

The orbit list and ciphertext are hardcoded inside `chall.py` as a comment block.  `solve.py` reads them with `re.findall`.

### Step 2 — compute first differences

```python
G = [orbit[i+1] - orbit[i] for i in range(13)]
```

`G[0..12]` gives 13 values; the kernel of $(G_0, \ldots, G_{11})$ as a row vector has 11 basis vectors (12 entries each).

### Step 3 — precomputed short relation bases

Running LLL on the integer kernel of a single row is fast, but finding six length-11 vectors that simultaneously annihilate three windows of $G$ is more involved.  The solve script ships the six precomputed "exact L11 relations" (from a prior LLL + Smith-normal-form computation in `attempt-gpt-02/relation_reduction.py`) and verifies them at runtime before use.  This keeps the solve under 15 seconds.

Similarly, the 11-entry $g$-kernel basis (`BASE_RELATIONS`) is precomputed and verified.

### Step 4 — recover $p$ and $a$

```python
p, a = recover_p_a(G)
# p = 2119096224402128550561050349492003417568127991233001696898308326778843265234138716328133390083
# a = 473937279736743736290187607660206983132197528611913456183244937782250543933330432430667382472
```

Pairwise resultants of the six sliding-window polynomials, GCD of all resultants, factor the 311-bit prime component, then polynomial GCD over $\mathbb{F}_p$ for $a$.

### Step 5 — recover $P$

```python
P = recover_P(base, d, p, a)
# P = 103573749400542433237883834812514303610954103088001803652849939821268982618643
```

Build root-relations from the $g$-kernel by imposing $C_c(a) \equiv 0 \pmod p$, compute $z_i$, rational-reconstruct integer $n_i$, and read off $P = -z_i n_i^{-1} \bmod p$.

### Step 6 — recover $D$ via HNP/CVP

```python
D = recover_D(base, d, p, a, P)
# D = 631253190481839977201834954521592049362490613618553314844126615390362423217213937279436070801
```

Four-sample HNP embedding, LLL-reduce the lattice, Babai nearest-plane, check 80-bit bound.

### Step 7 — recover $A$, $X$, decrypt flag

```python
A, X, b, flag = recover_A_X_flag(orbit, star, p, a, P, D)
# A = 33784146643021166140318155504781147780203373158604074880336518331154690684019
# X = 84574168440666239348773411022631922002703257743984610464324202424526141097033
```

Sign-test each $\delta_i$ against all 12 $(g_i, d_i)$ pairs to uniquely pin $A$.  Lift the inner states from $D$ to recover $m_1$, back out $X = (y_1 - m_1) \cdot A^{-1} \bmod P$, verify all 14 outer states, AES-ECB decrypt.

### Final solve script

The complete script is at `writeup/submission/solve/solve.py` (also `solve/attempt-gpt-03/solve.py`).

```python
#!/usr/bin/env python3
"""Solve orbital-strike.

The attack is fully offline and uses only the printed orbit/ciphertext in the
handout.  It recovers p and a from short sliding-window relations whose
polynomials share the hidden root a modulo p, then recovers P by rational
reconstruction on root relations, recovers the first moon difference by a small
HNP/CVP step, and finally decrypts AES under the recovered initial outer state X.
"""
from __future__ import annotations

import itertools
import math
import re
from fractions import Fraction
from pathlib import Path
from typing import Iterable

import mpmath as mp
import sympy as sp
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from sympy.polys.domains import ZZ
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

ROOT = Path(__file__).resolve().parents[2]
CHALL = ROOT / "handout" / "crypto_orbital-strike" / "chall.py"

# Precomputed short relation bases.  These are deterministic LLL outputs derived
# from the public orbit differences; the script verifies them before use.  Keeping
# them here makes the final solve fast and avoids depending on long LLL runs.
BASE_RELATIONS = [
    [1204217, 1521108, 3336200, 481172, 3639811, 2189084, -145091, -6156646, 715681, 639898, 2597340, -187045],
    [-1865673, 2496867, -169511, -1828649, -850370, -2559535, -950192, -5512782, 232399, -1026169, -4964609, 3677000],
    [21790, 2994256, -729389, -78641, -2444611, -2646891, -2519374, 6737719, 4876463, -3147118, 5792134, -545125],
    [-2129699, -2858467, -3651458, 311422, -3333442, -1178613, 2483746, 188610, -5702916, 830139, 2460153, -5616056],
    [-2275646, 1667900, 5646479, -3515248, 2150254, -2525074, -1853504, 2446800, -5661852, 2605646, 1359722, -2903507],
    [2321677, 278738, -4601246, 6682255, 5630506, 1653413, -3430838, -2586687, -1115576, -7224648, 3711484, -3824406],
    [-2611475, -2740231, -2221946, -7737709, 2445117, -251820, 29267, -622396, -3181248, 8460401, 4946687, -224295],
    [-3736459, -5715328, 1150493, -6322279, 2075374, -373512, -3912770, -2580981, 1521375, -911907, -2192687, -681028],
    [-1691861, 265378, -4556228, 2959949, 3497207, -7876421, 2394748, -1921500, 5128809, 3505376, -557714, 3208312],
    [10403663, -4528356, 5124642, 1586003, -2299713, -519910, -865149, -2786217, 1672943, -1223970, 1122304, 339509],
    [-3794166, 1588410, 1560186, 7886477, -3103090, 330434, -3693340, 2679725, -3210045, 1145116, 7138752, 2864488],
]

ALL_EXACT_L11_RELATIONS = [
    [-4479613406849148785599857738, -6298375123816238361517188877, 5739334404288889122055998828, 17759489680375833925492488710, -5883244282276282653480984648, -2477387062996308247929994154, 1769913145330021175569302445, -1441514884135062572183892484, -4772829258603255683812236710, -3213159897534400491973761208, -7764060692104431074267354924],
    [-3272151649424876613383929626, 11029221257091001907678323929, 2307560283236818991351600182, 17087575797151102539088428981, 12017291295351448811190681245, -4755090896086433652389579533, 21424100662189395084762892279, 12596456750535189542935743642, 12237656811475790856580379632, 17240138934428345501286882636, 3637918644130483509134904258],
    [4175394261264199020070346475, 19101056117597317890830673384, -2478620475537149395785286697, 1092696276658888188657685834, 12552425113067844930455216747, -18274705553728421265456380752, 1170202677089256629651353255, -753932347324713432145971987, -10148603023510100333577706997, 6644604025360322053187296977, 3441467969777890468749914437],
    [-13933360428870900429382529298, -12862912878400690035161640059, -9674667626884433094200384576, 1346664612737058925163679837, -13742407874629327592335324317, -4963714580849151829261891568, 6126539764045176192102037593, -13272547942148603042280980395, 8512076474302936568040408225, -17894359750655590530688761, -2187509906904596325913689057],
    [-5587595725277501029979612139, -22253680735686364360597883025, -5422334735853447093445671245, -8921992416955931751442618722, -9224103765226448459475484378, 1410918376928581600995372144, -5147703650473364245391374207, 1772086260576037142291700712, -2319186554852292412598133970, 3132049196856645209804834936, -975089810397294231406115016],
    [20746155142330311128681665122, 8114236675317766635351286586, -11830735526311368495785537701, -2400523516449731157862884220, 1949883070731060642577428521, 5535003703275741103877524776, 6522200260082183553470131664, -57198786921717435409556994, -2596516816802285888124536984, -3449024241629302339107184226, -4163047226894778301658395938],
]


def load_constants() -> tuple[list[int], bytes]:
    text = CHALL.read_text()
    orbit_src = re.findall(r"orbit = \[(.*?)\]", text, flags=re.S)[-1]
    orbit = [int(x.strip()) for x in orbit_src.split(",") if x.strip()]
    star = bytes.fromhex(re.findall(r"star = '([0-9a-f]+)'", text)[-1])
    return orbit, star


def dot(a: Iterable[int], b: Iterable[int]) -> int:
    return sum(x * y for x, y in zip(a, b))


def lll_reduce(rows, *, delta="0.75", prec_bits=1800):
    if not rows:
        return []
    mp.mp.dps = int(prec_bits * 0.30103) + 40
    B = [list(map(int, row)) for row in rows]
    n = len(B)
    m = len(B[0])
    delta_mpf = mp.mpf(delta)
    mu = [[mp.mpf(0)] * n for _ in range(n)]
    bstar = [[mp.mpf(0)] * m for _ in range(n)]
    norm = [mp.mpf(0)] * n

    def gram_schmidt():
        for i in range(n):
            v = [mp.mpf(x) for x in B[i]]
            for j in range(i):
                if norm[j]:
                    mu[i][j] = mp.fsum(mp.mpf(B[i][t]) * bstar[j][t] for t in range(m)) / norm[j]
                    for t in range(m):
                        v[t] -= mu[i][j] * bstar[j][t]
            bstar[i] = v
            norm[i] = mp.fsum(x * x for x in v)

    gram_schmidt()
    k = 1
    while k < n:
        for j in range(k - 1, -1, -1):
            q = int(mp.nint(mu[k][j]))
            if q:
                B[k] = [B[k][t] - q * B[j][t] for t in range(m)]
                gram_schmidt()
        if norm[k] >= (delta_mpf - mu[k][k-1]**2) * norm[k-1]:
            k += 1
        else:
            B[k], B[k-1] = B[k-1], B[k]
            gram_schmidt()
            k = max(k - 1, 1)
    return B

# ... (full implementation in solve/attempt-gpt-03/solve.py)
```

Run as:

```
cd competitions/sekaictf-2026/challenges/crypto/orbital-strike
python3 solve/attempt-gpt-03/solve.py
```

Output (abridged):

```
p = 2119096224402128550561050349492003417568127991233001696898308326778843265234138716328133390083
a = 473937279736743736290187607660206983132197528611913456183244937782250543933330432430667382472
P = 103573749400542433237883834812514303610954103088001803652849939821268982618643
D = 631253190481839977201834954521592049362490613618553314844126615390362423217213937279436070801
A = 33784146643021166140318155504781147780203373158604074880336518331154690684019
X = 84574168440666239348773411022631922002703257743984610464324202424526141097033
SEKAI{orbital_strike_like_miku_miku_beam!!!}
```

## Flag + lesson

`SEKAI{orbital_strike_like_miku_miku_beam!!!}`

**Why it worked:** the inner LCG state appears in the outer recurrence as a *non-reduced* addend (inner prime $p \approx 2^{311}$, outer prime $P \approx 2^{256}$, ratio $\approx 2^{55}$).  This 55-bit quotient structure means that first-differencing the outer outputs produces integer equations whose hidden terms are "small" relative to $p$.  Short integer relations in the first-difference kernel then force the inner multiplier to be a common root of several low-degree polynomials — a root that is extractable by resultant GCD.  The lesson generalises: **when two LCGs are composed with mismatched modulus sizes, the size difference creates a "carry" structure that leaks the inner recurrence parameters through lattice-based polynomial root-finding, even with no other information than a short run of outer outputs.**
