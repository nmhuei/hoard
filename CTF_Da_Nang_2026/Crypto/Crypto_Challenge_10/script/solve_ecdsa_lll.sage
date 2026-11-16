import json
import time
import sys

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

raw_sigs = data["signatures"]
print(f"Total signatures available: {len(raw_sigs)}")

msgs = [int(s["z"], 16) for s in raw_sigs]
sigs = [(int(s["r"], 16), int(s["s"], 16)) for s in raw_sigs]

def attack(m, b_param, run_bkz=False, block_size=20):
    print(f"\n[+] Testing m={m}, b_param={b_param}, BKZ={run_bkz} (bs={block_size})")
    cur_msgs = msgs[:m]
    cur_sigs = sigs[:m]
    
    msgn, rn, sn = cur_msgs[-1], cur_sigs[-1][0], cur_sigs[-1][1]
    sn_inv = inverse_mod(sn, n)
    rnsn_inv = (rn * sn_inv) % n
    mnsn_inv = (msgn * sn_inv) % n
    
    # We build an integer matrix by multiplying the fractional matrix by n:
    # matrix[i][i] = n^2
    # matrix[m-1][i] = (r_i * s_i^-1 - r_n * s_n^-1 mod n) * n
    # matrix[m][i]   = (m_i * s_i^-1 - m_n * s_n^-1 mod n) * n
    # matrix[m-1][m-1] = 2^b_param
    # matrix[m-1][m]   = 0
    # matrix[m][m-1]   = 0
    # matrix[m][m]     = 2^b_param * n
    # Or work directly over QQ in Sage:
    
    dim = m + 1
    M = Matrix(QQ, dim, dim)
    
    r1 = []
    r2 = []
    for i in range(m - 1):
        M[i, i] = n
        si_inv = inverse_mod(cur_sigs[i][1], n)
        t_i = (cur_sigs[i][0] * si_inv - rnsn_inv) % n
        u_i = (cur_msgs[i] * si_inv - mnsn_inv) % n
        r1.append(t_i)
        r2.append(u_i)
        
    r1.append(QQ(2^b_param) / QQ(n))
    r1.append(0)
    r2.append(0)
    r2.append(2^b_param)
    
    for j in range(dim):
        M[m - 1, j] = r1[j]
        M[m, j] = r2[j]
        
    # Scale to integer matrix:
    # Notice column m-1 has denominator n. We can multiply column m-1 by n:
    # Or just multiply row m-1 by n? No, column scaling changes metric.
    # To keep integer matrix, multiply entire matrix by n:
    M_int = Matrix(ZZ, dim, dim)
    for r in range(dim):
        for c in range(dim):
            M_int[r, c] = ZZ(M[r, c] * n)
            
    print(f"Matrix dimension: {dim}x{dim}. Running reduction...")
    t0 = time.time()
    if run_bkz:
        L = M_int.BKZ(block_size=block_size)
    else:
        L = M_int.LLL()
    t1 = time.time()
    print(f"Reduction finished in {t1 - t0:.2f}s")
    
    # Check rows for potential private key
    # Remember: row entries were scaled by n!
    # So potential_nonce_diff = row[0] / n
    msg0, (r0, s0) = cur_msgs[0], cur_sigs[0]
    
    for row in L:
        for val in [row[0], -row[0]]:
            if val % n != 0:
                continue
            diff = val // n
            try:
                num = (sn * msg0 - s0 * msgn - s0 * sn * diff) % n
                den = (rn * s0 - r0 * sn) % n
                den_inv = inverse_mod(den, n)
                d = (num * den_inv) % n
                if d * G == Q:
                    print(f"\n==========================================")
                    print(f"[SUCCESS] PRIVATE KEY FOUND: {hex(d)}")
                    print(f"==========================================")
                    return d
            except Exception:
                pass
                
    # Also directly check if d can be extracted from the last columns
    # In row = +/- (..., d, 1) * M_int:
    # column m-1 was (2^b_param / n) * n = 2^b_param
    # so row[m-1] = +/- d * 2^b_param
    for row in L:
        for col_idx in [m - 1, m]:
            val = row[col_idx]
            if val % (2^b_param) == 0:
                d_cand = (val // (2^b_param)) % n
                for d in [d_cand, (-d_cand) % n]:
                    if d > 0 and d * G == Q:
                        print(f"\n==========================================")
                        print(f"[SUCCESS] PRIVATE KEY FOUND: {hex(d)}")
                        print(f"==========================================")
                        return d

    print("Key not found in reduced basis.")
    return None

# Try various signature counts and b_param around 251
for m_cnt in [65, 75]:
    for b_p in [251, 250, 252]:
        res = attack(m_cnt, b_p)
        if res:
            sys.exit(0)

# If not found with LLL, try BKZ
print("\nAttempting BKZ reduction...")
for m_cnt in [50, 60]:
    for b_p in [251]:
        res = attack(m_cnt, b_p, run_bkz=True, block_size=15)
        if res:
            sys.exit(0)
