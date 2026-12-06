# Long Khipu Braids — Crypto (1000 pts)

**Flag:** `grey{kn0t5_BiNd_s3CreTs_w1Th0Ut_w0rdZ_0ops_1_t1nK_i_Ti3D_mY_h4Ndz_2gether...}`

## Challenge

Alice and Bob are learning about the ancient Incan civilization, and decided to fool Mallory this time by using a khipu-inspired scheme to perform their key exchange.

Picture convention:
- Bob publishes the `bob_P_*` cords.
- Alice publishes the `alice_E_*` cords.
- Strands are numbered where they attach to the primary cord.
- Read crossings from the primary cord downward.
- Each horizontal register contains exactly one adjacent crossing.
- A positive crossing has the left/top strand pass over the adjacent right strand; a negative crossing has it pass under.
- At each crossing, the strand drawn on top is the over-strand; the other strand continues underneath it.
- The side knots are just khipu-style register markers; ignore them when reading the crossings.

Handout: `dist-long_khipu_braids.zip` containing `challenge.py`, `exchange.html`, and 14 SVG cord files (`bob_P_1.svg` through `bob_P_7.svg`, `alice_E_1.svg` through `alice_E_7.svg`).

## Recon

**Files:**
- `challenge.py` — the public handout stub: declares parameters ($N=8$, $P=10000019$, $Q=17$, $T=42$), a braid-cord manifest (crossing counts ~150–177 per cord), a fixed `NONCE`, `CIPHERTEXT`, and a 128-bit `TAG`. Defines `serialize_state`, `derive_key`, and `open_sealed_cord`.
- `exchange.html` — presents the protocol: Bob publishes one cord per base crossing, Alice replies with matching ephemeral cords, and the sealed cord holds the nonce + ciphertext + tag.
- 14 SVG files — each SVG encodes a braid word: coloured strand lines cross in a vertical column, each `<g class="crossing">` group encodes one signed Artin generator.

**Protocol read:**
- $B_8$ (8-strand braid group): generators $\sigma_1, \ldots, \sigma_7$.
- Bob chooses a secret braid $b \in B_8$ and publishes conjugates of the standard generators: $P_i = b \cdot \sigma_i \cdot b^{-1}$.
- Alice independently chooses a secret braid $a \in B_8$ and publishes $E_i = a \cdot \sigma_i \cdot a^{-1}$.
- The shared secret is a commutator-like combination of the conjugators — specifically $A \cdot B \cdot A^{-1} \cdot B^{-1}$, derived by evaluating the Lawrence-Krammer representation of the conjugators over $\mathbb{F}_P$.
- The flag key is `SHA-256(b"Long-Khipu-Braids-v4.0" + serialize(shared_state))`, authenticated with a truncated SHA-256 tag and decrypted via SHAKE-256.

**Cryptographic structure:** this is a non-abelian Diffie-Hellman analogue in $B_8$. The assumed hardness is the **Conjugacy Search Problem (CSP)**: given $\{P_i\}$ and knowing $\{\sigma_i\}$, find $b$ such that $P_i = b \sigma_i b^{-1}$.

## Vulnerability / key insight

**The Lawrence-Krammer representation breaks the CSP at this parameter size.**

The **Lawrence-Krammer (LK) representation** (Bigelow 2001, Krammer 2002) is a faithful matrix representation of $B_n$ over the ring $\mathbb{Z}[q^{\pm 1}, t^{\pm 1}]$. It maps each braid to a $\binom{n}{2} \times \binom{n}{2}$ matrix over pairs $(i,j)$ with $1 \le i < j \le n$. For $n=8$ this gives dimension $D = 28$.

Evaluated over a finite field $\mathbb{F}_P$ with specific integer specialisations $q=17$, $t=42$, the representation is still a group homomorphism. The conjugation relation $P_i = b \sigma_i b^{-1}$ becomes a **matrix conjugation**:

