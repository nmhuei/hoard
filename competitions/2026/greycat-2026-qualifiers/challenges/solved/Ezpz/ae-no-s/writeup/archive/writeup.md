---
title: "ae-no-s — crypto"
date: "2026-05-30"
---

# AE no S · crypto

**Flag:** `grey{iT5_4LL_l1N3R_aLGyBeR?_a1WaY5_HaZ_B1n...}`

## Challenge

Handout: `challenge.py` (custom AES implementation) + `output.txt` (JSON with
plaintext/ciphertext pairs and an encrypted flag). Offline challenge — no
remote service.

The challenge title is the key observation spelled out: AE-no-S = AES with the
S-box (SubBytes) removed.

## Recon

`challenge.py` is a hand-rolled 10-round AES-128 in ECB mode. Reading it
carefully reveals one change from standard AES:

- **SubBytes is replaced by the identity map.** The comment at line 106 says
  it explicitly: `"AES normally applies SubBytes here. AE-no-S replaces it with
  identity."` The same substitution is applied inside the key schedule
  (`_make_schedule`): the SubWord step is also omitted (another comment at line
  83).

`output.txt` is a JSON file with three fields:

- `"zero"` — the encryption of the all-zero 16-byte block: `pt` = `000...0`,
  `ct` = 128-bit hex.
- `"basis_pairs"` — 128 entries, each a plaintext that has exactly one bit set
  (the 128 standard basis vectors over GF(2)^128), together with its
  ciphertext. The plaintexts cover all bit positions from bit 127 (MSB of byte
  0, hex `80000...0`) down to bit 0 (LSB of byte 15, hex `000...01`).
- `"flag_ct"` — the ciphertext of the flag, PKCS7-padded, as a hex string
  (48 bytes = 3 blocks).

This layout is the classic "chosen-plaintext oracle for a linear cipher": the
challenger ran the encryption oracle for us and saved the results offline.

## Vulnerability / key insight

### SubBytes is the only non-linear operation in AES

Standard AES security rests on a combination of four operations per round:

```
SubBytes     -- non-linear (8x8-bit S-box over GF(2^8))
ShiftRows    -- linear permutation of state bytes
MixColumns   -- linear map over GF(2^8) applied column-wise
AddRoundKey  -- XOR with round key (linear / affine shift)
```

ShiftRows, MixColumns, and AddRoundKey are all **linear** over GF(2). The
**only** source of non-linearity is SubBytes. Remove it and the entire cipher
collapses to an **affine map** over the vector space GF(2)^128.

### The cipher becomes E(p) = L * p XOR k

Without SubBytes (and without SubWord in the key schedule), every operation
in every round is GF(2)-linear or a constant-XOR. Let the 128-bit state be
treated as a vector in GF(2)^128. Then:

```
E(p) = L * p  XOR  k
```

where:
- `L` is a fixed 128x128 matrix over GF(2) (determined by the unknown key),
- `k` is a fixed 128-bit constant (the affine/translation part),
- `*` denotes matrix-vector multiplication over GF(2) (i.e., the output bit
  at row i is the XOR / dot-product of row i of L with p).

The key insight for recovery: **k = E(0)**. When p = 0 (all-zero input), the
linear term L*0 = 0, so E(0) = k. The `"zero"` pair gives us k directly.

The columns of L can be read off from the basis pairs:

```
L * e_j = E(e_j) XOR k   (linearity: L*(e_j) XOR k = E(e_j)  =>  L*e_j = E(e_j) XOR k)
```

where e_j is the unit vector with a 1 in position j. With 128 basis pairs we
recover all 128 columns of L without ever knowing the secret key.

### Decryption = GF(2) matrix inverse

Once L and k are known, decryption is:

```
p = L^{-1} * (c XOR k)
```

Because all operations are over GF(2), inverting L is a standard **Gaussian
elimination over GF(2)** (a.k.a. binary row-reduction). If L is non-singular
(it must be, since the cipher is a bijection), this yields L^{-1} uniquely.

L is guaranteed non-singular for any valid AES key schedule — even this broken
one — because encryption must be invertible (otherwise decryption would be
impossible).

### The key schedule does not matter

Note that we never needed to know the secret key at all. The affine parameters
L and k were extracted entirely from the provided plaintext/ciphertext pairs.
This is why the challenge output was structured the way it was: it is exactly
the data needed to characterise the affine map, no more, no less.

## Exploitation

### Step 1 — Parse the output and recover k

```python
import json
DATA = json.load(open("handout/output.txt"))

def h2i(s):
    return int(s, 16)   # big-endian 128-bit integer

k = h2i(DATA["zero"]["ct"])
assert h2i(DATA["zero"]["pt"]) == 0
```

### Step 2 — Build the columns of L

