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

m = 70
sigs = []
for i in range(m):
    k = ZZ.random_element(1, B)
    R = k * G
    r = ZZ(R[0]) % n
    z = ZZ.random_element(1, n)
    s = (inverse_mod(k, n) * (z + r * d_true)) % n
    sigs.append((r, s, z))

print(f"Synthetic test: m={m}, b={b} (5 bits MSB).")

# We eliminate d using sig 0:
# d = t_0^-1 (k_0 - u_0) mod n
# k_i - T_i k_0 = U_i mod n
# k_i - Delta - T_i (k_0 - Delta) = U_i - Delta + T_i Delta mod n
# eps_i - T_i eps_0 = C_i mod n
# C_i - eps_i + T_i eps_0 = lambda_i * n
# Vector: (C_1, C_2, ..., C_{m-1}) is close to lambda_i * n + T_i * (-eps_0)

r0, s0, z0 = sigs[0]
s0_inv = inverse_mod(s0, n)
t0 = (s0_inv * r0) % n
u0 = (s0_inv * z0) % n
t0_inv = inverse_mod(t0, n)

T = []
U = []
C = []
for i in range(1, m):
    ri, si, zi = sigs[i]
    si_inv = inverse_mod(si, n)
    ti = (si_inv * ri) % n
    ui = (si_inv * zi) % n
    
    Ti = (ti * t0_inv) % n
    Ui = (ui - Ti * u0) % n
    Ci = (Ui - Delta + Ti * Delta) % n
    T.append(Ti)
    U.append(Ui)
    C.append(Ci)

# Lattice in dimension m-1:
# Basis:
# Row 0: [T_1, T_2, ..., T_{m-1}]
# Row 1: [n, 0, ..., 0]
# ...
# Row m-1: [0, 0, ..., n]
# Wait, this is m generators in dimension m-1.
# We can form a square matrix of size (m-1) x (m-1) or m x (m-1).
# Or Hermite Normal Form to get a basis of size (m-1) x (m-1)!

mat_rows = [T] + [[n if j == i else 0 for j in range(m-1)] for i in range(m-1)]
M_full = Matrix(ZZ, mat_rows)
# Get a square basis using HNF or LLL
M = M_full.LLL()
# Remove zero rows
rows = [r for r in M.rows() if not r.is_zero()]
M_basis = Matrix(ZZ, rows)
print(f"Lattice basis shape: {M_basis.nrows()}x{M_basis.ncols()}")

# Target vector
target = vector(QQ, C)

# Babai nearest plane
print("Running Babai Nearest Plane...")
G_mat, _ = M_basis.gram_schmidt()
t_vec = vector(QQ, target)
v_close = vector(QQ, [0]*(m-1))
for i in reversed(range(M_basis.nrows())):
    c = (t_vec * G_mat[i]) / (G_mat[i] * G_mat[i])
    c = round(c)
    t_vec -= c * M_basis[i]
    v_close += c * M_basis[i]

diff = target - v_close
print(f"Max abs diff: {max([abs(x) for x in diff])}")
print(f"Delta: {Delta}")
print(f"Ratio: {float(max([abs(x) for x in diff])) / float(Delta):.2f}")

# Can we recover eps_0 and k_0?
# diff_i = eps_i - T_i eps_0 mod n
# In fact, if diff is small, diff_i = eps_i - T_i eps_0
