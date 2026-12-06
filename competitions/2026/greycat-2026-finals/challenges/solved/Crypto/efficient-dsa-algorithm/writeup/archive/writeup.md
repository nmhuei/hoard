# Efficient DSA Algorithm — Crypto (424 pts)

**Flag:** `grey{LFSR_i5_n0t_4_C5PRNG_at_aL1!!!}`

## Challenge

> I designed a parallelizable DSA scheme with a very good ephemeral key generation scheme, and now everyone will be able to securely sign messages with it! What could possibly go wrong?

Handout: `dist-efficient_dsa_algorithm.zip` containing `efficient_dsa.sage`, `secret.py` (server-only), and `output.txt`.

## Recon

**`efficient_dsa.sage`** implements a secp256k1 DSA variant.  Key observations from a source read:

- The curve and group order are the standard secp256k1 parameters ($P$, $N$, $G$).
- A private scalar $d$ signs the fixed message `b'give me the flag'`.
- The ephemeral nonce $k$ is **not** drawn from a CSPRNG.  Instead it comes from a 32-bit **Linear Feedback Shift Register (LFSR)**:

  ```python
  class LFSR:
      def bit(self):
          out = self.state & 1
          feedback = (self.state & self.mask).bit_count() & 1
          self.state = (self.state >> 1) | (feedback << 31)
          return out
  ```

  `k` is the next 256 LFSR output bits interpreted as a big-endian integer, taken mod $N$.

- `output.txt` leaks:
  - 96 bits of LFSR output (`lfsr_output`) produced *before* $k$ is drawn.
  - The DSA signature $(r, s)$.
  - The signer's public key $(Q_x, Q_y)$.
  - A ciphertext encrypted as `flag XOR cyclic(SHA256(d))`.

The 96-bit prefix followed by the 256-bit nonce means the solver who recovers the LFSR's feedback mask from the prefix can predict $k$, and from $k$ extract $d$.

## Vulnerability / key insight

### Why LFSR output is not a CSPRNG

An LFSR of width $w$ produces a **linear** bit sequence over $\mathrm{GF}(2)$.  Concretely, for this right-shift register with a full-word feedback mask $m$:

$$b_{t+32} = \bigoplus_{j=0}^{31} (m_j \wedge b_{t+j}) \pmod{2}$$

where $b_t$ is the output bit at step $t$ and $m_j$ is the $j$-th bit of the mask.

Any consecutive 33 bits of output supply one linear equation over $\mathrm{GF}(2)$ in the 32 unknown mask bits.  With 96 leaked bits we have **64 independent equations** — well over the 32 needed — so Gaussian elimination over $\mathrm{GF}(2)$ recovers the mask uniquely.

Once the mask is known the recurrence is completely deterministic: extend the bit-stream forward by 256 bits to recover $k$.

### DSA private-key recovery from a known nonce

Standard ECDSA/DSA signing:

$$s \equiv k^{-1}(z + r \cdot d) \pmod{N}$$

with $z = H(\text{message}) \bmod N$, $r = (k \cdot G)_x \bmod N$.

Rearranging to isolate $d$:

$$d \equiv \frac{s \cdot k - z}{r} \pmod{N}$$

This is a closed-form single-equation solve — no lattice, no baby-step giant-step needed — because $k$ is fully recovered.

### Flag decryption

The ciphertext is `flag XOR cyclic(SHA256(d.to_bytes(32,'big')))`.  Once $d$ is known, one XOR pass recovers the flag.

## Exploitation

### Step 1 — parse `output.txt`

Read all fields: `lfsr_output` (string of 96 `'0'`/`'1'`), $(r, s)$, public key, ciphertext.

### Step 2 — recover the LFSR mask via GF(2) Gaussian elimination

For each time $t \in [0, 63]$ build a 33-bit packed row:

$$\text{row}_t = \sum_{j=0}^{31} b_{t+j} \cdot 2^j \;\big|\; b_{t+32} \cdot 2^{32}$$

The lower 32 bits are the coefficient vector; bit 32 is the RHS.  Perform column-pivoted elimination; the unique solution gives the 32-bit mask.

Recovered mask: `0x80000057`.

### Step 3 — extend the stream and reconstruct $k$

Apply the recurrence forward:

```
for each new position pos (starting at 96):
    feedback = XOR over j where mask[j]=1 of bit[pos - 32 + j]
    append feedback
```

Collect bits $[96, 352)$ and interpret as a 256-bit big-endian integer, take mod $N$:

$$k = 0x524af81e0eb9b42e489386d6643d8f685ff2ff0d17888b2557e17353c1492e5a$$

Self-check: verify $(k \cdot G)_x \equiv r \pmod{N}$.

### Step 4 — recover private key