Each basis-pair has exactly one bit set in the plaintext. The bit index j
(0 = MSB = bit 127 in the "big-endian integer" convention, or equivalently
j = bit_length - 1 when reading the integer directly) maps to column j of L:

```python
columns = [None] * 128
for pair in DATA["basis_pairs"]:
    p = h2i(pair["pt"])
    assert p != 0 and (p & (p - 1)) == 0   # single bit
    j = p.bit_length() - 1
    columns[j] = h2i(pair["ct"]) ^ k
```

Forward verification: `E(e_j) = columns[j] XOR k` must match the given ct for
every pair — confirmed for all 128 entries.

### Step 3 — Convert columns to rows for Gaussian elimination

The columns of L give L*e_j. To do matrix-vector multiply for arbitrary inputs
(and to set up Gaussian elimination) we need the **rows** of L. Row i of L is
formed by collecting bit i from every column:

```python
rows = [0] * 128
for j in range(128):
    cj = columns[j]
    for i in range(128):
        if (cj >> i) & 1:
            rows[i] |= (1 << j)
```

Row i as a 128-bit integer: bit j is set iff element (i, j) of L equals 1.

### Step 4 — Invert L by augmented GF(2) Gaussian elimination

Build the augmented system [L | I] where L is encoded as `rows` and I as the
identity (row i = 1 << i). Reduce to [I | L^{-1}]:

```python
left  = rows[:]
right = [1 << i for i in range(128)]

for col in range(128):
    # find pivot
    piv = next(r for r in range(col, 128) if (left[r] >> col) & 1)
    left[col], left[piv] = left[piv], left[col]
    right[col], right[piv] = right[piv], right[col]
    # eliminate all other rows
    for r in range(128):
        if r != col and ((left[r] >> col) & 1):
            left[r] ^= left[col]
            right[r] ^= right[col]

inv_rows = right
```

Self-check: for every j, `L^{-1} * (L * e_j)` must equal e_j. All 128
checks pass.

### Step 5 — Decrypt the flag blocks

The flag ciphertext is 48 bytes (3 PKCS7-padded AES blocks). Each 16-byte
block is decrypted independently (ECB mode):

```python
def apply_rows(rws, p):
    """Matrix-vector multiply over GF(2): result bit i = parity(rws[i] & p)."""
    out = 0
    for i in range(128):
        if bin(rws[i] & p).count("1") & 1:
            out |= (1 << i)
    return out

flag_ct = bytes.fromhex(DATA["flag_ct"])
pt = b""
for off in range(0, len(flag_ct), 16):
    c = int.from_bytes(flag_ct[off:off+16], "big")
    p_int = apply_rows(inv_rows, c ^ k)
    pt += p_int.to_bytes(16, "big")

# strip PKCS7
padlen = pt[-1]
flag = pt[:-padlen]
print(flag.decode())   # -> grey{iT5_4LL_l1N3R_aLGyBeR?_a1WaY5_HaZ_B1n...}
```

### Complete solver

