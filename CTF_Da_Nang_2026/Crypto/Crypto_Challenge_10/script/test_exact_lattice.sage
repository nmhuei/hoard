import time

p = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
Gx = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
Gy = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8

E = EllipticCurve(GF(p), [0, 7])
G = E(Gx, Gy)

d_true = ZZ.random_element(1, n)
Q_true = d_true * G

b = 5
B = 2^(256 - b)
Delta = B // 2

# Generate synthetic signatures
m = 70
sigs = []
for i in range(m):
    k = ZZ.random_element(1, B)
    R = k * G
    r = ZZ(R[0]) % n
    z = ZZ.random_element(1, n)
    s = (inverse_mod(k, n) * (z + r * d_true)) % n
    sigs.append((r, s, z))

print(f"Synthetic test: m={m}, b={b}")

# Equation: k_i - T_i * k_0 = U_i mod n
# k_i = Delta + x_i, k_0 = Delta + x_0
# x_i - T_i * x_0 - lambda_i * n = U_i + T_i * Delta - Delta mod n
# Let C_i = (U_i + T_i * Delta - Delta) % n
# Then: lambda_i * n + T_i * x_0 + C_i = x_i
# Vector: (lambda_1, ..., lambda_{m-1}, x_0, 1) * M = (x_1, ..., x_{m-1}, x_0, Delta)
# Matrix M of size (m+1) x (m+1):
# Rows:
# 0 .. m-2:  n * e_i
# m-1:       [T_1, T_2, ..., T_{m-1}, 1, 0]
# m:         [C_1, C_2, ..., C_{m-1}, 0, Delta]

r0, s0, z0 = sigs[0]
s0_inv = inverse_mod(s0, n)
t0 = (s0_inv * r0) % n
u0 = (s0_inv * z0) % n
t0_inv = inverse_mod(t0, n)

T = []
C = []
for i in range(1, m):
    ri, si, zi = sigs[i]
    si_inv = inverse_mod(si, n)
    ti = (si_inv * ri) % n
    ui = (si_inv * zi) % n
    Ti = (ti * t0_inv) % n
    Ui = (ui - Ti * u0) % n
    Ci = (Ui + Ti * Delta - Delta) % n
    T.append(Ti)
    C.append(Ci)

dim = m + 1
M = Matrix(ZZ, dim, dim)
for i in range(m - 1):
    M[i, i] = n
for i in range(m - 1):
    M[m - 1, i] = T[i]
M[m - 1, m - 1] = 1

for i in range(m - 1):
    M[m, i] = C[i]
M[m, m] = Delta

print("Running BKZ on M...")
t0 = time.time()
L = M.BKZ(block_size=20)
print(f"BKZ done in {time.time() - t0:.2f}s")

found = False
for row in L:
    # check row
    if abs(row[m]) == Delta:
        factor = 1 if row[m] == Delta else -1
        x0 = factor * row[m - 1]
        k0 = (Delta + x0) % n
        d_cand = (t0_inv * (k0 - u0)) % n
        if d_cand * G == Q_true:
            print(f"[SUCCESS] Recovered d_true = {hex(d_cand)}")
            found = True
            break
if not found:
    print("Checking all rows...")
    for row in L:
        for x0 in [row[m-1], -row[m-1]]:
            k0 = (Delta + x0) % n
            d_cand = (t0_inv * (k0 - u0)) % n
            if d_cand * G == Q_true:
                print(f"[SUCCESS] Recovered d_true = {hex(d_cand)}")
                found = True
                break
        if found:
            break
if not found:
    print("[FAIL] Not found.")
