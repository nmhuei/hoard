# Half Bit Wonder — Crypto (744 pts)

**Flag:** `grey{bLe1cH3nb4Ch3R_iZ_n0_1_Hit_WonD3R_oK4y???}`

## Challenge

> It turns out that without even leaking a full bit of nonce information, a
> post-processed signature-leakage instance can still give up its secret if you
> know how to look for the bias...

Static challenge (no server). Given: `output.json` containing the public parameters, 20 blocks of 4096 samples each, and a SHAKE256-XOR ciphertext. No live interaction required.

## Recon

**Handout files:**

```
dist-half_bit_wonder/
├── chall.sage          # challenge generator (references omitted secret.py)
├── output.json         # public data: q, L, T, M_per_block, blocks[], ciphertext_hex
└── README.md           # attack model description
```

**Key parameters from `output.json`:**

- $q = 2^{256} - 2^{32} - 2^9 - 2^8 - 2^7 - 2^6 - 2^4 - 1$ (secp256k1 curve order, 256-bit prime)
- $L = 2^{20} = 1\,048\,576$, $T = 20$ blocks, $M = 4096$ samples per block

**What each block provides:**

For block $t$, a public multiplier $r_t$ is given. The hidden block value is $y_t = r_t \cdot sk \bmod q$. Each sample is a pair $(a_i, z_i)$ satisfying:

$$k_i = z_i + a_i \cdot y_t \bmod q, \quad 0 \le k_i < \frac{q}{2}$$

with $a_i \in [1, L)$. The nonce's most significant bit is zero — the "half bit" leak.

Reading `chall.sage` confirms: $k_i = (z_i + a_i \cdot y_t) \bmod q$ and nonces are sampled from $[0, q/2)$.

## Vulnerability / key insight

This challenge is the **Hidden Number Problem (HNP) via Bleichenbacher-style biased-nonce lattice attack** — modelled after the LadderLeak pre-processing stage but given to us already post-processed with small $a_i$ coefficients.

### Step 1 — Modular interval intersection (per block)

Each sample $(a_i, z_i)$ constrains $y_t$ via:

$$z_i + a_i \cdot y_t \bmod q \in [0, q/2)$$

Rearranging, for integer $n$:

$$n \cdot q \le z_i + a_i \cdot y_t < n \cdot q + q/2$$

$$\frac{n \cdot q - z_i}{a_i} \le y_t < \frac{n \cdot q + q/2 - z_i}{a_i}$$

Since $y_t \in [0, q)$, the valid $n$ range for each sample is small (at most $a_i + 1$ values, but typically 1–2 for small $a_i$). The intersection of all sample constraints gives a tight interval for $y_t$.

Sorting samples by increasing $a_i$ and iterating is efficient: each new sample clips the running interval list. After 4096 samples with $a_i < 2^{20}$, the interval width collapses to roughly $q/L \approx 2^{236}$, and the intersection of multiple samples narrows it further to about $2^{222}$–$2^{226}$.

### Step 2 — HNP lattice (CVP via LLL + Babai)

After the per-block intersection we have:

$$r_t \cdot sk \bmod q \in [lo_t,\, hi_t), \quad t = 0, \ldots, T-1$$

Let $c_t = (lo_t + hi_t) / 2$ (center) and $\rho_t = (hi_t - lo_t) / 2$ (radius). This is exactly the **Hidden Number Problem**: find $sk$ such that $r_t \cdot sk - c_t \equiv e_t \pmod{q}$ with $|e_t| \le \rho_t$.

Build a scaled CVP lattice in $\mathbb{Z}^{T+1}$. Let $s_t = \lfloor q / \rho_t \rfloor$ be a per-block scale factor. The lattice basis $B$ is:

$$B = \begin{pmatrix}
q \cdot s_0 & 0 & \cdots & 0 & 0 \\
0 & q \cdot s_1 & \cdots & 0 & 0 \\
\vdots & & \ddots & & \vdots \\
0 & 0 & \cdots & q \cdot s_{T-1} & 0 \\
r_0 \cdot s_0 & r_1 \cdot s_1 & \cdots & r_{T-1} \cdot s_{T-1} & 1
\end{pmatrix}$$

The target vector is $\mathbf{t} = (c_0 \cdot s_0,\, c_1 \cdot s_1,\, \ldots,\, c_{T-1} \cdot s_{T-1},\, 0)$.

Any lattice point $sk \cdot (\text{last row}) + \sum_t n_t \cdot (\text{row } t)$ equals $(r_t \cdot sk \bmod q) \cdot s_t$ in position $t$ and $sk$ in the last coordinate. The closest lattice point to $\mathbf{t}$ has last coordinate $\pm sk$.

Run **LLL** ($\delta = 99/100$) to reduce $B$, then **Babai nearest-plane** on the reduced basis to find the closest vector. The last coordinate of the result is $\pm sk \bmod q$.

Verify the candidate by checking all public inequalities (all 4096 × 20 samples).

### Step 3 — Decryption

With $sk$ recovered, derive the stream key:

```python
stream = hashlib.shake_256(
    ("nothing to see here:" + str(sk)).encode()
).digest(len(ciphertext))
flag = bytes(c ^ s for c, s in zip(ciphertext, stream)).decode()
```

## Exploitation

**Step 1:** Load `output.json`, parse $q$, $L$, and the 20 blocks.

**Step 2:** Per-block interval intersection. Sort samples by $a_i$ ascending (larger $a_i$ → more intervals per wrap, so process small-$a_i$ samples first for efficiency). Maintain a list of disjoint valid intervals for $y_t$; intersect each sample's constraint. Take the widest surviving interval.