$$\rho(P_i) = \rho(b)\,\rho(\sigma_i)\,\rho(b)^{-1}$$

Let $X = \rho(b)$. Rearranging:

$$X \cdot \rho(\sigma_i) = \rho(P_i) \cdot X \quad \text{for all } i = 1,\ldots,7$$

This is a **linear system** in the $D^2 = 784$ entries of $X$. Each equation $X \sigma_i = P_i X$ contributes $D^2 = 784$ scalar equations (one per matrix entry), so the combined system over all 7 generators has $7 \times 784 = 5488$ equations in 784 unknowns over $\mathbb{F}_P$.

The system is underdetermined but has **nullity 1** in practice — a single free variable, corresponding to scalar multiples of the conjugator (since $c \cdot X$ solves whenever $X$ does, for any scalar $c$). Setting the free variable to 1 and back-substituting gives an invertible matrix, which is $\rho(b)$ up to scalar.

**Why scalar cancels:** the shared key is the commutator $A B A^{-1} B^{-1}$ of the recovered conjugators. If the true conjugators are $\rho(a)$ and $\rho(b)$ up to scalars $\lambda$ and $\mu$:

$$(\lambda A)(\mu B)(\lambda A)^{-1}(\mu B)^{-1} = \lambda\mu\lambda^{-1}\mu^{-1} \cdot A B A^{-1} B^{-1} = A B A^{-1} B^{-1}$$

The scalars cancel exactly. So the recovered commutator is the true shared state regardless of which particular non-zero multiple was chosen for each conjugator.

**General lesson:** braid-group-based key exchange that relies on the CSP is broken when a faithful linear representation is available. The LK representation reduces the non-linear conjugacy problem to solving a linear system over a finite field — a polynomial-time operation. This is why real braid-crypto proposals have been largely abandoned: representations linearise the problem.

## Exploitation

### Step 1 — Parse SVG cords to braid words

Each SVG cord file contains one `<g class="crossing">` group per register. Within each group, two `<path>` elements start at x-coordinates identifying which adjacent strands are involved. The left strand's x-coordinate gives the generator index via `round((left_x - 62.0) / 42.0) + 1`. SVG paints paths in order (later = on top), so the second `<path>` is the over-strand; sign is positive if the right path's starting x is less than the left path's (meaning the right strand is actually the top/over one — the sign convention follows the challenge description).

```python
def parse_svg(path):
    text = path.read_text()
    words = []
    for g in re.findall(r'<g class="crossing">(.*?)</g>', text, flags=re.S):
        paths = re.findall(r'<path d="M ([0-9.]+) [0-9.]+ C .*?"', g)
        x0, x1 = float(paths[0]), float(paths[1])
        left = min(x0, x1)
        gen = round((left - 62.0) / 42.0) + 1
        sign = 1 if x1 < x0 else -1   # later path is on top; positive = left over right
        words.append((gen, sign))
    return words
```

Each cord has ~150–177 crossings. Bob has 7 cords; Alice has 7 cords.

### Step 2 — Build the Lawrence-Krammer generators

The standard LK matrix for $\sigma_k$ acts on the basis indexed by pairs $(j, l)$ with $1 \le j < l \le 8$. The Bigelow/Krammer formula (using the column-action convention, applied on the right) is:

$$\sigma_k(e_{j,l}) = \begin{cases}
e_{j,l} & k \notin \{j-1,\, j,\, l-1,\, l\} \\
q\,e_{k,l} + (q^2-q)\,e_{k,j} + (1-q)\,e_{j,l} & k = j-1 \\
e_{j+1,l} & k = j,\ j \neq l-1 \\
q\,e_{j,k} + (1-q)\,e_{j,l} - (q^2-q)t\,e_{k,l} & k = l-1,\ k \neq j \\
e_{j,l+1} & k = l \\
-t\,q^2\,e_{j,l} & k = j = l-1
\end{cases}$$

