import time
import random

p = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
Gx = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
Gy = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8

E = EllipticCurve(GF(p), [0, 7])
G = E(Gx, Gy)

# Known secret key
d_true = ZZ.random_element(1, n)
Q_true = d_true * G

b = 5  # 5 MSB bits zero
B = 2^(256 - b)
Delta = B // 2

m = 75
sigs = []
for i in range(m):
    k = ZZ.random_element(1, B) # 0 < k < 2^251
    R = k * G
    r = ZZ(R[0]) % n
    z = ZZ.random_element(1, n)
    s = (inverse_mod(k, n) * (z + r * d_true)) % n
    sigs.append((r, s, z))

print(f"Generated {m} synthetic signatures with {b}-bit MSB bias.")

# Now test Babai CVP vs Kannan embedding
# Approach: Kannan embedding with d directly
# Matrix formulation:
# We have: k_i = (s_i^-1 * r_i) * d + (s_i^-1 * z_i) mod n
# k_i = t_i * d + u_i mod n
# k_i - t_i * d = u_i mod n
# Let k_i = Delta + eps_i, |eps_i| <= Delta
# eps_i - t_i * d = u_i - Delta mod n
# Let c_i = (u_i - Delta) mod n
# eps_i - t_i * d - c_i = y_i * n
# So: y_i * n + t_i * d - eps_i = -c_i

# Kannan Embedding Matrix:
# Rows:
# 0 .. m-1:  n * e_i
# m:         [t_0, t_1, ..., t_{m-1}, Delta/n, 0]
# m+1:       [-c_0, -c_1, ..., -c_{m-1}, 0, Delta]

t = []
u = []
c = []
for r, s, z in sigs:
    s_inv = inverse_mod(s, n)
    ti = (s_inv * r) % n
    ui = (s_inv * z) % n
    ci = (ui - Delta) % n
    t.append(ti)
    u.append(ui)
    c.append(ci)

dim = m + 2
M = Matrix(ZZ, dim, dim)
for i in range(m):
    M[i, i] = n
for i in range(m):
    M[m, i] = t[i]
M[m, m] = 1 # scaling for d
for i in range(m):
    M[m + 1, i] = -c[i]
M[m + 1, m + 1] = Delta

print("Running LLL on Kannan embedding matrix...")
t0 = time.time()
L = M.LLL()
print(f"LLL done in {time.time() - t0:.2f}s")

found = False
for row in L:
    # check row
    if abs(row[m + 1]) == Delta:
        print(f"Candidate vector found! Last entry = {row[m+1]}")
        # row = +/- (y_0, ..., y_{m-1}, d, 1) * M
        factor = 1 if row[m + 1] == Delta else -1
        d_cand = (factor * row[m]) % n
        if d_cand * G == Q_true:
            print(f"[SUCCESS] Recovered d_true = {hex(d_cand)}")
            found = True
            break
if not found:
    print("[FAIL] Not found with simple LLL. Checking rows for d directly...")
    for row in L:
        for val in [row[m], -row[m]]:
            if val % n == d_true:
                print(f"[SUCCESS] d found in column m: {hex(val % n)}")
                found = True
                break
        if found:
            break
if not found:
    print("[FAIL] d not in reduced basis.")