**Step 3:** Compute per-block centers and scale factors. Build the $(T+1) \times (T+1)$ integer lattice matrix. Run LLL via SymPy (`Matrix.lll(delta=QQ(99,100))`). Apply Babai nearest-plane with exact rational arithmetic to find the closest vector.

**Step 4:** Extract $sk$ from the last coordinate, verify against all samples, then SHAKE256-XOR to recover the flag.

Final solve script (`solve/attempt-codex-01/solve.py`):

```python
#!/usr/bin/env python3
import hashlib
import json
from fractions import Fraction
from pathlib import Path

from sympy import Matrix, QQ


CHALLENGE_DIR = Path(__file__).resolve().parents[2]
OUTPUT = CHALLENGE_DIR / "handout" / "dist-half_bit_wonder" / "output.json"


def ceil_div(n, d):
    return -((-n) // d)


def dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))


def intersect_sample(intervals, q, half_q, a, z):
    out = []
    for A, B in intervals:
        n0 = (a * A + z - half_q) // q - 2
        n1 = (a * (B - 1) + z) // q + 2
        n0 = max(n0, 0)
        n1 = min(n1, a)

        for n in range(n0, n1 + 1):
            lo = ceil_div(n * q - z, a)
            hi = ceil_div(n * q + half_q - z, a)
            lo = max(lo, A)
            hi = min(hi, B)
            if lo >= hi:
                continue
            if out and lo <= out[-1][1]:
                out[-1] = (out[-1][0], max(out[-1][1], hi))
            else:
                out.append((lo, hi))
    return out


def block_interval(block, q, half_q):
    intervals = [(0, q)]
    samples = sorted((int(a), int(z)) for a, z in block["samples"])
    for a, z in samples:
        intervals = intersect_sample(intervals, q, half_q, a, z)
        if not intervals:
            raise ValueError("empty interval intersection")
    return max(intervals, key=lambda pair: pair[1] - pair[0])


def babai_nearest_plane(basis, target):
    n = len(basis)
    dim = len(target)
    bstar = []
    norms = []

    for i, b in enumerate(basis):
        v = [Fraction(x) for x in b]
        for j in range(i):
            mu = Fraction(dot(b, bstar[j]), norms[j])
            for k in range(dim):
                v[k] -= mu * bstar[j][k]
        bstar.append(v)
        norms.append(dot(v, v))

    residual = [Fraction(x) for x in target]
    for i in range(n - 1, -1, -1):
        c = Fraction(dot(residual, bstar[i]), norms[i])
        if c >= 0:
            ci = (c.numerator + c.denominator // 2) // c.denominator
        else:
            ci = -((-c.numerator + c.denominator // 2) // c.denominator)
        if ci:
            for k in range(dim):
                residual[k] -= ci * basis[i][k]

    return [target[k] - int(residual[k]) for k in range(dim)]


def recover_sk(data):
    q = int(data["q"])
    half_q = q // 2

    intervals = []
    for block in data["blocks"]:
        lo, hi = block_interval(block, q, half_q)
        intervals.append((int(block["r"]), lo, hi))

    centers = []
    scales = []
    for _, lo, hi in intervals:
        width = hi - lo
        radius = max(1, (width + 1) // 2)
        centers.append((lo + hi) // 2)
        scales.append(max(1, q // radius))

    m = len(intervals)
    rows = []
    for i in range(m):
        row = [0] * (m + 1)
        row[i] = q * scales[i]
        rows.append(row)
    rows.append([intervals[i][0] * scales[i] for i in range(m)] + [1])

    target = [centers[i] * scales[i] for i in range(m)] + [0]
    reduced = Matrix(rows).lll(delta=QQ(99, 100))
    basis = [list(map(int, reduced.row(i))) for i in range(reduced.rows)]
    closest = babai_nearest_plane(basis, target)

    candidates = [closest[-1] % q, (-closest[-1]) % q]
    for sk in candidates:
        if all(
            (int(z) + int(a) * ((int(block["r"]) * sk) % q)) % q < half_q
            for block in data["blocks"]
            for a, z in block["samples"]
        ):
            return sk, intervals
    raise ValueError("no candidate satisfied all public inequalities")


def main():
    data = json.loads(OUTPUT.read_text())
    sk, intervals = recover_sk(data)
    ciphertext = bytes.fromhex(data["ciphertext_hex"])
    stream = hashlib.shake_256(
        ("nothing to see here:" + str(sk)).encode()
    ).digest(len(ciphertext))
    flag = xor_bytes(ciphertext, stream).decode()

    print(f"sk = {sk}")
    print(f"blocks = {len(intervals)}")
    print(f"flag = {flag}")


if __name__ == "__main__":
    main()
```

Recovered `sk = 81816147520924260298002346154819755554434662541243179778763662302481562789583`.

## Flag + lesson

`grey{bLe1cH3nb4Ch3R_iZ_n0_1_Hit_WonD3R_oK4y???}`

**Why it worked:** The half-MSB constraint on each nonce ($k_i < q/2$) is a modular bias. With 4096 small-coefficient samples per block, exact modular interval intersection narrows each hidden value $y_t = r_t \cdot sk \bmod q$ to a window of roughly $2^{222}$ out of $2^{256}$. Twenty independent windows on the same $sk$ provide 20 simultaneous HNP equations. A scaled CVP lattice — diagonal $q$-multiples encoding the modular periodicity, one last row encoding all $r_t$ values, and LLL + Babai for nearest-plane decoding — recovers $sk$ exactly. **General lesson:** even a single bit of nonce bias in a DSA/ECDSA-style scheme leaks the private key via lattice CVP once enough samples accumulate; the Bleichenbacher/LadderLeak preprocessing converts side-channel traces into exactly this reduced-HNP form.
