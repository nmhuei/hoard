import json
import time

p = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
Gx = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
Gy = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8

E = EllipticCurve(GF(p), [0, 7])
G = E(Gx, Gy)

with open("/home/light/Workspace/CTF/CTF_Da_Nang_2026/Crypto/Crypto_Challenge_10/challenge/signatures.json") as f:
    data = json.load(f)

Qx = int(data["pubkey"]["x"], 16)
Qy = int(data["pubkey"]["y"], 16)
Q = E(Qx, Qy)

sigs = data["signatures"]
print(f"Loaded {len(sigs)} signatures.")

def solve_hnp(m, b):
    print(f"\n--- Testing m={m}, b={b} (2^{256-b} bound) ---")
    B = 2^(256 - b)
    Delta = B // 2
    
    # We use m signatures: sigs[0] .. sigs[m-1]
    alpha = []
    beta = []
    for i in range(m):
        r_i = int(sigs[i]["r"], 16)
        s_i = int(sigs[i]["s"], 16)
        z_i = int(sigs[i]["z"], 16)
        r_inv = inverse_mod(r_i, n)
        alpha.append((r_inv * s_i) % n)
        beta.append((-r_inv * z_i) % n)
    
    # c_i = alpha_i^-1 * alpha_0 mod n
    # h_i = alpha_i^-1 * (beta_0 - beta_i) mod n
    # C_i = (h_i - Delta + c_i * Delta) mod n
    c = []
    C = []
    for i in range(1, m):
        a_i_inv = inverse_mod(alpha[i], n)
        c_i = (a_i_inv * alpha[0]) % n
        h_i = (a_i_inv * (beta[0] - beta[i])) % n
        C_i = (h_i - Delta + c_i * Delta) % n
        c.append(c_i)
        C.append(C_i)
    
    dim = m + 1
    # Construct matrix M of size dim x dim
    # Rows:
    # 0 .. m-2: n on diagonal
    # m-1: [c_1, c_2, ..., c_{m-1}, 1, 0]
    # m:   [C_1, C_2, ..., C_{m-1}, 0, Delta]
    M = Matrix(ZZ, dim, dim)
    for i in range(m - 1):
        M[i, i] = n
    for i in range(m - 1):
        M[m - 1, i] = c[i]
    M[m - 1, m - 1] = 1
    
    for i in range(m - 1):
        M[m, i] = C[i]
    M[m, dim - 1] = Delta
    
    print(f"Matrix size: {dim}x{dim}. Running LLL...")
    t0 = time.time()
    L = M.LLL()
    t1 = time.time()
    print(f"LLL completed in {t1 - t0:.2f}s.")
    
    # In the reduced basis, we look for vectors whose last entry is +/- Delta
    for row in L:
        last_val = row[dim - 1]
        if abs(last_val) == Delta:
            sign = 1 if last_val == Delta else -1
            # row = sign * (y_1*v_1 + ... - eps_0*v_m - v_{m+1})
            # last column is sign * (-Delta) = -last_val
            # Wait, let's check sign:
            # If last entry is -Delta: factor on v_{m+1} was +1.
            # If last entry is +Delta: factor on v_{m+1} was -1.
            factor = -1 if last_val == Delta else 1
            # Then row[m-1] = factor * (-eps_0) = -factor * eps_0
            # eps_0 = -factor * row[m-1]
            eps_0 = -factor * row[m - 1]
            k_0 = (Delta + eps_0) % n
            # d = alpha_0 * k_0 + beta_0 mod n
            d_cand = (alpha[0] * k_0 + beta[0]) % n
            if d_cand * G == Q:
                print(f"[+] FOUND PRIVATE KEY d = {hex(d_cand)}")
                return d_cand
            # Also try opposite sign
            eps_0_neg = factor * row[m - 1]
            k_0_neg = (Delta + eps_0_neg) % n
            d_cand2 = (alpha[0] * k_0_neg + beta[0]) % n
            if d_cand2 * G == Q:
                print(f"[+] FOUND PRIVATE KEY d = {hex(d_cand2)}")
                return d_cand2
                
    # Also check if eps_0 is found directly without +/- Delta at the end
    print("Checking all rows for candidate d...")
    for row in L:
        for val in [row[m - 1], -row[m - 1]]:
            for eps in [val, val - Delta, val + Delta]:
                k_0 = (Delta + eps) % n
                if k_0 > 0:
                    d_cand = (alpha[0] * k_0 + beta[0]) % n
                    if d_cand * G == Q:
                        print(f"[+] FOUND PRIVATE KEY d = {hex(d_cand)}")
                        return d_cand
    print("Not found with this parameter set.")
    return None

for m in [55, 60, 65, 70]:
    res = solve_hnp(m, 5)
    if res:
        break