All arithmetic is $\bmod P = 10000019$, with $q = 17$, $t = 42$, $D = 28$.

Matrix products accumulate on the right (`mat_mul(m, g)`) because the word is evaluated left-to-right with right-multiplication.

### Step 3 — Evaluate public braid words

```python
bm = [eval_word(w) for w in words_bob]   # Bob's P_i as LK matrices
em = [eval_word(w) for w in words_alice]  # Alice's E_i as LK matrices
```

Verify that both satisfy the Artin braid relations (far commutativity + braid relation $\sigma_i\sigma_{i+1}\sigma_i = \sigma_{i+1}\sigma_i\sigma_{i+1}$) — both pass, confirming correct parsing.

### Step 4 — Recover conjugators by linear algebra

For each party, solve $X \cdot \sigma_i = P_i \cdot X$ for $i=1,\ldots,7$. In index form (column $c$, row $r$, free index $k$):

$$\sum_k X_{r,k}\,[\sigma_i]_{k,c} = \sum_k [P_i]_{r,k}\,X_{k,c}$$

Rearranging gives a sparse linear system in the $D^2$ unknowns $\{X_{r,c}\}$. Use sparse RREF (reduced row echelon form) over $\mathbb{F}_P$ to find the nullspace. The nullity is 1; pick the free basis vector, back-substitute, and check invertibility.

Both Bob and Alice yield an invertible conjugator. The system has rank 783 / nullity 1.

### Step 5 — Open the sealed cord with the commutator

The candidate shared states to try include direct products, substitutions, and commutators. The one that opens the seal is:

$$\text{state} = A \cdot B \cdot A^{-1} \cdot B^{-1}$$

where $A = \text{conj\_alice}$ and $B = \text{conj\_bob}$ are the recovered (left-side) conjugators.

```python
ai = mat_inv(a)
bi = mat_inv(b)
state = mat_mul(mat_mul(mat_mul(a, b), ai), bi)
pt = try_open(state)
# → b"grey{kn0t5_BiNd_s3CreTs_w1Th0Ut_w0rdZ_0ops_1_t1nK_i_Ti3D_mY_h4Ndz_2gether...}"
```

The `try_open` function derives the key as `SHA-256(context + serialize(state))`, checks the 16-byte tag `SHA-256(key + nonce + ciphertext)[:16]`, then decrypts with `SHAKE-256(key + nonce) XOR ciphertext`.

### Full solve script

