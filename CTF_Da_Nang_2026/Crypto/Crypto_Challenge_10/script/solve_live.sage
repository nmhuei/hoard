import json
import time

p = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
Gx = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
Gy = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8

E = EllipticCurve(GF(p), [0, 7])
G = E(Gx, Gy)

with open("/home/light/Workspace/CTF/CTF_Da_Nang_2026/Crypto/Crypto_Challenge_10/script/live_signatures.json") as f:
    data = json.load(f)

Qx = int(data["pubkey"]["x"], 16)
Qy = int(data["pubkey"]["y"], 16)
Q = E(Qx, Qy)

raw_sigs = data["signatures"]
print(f"Loaded {len(raw_sigs)} live signatures.")

def solve_lsb(m, b_bits=5, block_size=20):
    shift = 2^b_bits
    shift_inv = inverse_mod(shift, n)
    B = n // shift
    Delta = B // 2
    
    t_list = []
    u_list = []
    for i in range(m):
        r = int(raw_sigs[i]["r"], 16)
        s = int(raw_sigs[i]["s"], 16)
        z = int(raw_sigs[i]["z"], 16)
        s_inv = inverse_mod(s, n)
        ti = (s_inv * r * shift_inv) % n
        ui = (s_inv * z * shift_inv) % n
        t_list.append(ti)
        u_list.append(ui)
        
    t0_inv = inverse_mod(t_list[0], n)
    T = []
    C = []
    for i in range(1, m):
        Ti = (t_list[i] * t0_inv) % n
        Ui = (u_list[i] - Ti * u_list[0]) % n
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
    
    print(f"Testing LSB hypothesis: m={m}, b={b_bits}, BKZ bs={block_size}...")
    t0 = time.time()
    L = M.BKZ(block_size=block_size)
    print(f"BKZ done in {time.time() - t0:.2f}s")
    
    for row in L:
        for x0 in [row[m-1], -row[m-1]]:
            k0_prime = (Delta + x0) % n
            d_cand = (t0_inv * (k0_prime - u_list[0])) % n
            if d_cand > 0 and d_cand * G == Q:
                print("\n=======================================================")
                print(f"[!] SOLVED VIA LSB BIAS! Private key d = {hex(d_cand)}")
                print("=======================================================\n")
                with open("/home/light/Workspace/CTF/CTF_Da_Nang_2026/Crypto/Crypto_Challenge_10/script/privkey_live.hex", "w") as f_out:
                    f_out.write(hex(d_cand) + "\n")
                return d_cand
    return None

solved = False
for m in [70, 75]:
    for bs in [20, 25]:
        if solve_lsb(m, 5, bs):
            solved = True
            break
    if solved:
        break

if not solved:
    print("[-] Not solved with current parameters.")
