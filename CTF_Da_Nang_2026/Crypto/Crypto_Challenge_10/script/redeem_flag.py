import hashlib
import json
import requests
import secrets
import urllib3
urllib3.disable_warnings()

p = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
Gx = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
Gy = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8

d = 0x861703bb1a85403b21e1de7e663e5413037197b1af96fc2a6cffaa636fc4dcaf

def point_add(P, Q):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and y1 != y2:
        return None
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
        if k & 1:
            R = point_add(R, curr)
        curr = point_add(curr, curr)
        k >>= 1
    return R

G = (Gx, Gy)
pub = point_mul(d, G)
print(f"Computed Pubkey: x={hex(pub[0])}, y={hex(pub[1])}")

# Message to sign
msg = "release_flag_v1"
z = int(hashlib.sha256(msg.encode()).hexdigest(), 16)

# Generate signature with random k
k = secrets.randbelow(n - 2) + 1
R = point_mul(k, G)
r = R[0] % n
s = (pow(k, -1, n) * (z + r * d)) % n

print(f"Forged signature for '{msg}':")
print(f"  r = {hex(r)}")
print(f"  s = {hex(s)}")

BASE = "https://b59af5a1-8023-45de-b739-25301dbe0206.172.31.102.101.nip.io"
resp = requests.post(f"{BASE}/api/redeem", json={"r": hex(r), "s": hex(s)}, verify=False)
print("API Response:", resp.status_code, resp.text)

# Also try web form redeem
resp_web = requests.post(f"{BASE}/redeem", data={"r": hex(r), "s": hex(s)}, verify=False)
print("Web Response Code:", resp_web.status_code)
if "FLAG{" in resp_web.text or "flag{" in resp_web.text:
    import re
    m = re.search(r'([A-Za-z0-9_]*\{[^}]+\})', resp_web.text)
    if m:
        print("Flag found in web response:", m.group(1))

