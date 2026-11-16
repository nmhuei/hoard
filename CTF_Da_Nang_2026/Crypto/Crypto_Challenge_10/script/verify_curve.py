import json

p = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
a = 0
b = 7
n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
Gx = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
Gy = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8

with open("/home/light/Workspace/CTF/CTF_Da_Nang_2026/Crypto/Crypto_Challenge_10/challenge/signatures.json") as f:
    data = json.load(f)

px = int(data["pubkey"]["x"], 16)
py = int(data["pubkey"]["y"], 16)

# Check that (px, py) is on the curve: y^2 = x^3 + 7 (mod p)
assert (py**2 - (px**3 + b)) % p == 0, "Public key is not on curve!"
print("Pubkey is on curve secp256k1!")