```python
#!/usr/bin/env python3
"""
AE no S  -- SubBytes replaced by identity => whole AES becomes an affine map
over GF(2)^128:   E(p) = L*p XOR k ,  k = E(0).
We have k (the 'zero' pair) and the 128 columns L*e_i = E(e_i) XOR k
(the basis_pairs). Build L, invert over GF(2), recover each flag block:
    p = L^{-1} * (ct XOR k).

Bit convention: treat each 16-byte block as a big-endian 128-bit integer.
Bit index b (0..127) corresponds to value 1<<b. pt "80000...0" sets the MSB
of byte 0 -> integer 1<<127 -> bit index 127 = unit vector e_127.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(HERE, "..", "handout", "output.txt")))

def h2i(s):
    return int(s, 16)  # 128-bit big-endian integer

k = h2i(DATA["zero"]["ct"])

# Sanity: pt of zero is all-zero
assert h2i(DATA["zero"]["pt"]) == 0

# Build L as 128 column vectors. Column j (j = bit index of the set input bit)
# equals E(e_j) XOR k, stored as a 128-bit integer (its bits are output coords).
# We need L*p; represent L by rows for matrix*vector, but easier: keep columns
# and compute matrix*vector as XOR of columns where input bit set. For inversion
# we need a proper representation -> build augmented [L | I] over GF(2] as rows.

# columns[j] = output vector (int) for input unit e_j
columns = [None] * 128
for pair in DATA["basis_pairs"]:
    p = h2i(pair["pt"])
    # which single bit is set?
    assert p != 0 and (p & (p - 1)) == 0, "pt not a single bit"
    j = p.bit_length() - 1
    columns[j] = h2i(pair["ct"]) ^ k
assert all(c is not None for c in columns), "missing basis pairs"

# Verify forward map reproduces every given basis pair: E(e_j) = columns[j] ^ k
for pair in DATA["basis_pairs"]:
    p = h2i(pair["pt"])
    j = p.bit_length() - 1
    assert (columns[j] ^ k) == h2i(pair["ct"])
print("[+] all 128 basis pairs reproduced by L,k  (forward check OK)")

def matvec(cols, p):
    """L * p  where p is a 128-bit int (input vector). Sum (XOR) columns j set in p."""
    out = 0
    for j in range(128):
        if (p >> j) & 1:
            out ^= cols[j]
    return out

# ---- Invert L over GF(2). Represent each ROW of L as a 128-bit int.
# row i bit j = columns[j] bit i.
rows = [0] * 128
for j in range(128):
    cj = columns[j]
    for i in range(128):
        if (cj >> i) & 1:
            rows[i] |= (1 << j)

# Gaussian elimination on [rows | identity]
# augmented: left = rows[i], right = inv-row accumulator
left = rows[:]
right = [1 << i for i in range(128)]

for col in range(128):
    # find pivot row at >= col with bit col set in left
    piv = None
    for r in range(col, 128):
        if (left[r] >> col) & 1:
            piv = r
            break
    assert piv is not None, f"L singular at col {col}"
    left[col], left[piv] = left[piv], left[col]
    right[col], right[piv] = right[piv], right[col]
    for r in range(128):
        if r != col and ((left[r] >> col) & 1):
            left[r] ^= left[col]
            right[r] ^= right[col]

# Now left == identity, right is row-representation of L^{-1}.
# Build inverse as columns too for matvec. right[i] is row i of inverse.
inv_rows = right
# self-check: L^{-1} * L = I  (apply matvec via rows)
def apply_rows(rws, p):
    """(matrix with given rows) * p ; result bit i = parity(rws[i] & p)."""
    out = 0
    for i in range(128):
        if bin(rws[i] & p).count("1") & 1:
            out |= (1 << i)
    return out

# verify inverse: for each unit e_j, L^{-1}(L e_j) == e_j  -> L e_j = columns[j]
for j in range(128):
    rec = apply_rows(inv_rows, columns[j])
    assert rec == (1 << j), f"inverse check failed at {j}"
print("[+] GF(2) inverse verified (L^-1 L = I)")

# ---- Decrypt flag ciphertext, block by block (ECB-style, each block affine).
flag_ct = bytes.fromhex(DATA["flag_ct"])
assert len(flag_ct) % 16 == 0
pt = b""
for off in range(0, len(flag_ct), 16):
    c = int.from_bytes(flag_ct[off:off+16], "big")
    p_int = apply_rows(inv_rows, c ^ k)
    pt += p_int.to_bytes(16, "big")

print("[+] raw plaintext:", pt)

# strip PKCS7
padlen = pt[-1]
if 1 <= padlen <= 16 and pt[-padlen:] == bytes([padlen]) * padlen:
    flag = pt[:-padlen]
else:
    flag = pt
print("[+] FLAG:", flag.decode(errors="replace"))
assert flag.startswith(b"grey{"), "does not start with grey{"
print("[+] starts with grey{  -- VERIFIED")
```

## Flag & lesson

```
grey{iT5_4LL_l1N3R_aLGyBeR?_a1WaY5_HaZ_B1n...}
```

The flag reads "It's all linear algebra? Always has been..." — a perfect
summary of the attack.

**Why it worked:**

AES is a substitution-permutation network. The S-box (SubBytes) is
deliberately the only non-linear step; every other operation (ShiftRows,
MixColumns, AddRoundKey) is linear or affine over GF(2). Without the S-box,
the entire 10-round cipher is just one 128x128 matrix multiplication over GF(2)
followed by a XOR with a constant — and that is trivially invertible given a
modest number of chosen-plaintext pairs.

**Key takeaways:**

1. **SubBytes is the heart of AES security.** The S-box is the only non-linear
   component. Any modification that removes or weakens it (including replacing it
   with the identity) immediately destroys the cipher's security, reducing it to
   a linear algebra problem.

2. **Linear cipher + chosen-plaintext basis = complete key recovery without the
   key.** If E(p) = L*p XOR k and you can query the cipher on the all-zero
   block (to get k) plus all 128 unit vectors (to get the columns of L), you
   have fully characterised the map — the secret key is irrelevant.

3. **GF(2) Gaussian elimination inverts any non-singular binary matrix in
   O(n^3) time.** For n = 128 this is trivial. The same technique appears
   whenever a cipher, hash, or encoding is linear over GF(2) (LFSR-based
   schemes, linear feedback functions, etc.).

4. **When auditing a modified cipher, check each round operation for
   linearity.** If every operation is linear/affine over the same field, the
   composition is also linear/affine — and the whole construction collapses.
   The challenge makes this point sharply by documenting the change as a code
   comment and encoding the lesson directly in the flag text.
