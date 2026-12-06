---
title: "babyRSA — crypto"
date: "2026-05-30"
---

# babyRSA · crypto

**Flag:** `grey{th1s_15_pr0b4bly_t00_34sy_n0w4d4y5_1n34v80n23}`

## Challenge

A standard-looking RSA encryption challenge. All parameters are embedded as
comments in the challenge source. No network service is needed.

Handout: `handout/challenge.py` (Python source + embedded parameters).

## Recon

`challenge.py` generates two 1024-bit primes `p` and `q`, then forms:

```
N = p^2 * q
e = 65537
c = m^e mod N
p_msb = (p >> 320) << 320   # top 704 bits of p; low 320 bits zeroed
```

The printed parameters are:

- `N` — 3072-bit (1024+1024+1024) modulus with the unusual `p^2 * q` structure.
- `e = 65537` — standard public exponent.
- `c` — ciphertext.
- `p_msb` — `p` with its low **320 bits** wiped to zero. This leaks the high
  704 bits of `p` (a 1024-bit prime).

The two unusual properties that drive the whole attack are:

1. `N = p^2 * q` instead of the normal `N = p * q`.
2. A partial leak of `p`: exactly 320 bits are unknown.

## Vulnerability / key insight

### 1. Coppersmith's method (small_roots) applies when you know most of a factor

Coppersmith's theorem (1996) says: given a monic polynomial `f(x)` of degree `d`
over `Z/N`, if there exists a root `x0` of `f` modulo some factor `b` of `N`
with `b >= N^beta`, and `|x0| <= N^(beta^2/d)`, then `x0` can be recovered in
polynomial time. In practice, SageMath's `small_roots(X=..., beta=...)` implements
this via lattice reduction (LLL).

Here we know `p_msb` (top 704 bits of `p`). Define:

```
f(x) = p_msb + x
```

`f(x0) = p` when `x0` is the unknown low 320 bits, so `x0 < 2^320`.
The factor we want to expose is `p`, and `p | N` with `p ~ N^(1/3)`, so
`beta = 1/3`. The Coppersmith bound for a degree-1 polynomial with `beta = 1/3`
is `X < N^(1/9) ~ 2^341`. Since `x0 < 2^320 < 2^341`, the bound is satisfied —
`small_roots` should converge.

### 2. Squaring the polynomial tightens the bound

The actual solve uses a stronger polynomial:

```
F(x) = (p_msb + x)^2
```

`F(x0) = p^2`, and `p^2 | N`. Since `p^2 ~ N^(2/3)`, we have `beta = 2/3`.
For a degree-2 polynomial with `beta = 2/3`, the bound is:

```
X < N^(beta^2 / d) = N^((4/9) / 2) = N^(2/9) ~ 2^682
```

Our `x0 < 2^320` is far below `2^682`, so we are well inside the solvable
regime. Using `F` rather than `f` means `small_roots` works with the default
(coarser) epsilon — the lattice is small and fast. This is the robust formulation.

### 3. Non-standard Euler phi for p^2 * q

For `N = p^2 * q`, the Euler totient is **not** `(p-1)(q-1)`. The correct value
follows from the multiplicativity of phi and `phi(p^2) = p(p-1)`:

```
phi(p^2 * q) = phi(p^2) * phi(q) = p*(p-1)*(q-1)
```

Using the wrong formula would produce a `d` that does not decrypt correctly.

## Exploitation

### Step 1 — Set up the polynomial over Z/N

```
PR = PolynomialRing(Zmod(N), 'x')
x  = PR.gen()
F  = (p_msb + x)^2
```

`F` is a degree-2 polynomial whose root modulo `p^2` is the unknown low 320 bits
of `p`. We want Coppersmith to find that root.

### Step 2 — Run small_roots

```
roots = F.small_roots(X=2**320, beta=2/3)
```

`X = 2^320` is the search bound (the unknown fits in 320 bits).
`beta = 2/3` tells the algorithm that the hidden factor we care about is at
least `N^(2/3)` in size (`p^2`).

SageMath's LLL-based implementation recovers `x0` in seconds.

### Step 3 — Recover p and q

```
p = p_msb + int(x0)
assert (p >> 320) << 320 == p_msb   # high-bit sanity check
q = N // (p * p)
assert p * p * q == N               # factorization check
```

### Step 4 — Compute phi and decrypt

```
phi = p * (p - 1) * (q - 1)
d   = inverse_mod(e, phi)
m   = pow(c, d, N)
flag = bytes.fromhex('%x' % int(m))
```

### Complete solver

