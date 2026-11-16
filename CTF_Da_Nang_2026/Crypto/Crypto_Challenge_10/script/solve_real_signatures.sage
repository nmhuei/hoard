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

raw_sigs = data["signatures"]
print(f"Total signatures in file: {len(raw_sigs)}")

sigs = []
for s in raw_sigs:
    r = int(s["r"], 16)
    sig_s = int(s["s"], 16)
    z = int(s["z"], 16)
    sigs.append((r, sig_s, z))

def try_solve(m, b, block_size=20):
    B = 2^(256 - b)
    Delta = B // 2
    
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

    print(f"Running BKZ(bs={block_size}) for m={m}, b={b}...")
    t0 = time.time()
    L = M.BKZ(block_size=block_size)
    print(f"BKZ finished in {time.time() - t0:.2f}s")

    for row in L:
        for x0 in [row[m-1], -row[m-1]]:
            k0 = (Delta + x0) % n
            d_cand = (t0_inv * (k0 - u0)) % n
            if d_cand > 0 and d_cand * G == Q:
                print("\n=======================================================")
                print(f"[!] SOLVED! Private key d = {hex(d_cand)}")
                print("=======================================================\n")
                with open("/home/light/Workspace/CTF/CTF_Da_Nang_2026/Crypto/Crypto_Challenge_10/script/privkey.hex", "w") as f_out:
                    f_out.write(hex(d_cand) + "\n")
                return d_cand
    return None

# Test with m = 70, 75 and b = 5, block_size = 20, 25
for m_cnt in [70, 75]:
    for bs in [20, 25]:
        res = try_solve(m_cnt, 5, block_size=bs)
        if res:
            break
    if res:
        break
