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

Reads the oracle dump output.txt bundled alongside this script.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(HERE, "output.txt")))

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