$$d = (s \cdot k - z) \cdot r^{-1} \bmod N$$

$$d = 0x7f54119a6b1664417b4c0c72d0336ce7b99eb24f7c1e99e2c68c8b66b09a7329$$

Self-check: verify $d \cdot G = Q$.

### Step 5 — decrypt the flag

```python
key = sha256(d.to_bytes(32, 'big')).digest()
flag = bytes(a ^ b for a, b in zip(ciphertext, cycle(key)))
```

### Final solve script

```python
#!/usr/bin/env python3
from __future__ import annotations

import ast
import os
from hashlib import sha256
from itertools import cycle
from pathlib import Path


P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
GX = 55066263022277343669578718895168534326250603453777594175500187360389116729240
GY = 32670510020758816978083085130507043184471273380659243275938904335757337482424


def inv_mod(x: int, mod: int) -> int:
    return pow(x % mod, -1, mod)


def point_add(p1, p2):
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2 and (y1 + y2) % P == 0:
        return None
    if p1 == p2:
        lam = (3 * x1 * x1) * inv_mod(2 * y1, P) % P
    else:
        lam = (y2 - y1) * inv_mod(x2 - x1, P) % P
    x3 = (lam * lam - x1 - x2) % P
    y3 = (lam * (x1 - x3) - y1) % P
    return x3, y3


def point_mul(k, point=(GX, GY)):
    acc = None
    cur = point
    while k:
        if k & 1:
            acc = point_add(acc, cur)
        cur = point_add(cur, cur)
        k >>= 1
    return acc


def parse_output(path):
    values = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        key, raw = line.split(" = ", 1)
        if raw.startswith("0x"):
            values[key] = int(raw, 16)
        else:
            values[key] = ast.literal_eval(raw)
    return values


def recover_mask(bits):
    rows = []
    for t in range(len(bits) - 32):
        coeff = 0
        for j in range(32):
            coeff |= bits[t + j] << j
        rows.append(coeff | (bits[t + 32] << 32))

    pivot_for_col = {}
    row = 0
    for col in range(32):
        pivot = next((i for i in range(row, len(rows)) if (rows[i] >> col) & 1), None)
        if pivot is None:
            continue
        rows[row], rows[pivot] = rows[pivot], rows[row]
        for i in range(len(rows)):
            if i != row and ((rows[i] >> col) & 1):
                rows[i] ^= rows[row]
        pivot_for_col[col] = row
        row += 1

    mask = 0
    for col, pivot in pivot_for_col.items():
        mask |= ((rows[pivot] >> 32) & 1) << col
    return mask


def extend_lfsr(bits, mask, total):
    out = bits[:]
    while len(out) < total:
        t = len(out) - 32
        feedback = 0
        for j in range(32):
            feedback ^= ((mask >> j) & 1) & out[t + j]
        out.append(feedback)
    return out


def main():
    challenge_dir = Path(__file__).resolve().parents[2]
    output_path = challenge_dir / "handout" / "dist-efficient_dsa_algorithm" / "output.txt"
    data = parse_output(output_path)

    leak = [int(c) for c in data["lfsr_output"]]
    mask = recover_mask(leak)
    stream = extend_lfsr(leak, mask, 96 + 256)
    k = int("".join(map(str, stream[96 : 96 + 256])), 2) % N

    message = data["message"]
    z = int.from_bytes(sha256(message).digest(), "big") % N
    r = int(data["r"])
    s = int(data["s"])
    d = ((s * k - z) * inv_mod(r, N)) % N

    # Self-checks
    assert point_mul(k)[0] % N == r, "nonce check failed"
    assert point_mul(d) == (int(data["public_key_x"]), int(data["public_key_y"])), "pubkey check failed"

    ciphertext = bytes.fromhex(str(data["ciphertext"]))
    key = sha256(d.to_bytes(32, "big")).digest()
    flag = bytes(a ^ b for a, b in zip(ciphertext, cycle(key)))
    print(flag.decode("ascii"))


if __name__ == "__main__":
    main()
```

## Flag + lesson

`grey{LFSR_i5_n0t_4_C5PRNG_at_aL1!!!}`

An LFSR produces a **linear** bit stream over $\mathrm{GF}(2)$: any window of $w$ consecutive bits determines all past and future bits once the $w$-bit feedback mask is recovered via Gaussian elimination.  Using an LFSR (or any other LCG/linear generator) as the source of DSA/ECDSA ephemeral nonces is fatal: the nonce is fully predictable from a small number of leaked output bits, and a known nonce directly exposes the private key via one modular-arithmetic equation.  The fix is to use a cryptographically secure PRF/PRG (HKDF, ChaCha20, AES-CTR) seeded from a hardware entropy source.