```python
#!/usr/bin/env python3
import hashlib
import operator
import os
import re
from pathlib import Path

P = 10000019
Q = 17
T = 42
N = 8
D = N * (N - 1) // 2
KDF_CONTEXT = b"Long-Khipu-Braids-v4.0"
NONCE = bytes.fromhex("7f8216546ff62ce246731fe8fb2d3384")
CIPHERTEXT = bytes.fromhex(
    "bf35c25852ca13f694e38bff3ff7c6597b99f5280995070401f71f5187ff0bc520459a8979d93b1012383c3d54140185ae8eea4feb53266421c018e1a434b4e739734be69d2a49b064fb6a6331"
)
TAG = bytes.fromhex("b369a66ed69d804c9ddad3cf2ecf316b")

ROOT = Path(__file__).resolve().parents[2] / "handout" / "dist-long_khipu_braids"
PARSE_SIGN = int(os.environ.get("PARSE_SIGN", "1"))
WORD_SIDE = os.environ.get("WORD_SIDE", "right")
SPECIAL_SIGN = int(os.environ.get("SPECIAL_SIGN", "-1"))


def mat_eye():
    return [[1 if i == j else 0 for j in range(D)] for i in range(D)]


def mat_mul(a, b):
    out = [[0] * D for _ in range(D)]
    for i, row in enumerate(a):
        oi = out[i]
        for k, aik in enumerate(row):
            if aik:
                bk = b[k]
                for j, bkj in enumerate(bk):
                    oi[j] = (oi[j] + aik * bkj) % P
    return out


def mat_inv(a):
    aug = [row[:] + [1 if i == j else 0 for j in range(D)] for i, row in enumerate(a)]
    for col in range(D):
        piv = None
        for r in range(col, D):
            if aug[r][col] % P:
                piv = r
                break
        if piv is None:
            raise ValueError("singular")
        aug[col], aug[piv] = aug[piv], aug[col]
        inv = pow(aug[col][col] % P, -1, P)
        aug[col] = [(x * inv) % P for x in aug[col]]
        for r in range(D):
            if r == col:
                continue
            f = aug[r][col] % P
            if f:
                aug[r] = [(x - f * y) % P for x, y in zip(aug[r], aug[col])]
    return [row[D:] for row in aug]


pair_to_idx = {}
idx_to_pair = []
for i in range(1, N + 1):
    for j in range(i + 1, N + 1):
        pair_to_idx[(i, j)] = len(idx_to_pair)
        idx_to_pair.append((i, j))


def add_col(m, col, pair, coeff):
    m[pair_to_idx[pair]][col] = (m[pair_to_idx[pair]][col] + coeff) % P


def sigma(k):
    m = [[0] * D for _ in range(D)]
    q = Q % P
    t = T % P
    for col, (j, l) in enumerate(idx_to_pair):
        if k not in {j - 1, j, l - 1, l}:
            add_col(m, col, (j, l), 1)
        elif k == j - 1:
            add_col(m, col, (k, l), q)
            add_col(m, col, (k, j), q * q - q)
            add_col(m, col, (j, l), 1 - q)
        elif k == j and j != l - 1:
            add_col(m, col, (j + 1, l), 1)
        elif k == l - 1 and k != j:
            add_col(m, col, (j, k), q)
            add_col(m, col, (j, l), 1 - q)
            add_col(m, col, (k, l), -(q * q - q) * t)
        elif k == l:
            add_col(m, col, (j, l + 1), 1)
        elif k == j and j == l - 1:
            add_col(m, col, (j, l), SPECIAL_SIGN * t * q * q)
        else:
            raise AssertionError((k, j, l))
    return [[x % P for x in row] for row in m]


SIG = [None] + [sigma(i) for i in range(1, N)]
SIG_INV = [None] + [mat_inv(SIG[i]) for i in range(1, N)]


def parse_svg(path):
    text = path.read_text()
    words = []
    for g in re.findall(r'<g class="crossing">(.*?)</g>', text, flags=re.S):
        paths = re.findall(r'<path d="M ([0-9.]+) [0-9.]+ C .*?"', g)
        if len(paths) != 2:
            raise ValueError((path, len(paths), g[:120]))
        x0, x1 = (float(paths[0]), float(paths[1]))
        left = min(x0, x1)
        gen = round((left - 62.0) / 42.0) + 1
        sign = PARSE_SIGN * (1 if x1 < x0 else -1)
        if not (1 <= gen <= 7):
            raise ValueError((path, gen, x0, x1))
        words.append((gen, sign))
    return words


def eval_word(word):
    m = mat_eye()
    for gen, sign in word:
        g = SIG[gen] if sign > 0 else SIG_INV[gen]
        m = mat_mul(g, m) if WORD_SIDE == "left" else mat_mul(m, g)
    return m


def serialize_state(state):
    width = (P.bit_length() + 7) // 8
    return b"".join((int(x) % P).to_bytes(width, "big") for row in state for x in row)


def try_open(state):
    key = hashlib.sha256(KDF_CONTEXT + serialize_state(state)).digest()
    if hashlib.sha256(key + NONCE + CIPHERTEXT).digest()[:16] != TAG:
        return None
    stream = hashlib.shake_256(key + NONCE).digest(len(CIPHERTEXT))
    return bytes(operator.xor(a, b) for a, b in zip(CIPHERTEXT, stream))


def sparse_rref_nullspace(rows, ncols):
    pivots = {}
    for row in rows:
        row = {c: v % P for c, v in row.items() if v % P}
        while row:
            pc = min(row)
            if pc not in pivots:
                inv = pow(row[pc], -1, P)
                pivots[pc] = {c: (v * inv) % P for c, v in row.items()}
                break
            f = row[pc]
            prow = pivots[pc]
            for c, v in prow.items():
                nv = (row.get(c, 0) - f * v) % P
                if nv:
                    row[c] = nv
                elif c in row:
                    del row[c]
    pivot_cols = sorted(pivots)
    free_cols = [c for c in range(ncols) if c not in pivots]
    return pivots, pivot_cols, free_cols


def conjugator_from_standard(target, side):
    rows = []
    for a, b in zip(SIG[1:], target):
        for r in range(D):
            for c in range(D):
                row = {}
                for k in range(D):
                    if side == "left":
                        v1 = a[k][c]
                        v2 = -b[r][k]
                    else:
                        v1 = a[r][k]
                        v2 = -b[k][c]
                    if v1:
                        idx = r * D + k if side == "left" else k * D + c
                        row[idx] = (row.get(idx, 0) + v1) % P
                    if v2:
                        idx = k * D + c if side == "left" else r * D + k
                        row[idx] = (row.get(idx, 0) + v2) % P
                rows.append(row)
    pivots, pivot_cols, free_cols = sparse_rref_nullspace(rows, D * D)
    if not free_cols:
        return None
    for fc in reversed(free_cols):
        vec = [0] * (D * D)
        vec[fc] = 1
        for pc in reversed(pivot_cols):
            row = pivots[pc]
            s = 0
            for c, v in row.items():
                if c != pc:
                    s = (s + v * vec[c]) % P
            vec[pc] = (-s) % P
        m = [vec[i * D:(i + 1) * D] for i in range(D)]
        try:
            mat_inv(m)
            return m
        except ValueError:
            pass
    return None


def main():
    words_bob = [parse_svg(ROOT / "cords" / f"bob_P_{i}.svg") for i in range(1, N)]
    words_alice = [parse_svg(ROOT / "cords" / f"alice_E_{i}.svg") for i in range(1, N)]
    bm = [eval_word(w) for w in words_bob]
    em = [eval_word(w) for w in words_alice]

    conj = {}
    for who, mats in [("bob", bm), ("alice", em)]:
        for side in ["left", "right"]:
            x = conjugator_from_standard(mats, side)
            if x is not None:
                conj[(who, side)] = x

    for (bn, bs), b in list(conj.items()):
        for (an, as_), a in list(conj.items()):
            if bn == an:
                continue
            ai = mat_inv(a)
            bi = mat_inv(b)
            # Try commutator A*B*A^-1*B^-1
            state = mat_mul(mat_mul(mat_mul(a, b), ai), bi)
            pt = try_open(state)
            if pt:
                print("FOUND", pt)
                return


if __name__ == "__main__":
    main()
```

## Flag + lesson

`grey{kn0t5_BiNd_s3CreTs_w1Th0Ut_w0rdZ_0ops_1_t1nK_i_Ti3D_mY_h4Ndz_2gether...}`

The attack works because the Lawrence-Krammer representation is **faithful and linear**: conjugation in the braid group becomes matrix conjugation over a finite field, which reduces the hard-assumed Conjugacy Search Problem to a routine linear-algebra problem (Gaussian elimination on a $5488 \times 784$ sparse system over $\mathbb{F}_{10000019}$). The scalar ambiguity inherent to projective representations cancels cleanly in the commutator, so the recovered conjugators — correct only up to a scalar multiple — still yield the correct shared state. This illustrates the classical weakness of braid-group cryptography: once a faithful linear representation is known, group-theoretic hardness assumptions collapse to finite-field linear algebra.
