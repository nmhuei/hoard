#!/usr/bin/env python3
# End-to-end Solver for: Crypto Challenge 10 (FirmSign)
import argparse
import hashlib
import json
import os
import requests
import secrets
import subprocess
import sys
import tempfile
import time
import urllib3

urllib3.disable_warnings()

p = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
Gx = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
Gy = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
G = (Gx, Gy)

def point_add(P, Q):
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and y1 != y2: return None
    if x1 == x2:
        m = (3 * x1 * x1 * pow(2 * y1, -1, p)) % p
    else:
        m = ((y2 - y1) * pow(x2 - x1, -1, p)) % p
    x3 = (m * m - x1 - x2) % p
    y3 = (m * (x1 - x3) - y1) % p
    return (x3, y3)

def point_mul(k, P):
    R = None
    curr = P
    while k > 0:
        if k & 1: R = point_add(R, curr)
        curr = point_add(curr, curr)
        k >>= 1
    return R

def sign_message(d, msg_str):
    z = int(hashlib.sha256(msg_str.encode()).hexdigest(), 16)
    k = secrets.randbelow(n - 2) + 1
    R = point_mul(k, G)
    r = R[0] % n
    s = (pow(k, -1, n) * (z + r * d)) % n
    return r, s

def solve_with_sage(pubkey_x, pubkey_y, signatures):
    sage_code = f"""
import json

p = {p}
n = {n}
Gx = {Gx}
Gy = {Gy}

E = EllipticCurve(GF(p), [0, 7])
G = E(Gx, Gy)
Q = E({pubkey_x}, {pubkey_y})

sigs = {json.dumps(signatures)}
m = 70
shift = 32
shift_inv = inverse_mod(shift, n)
B = n // shift
Delta = B // 2

t_list = []
u_list = []
for i in range(m):
    r = int(sigs[i]['r'], 16)
    s = int(sigs[i]['s'], 16)
    z = int(sigs[i]['z'], 16)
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

L = M.BKZ(block_size=20)
for row in L:
    for x0 in [row[m-1], -row[m-1]]:
        k0_prime = (Delta + x0) % n
        d_cand = (t0_inv * (k0_prime - u_list[0])) % n
        if d_cand > 0 and d_cand * G == Q:
            print(f"PRIVKEY:{{hex(d_cand)}}")
            sys.exit(0)
"""
    with tempfile.NamedTemporaryFile("w", suffix=".sage", delete=False) as f:
        f.write(sage_code)
        f_name = f.name

    try:
        proc = subprocess.run(["sage", f_name], capture_output=True, text=True, check=True)
        for line in proc.stdout.splitlines():
            if line.startswith("PRIVKEY:"):
                return int(line.split(":")[1], 16)
    finally:
        if os.path.exists(f_name):
            os.remove(f_name)
    return None

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", default="https://252e68db-b77c-4444-b7c5-ee419a76320c.172.31.102.101.nip.io")
    args = parser.parse_args()
    base = args.url.rstrip("/")

    print(f"[*] Fetching pubkey from {base}/pubkey...")
    r_pub = requests.get(f"{base}/pubkey", verify=False)
    pub = r_pub.json()
    qx, qy = int(pub["x"], 16), int(pub["y"], 16)
    print(f"[+] Q = ({hex(qx)}, {hex(qy)})")

    print("[*] Collecting 70 signatures...")
    signatures = []
    for i in range(70):
        r_sig = requests.post(f"{base}/api/sign", json={"message": f"pkg_{i}"}, verify=False)
        signatures.append(r_sig.json())

    print("[*] Running lattice reduction via Sage...")
    t0 = time.time()
    d = solve_with_sage(qx, qy, signatures)
    if not d:
        print("[-] Failed to recover private key.")
        sys.exit(1)
    print(f"[+] Recovered private key d = {hex(d)} in {time.time()-t0:.2f}s")

    print("[*] Forging signature for 'release_flag_v1'...")
    r, s = sign_message(d, "release_flag_v1")
    r_redeem = requests.post(f"{base}/api/redeem", json={"r": hex(r), "s": hex(s)}, verify=False)
    data = r_redeem.json()
    flag = data.get("flag")
    print(f"\n[+] FLAG: {flag}\n")
    return flag

if __name__ == "__main__":
    main()