```python
#!/usr/bin/env sage
# babyRSA -- N = p^2 * q, e=65537, leak p_msb = top 704 bits of p (low 320 unknown).
# Robust recovery: square the polynomial so the modulus divisor is p^2 | N.
#   F(x) = (p_msb + x)^2  =>  F(x0) = p^2,  gcd(F(x0), N) = p^2 = N^(2/3)  -> beta = 2/3
#   Reachable bound for deg-2 / beta=2/3: X < N^(beta^2/d) = N^((4/9)/2) = N^(2/9) ~ 2^682.
#   Our unknown is only 2^320, so this works with Sage's DEFAULT epsilon (large margin, small lattice, fast).
# Then q = N // p^2, phi = phi(p^2 q) = p*(p-1)*(q-1), d = e^-1 mod phi, m = c^d mod N.

from sage.all import Zmod, PolynomialRing, gcd, inverse_mod

N = 5719300213779416325256851872776653027909324796877980266623820853004372155651167511423224414632272876342158618719118179208478001636341899099528646494526203750084698800865188462434285701279650572207992894090302998548688725906478023040537073099383489711982025366195427469717026986469066749571108939664745316435656488569015098153972065848624534362015092440479695978631761994006932750400906889640107789127512764074346248128043011984471359609821574453323047654584775243523902707246020699856068373535601357839110102440230119874693153144413068688290774763773224467944612311432882306158122792771725498430902087078987633336389884507757858000063129368882837142878521889942491669146453735035290325920261800208095653618064739376507336260187554260778403514940612792680404222242859310504543770440022560490322100737286970267071807911344302752300705166258696759916883289235231670330781384554908339815876619584285370056219492835330942549684523
e = 65537
c = 3453154202590746781685514519790348383428338605487549487270128792659072556281636678280511773567835079028474292982679510231923435878884885237624882865115246649902877850582126586700485642648071714339322400197836517905800450717268263616517430543006579504454859265482502621450278452767326791955463687257023337725005567135904550180383037357808080551500610767788808151441444668096967124987975629159782873899298897106442212568575708981853836342013689720692182163885329693891440331336963609012657536639479246741688764399127691883385659118805732448894529515480200957295220114263587314599856974679084450372880727895481251960873630330383420029310933430701001785785351854046372347844767995279204913082872388137875518193161738798774534319457081813314436615565470196729234621658338220505611130331601866241538369675807371138910218433500129704202635106783563290926976284549401611825540046779947998046960428549930559981451042852204851177799625
p_msb = 179147486404486085085422197280000587511454751621722835223057137715594698827830504944899819370021301435651195665075445171992202325618549266532203524209842043097900940030382430999458527271239232703644029719824618423720152310281214560237886839107002367276333501889400036667383309616741614584516490568102496436224

UNKNOWN = 320
X = 2**UNKNOWN

PR = PolynomialRing(Zmod(N), 'x')
x = PR.gen()
F = (p_msb + x)**2  # divisible by p^2 | N

print("Running small_roots(beta=2/3, default epsilon) on (p_msb+x)^2 ...", flush=True)
roots = F.small_roots(X=X, beta=2.0/3.0)
print("roots:", roots, flush=True)

# Fallback: tighten epsilon if default missed (should not be needed).
if not roots:
    print("default epsilon found nothing; retrying epsilon=0.03 ...", flush=True)
    roots = F.small_roots(X=X, beta=2.0/3.0, epsilon=0.03)
    print("roots:", roots, flush=True)

assert roots, "no root found -- Coppersmith did not converge"

p = None
for r in roots:
    cand = p_msb + int(r)
    if 1 < cand < N and N % cand == 0 and (cand * cand) <= N and N % (cand * cand) == 0:
        p = cand
        break
    # safety: gcd in case the recovered root corresponds to p^2 form
    g = int(gcd(cand, N))
    if 1 < g < N and N % g == 0:
        p = g
        break

assert p is not None, "no valid factor among roots"
assert (p >> 320) << 320 == p_msb, "recovered p high bits mismatch"
print("p =", p, flush=True)

q = N // (p * p)
assert p * p * q == N, "factorization mismatch"
print("q =", q, flush=True)

phi = p * (p - 1) * (q - 1)   # Euler phi of p^2 * q
d = inverse_mod(e, phi)
m = pow(c, d, N)

hexstr = '%x' % int(m)
if len(hexstr) % 2:
    hexstr = '0' + hexstr
flag = bytes.fromhex(hexstr)
print("FLAG:", flag, flush=True)
```

## Flag & lesson

```
grey{th1s_15_pr0b4bly_t00_34sy_n0w4d4y5_1n34v80n23}
```

The `N = p^2 * q` structure is a classic weak RSA variant. Leaking even a
majority of the bits of `p` (704 of 1024 here) allows Coppersmith's
small-roots method to recover the remaining bits via LLL-based lattice
reduction. Squaring the polynomial (`F(x) = (p_msb+x)^2`) exploits the
fact that `p^2 | N`, raising `beta` from `1/3` to `2/3` and giving a bound
of `2^682` against an unknown of only `2^320` -- a huge margin that makes
the default Sage parameters work without tuning. Once `p` is known, the
non-standard totient `phi = p*(p-1)*(q-1)` is the only other wrinkle.

**Key takeaways:**

1. **N = p^k * q signals Coppersmith, not standard factoring.** When the
   modulus has a repeated prime factor, `p^k | N` raises beta and makes
   partial-key recovery much easier than with a balanced semiprime.

2. **Squaring the hint polynomial is free and powerful.** If you know the
   high bits of `p` and `p^2 | N`, set `F(x) = (p_hint + x)^2`. The root
   is still the same unknown, but `beta` doubles (from `~1/3` to `~2/3`),
   and the Coppersmith reachable bound grows from `N^(1/9)` to `N^(2/9)`.

3. **phi(p^2 * q) = p*(p-1)*(q-1), not (p-1)*(q-1).** Always re-derive
   Euler's totient from first principles when the modulus is non-standard.
