#!/usr/bin/env python3
# Solution for: Crypto Challenge 8 (Crypto)
import sys
import argparse
import struct
import urllib.parse
import urllib3
import requests

urllib3.disable_warnings()

K = [
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
    0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
    0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
    0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2
]

def ror(x, y):
    return ((x >> y) | (x << (32 - y))) & 0xffffffff

def sha256_compress(state, block):
    W = list(struct.unpack(">16I", block)) + [0] * 48
    for i in range(16, 64):
        s0 = ror(W[i-15], 7) ^ ror(W[i-15], 18) ^ (W[i-15] >> 3)
        s1 = ror(W[i-2], 17) ^ ror(W[i-2], 19) ^ (W[i-2] >> 10)
        W[i] = (W[i-16] + s0 + W[i-7] + s1) & 0xffffffff

    a, b, c, d, e, f, g, h = state
    for i in range(64):
        S1 = ror(e, 6) ^ ror(e, 11) ^ ror(e, 25)
        ch = (e & f) ^ ((~e) & g)
        temp1 = (h + S1 + ch + K[i] + W[i]) & 0xffffffff
        S0 = ror(a, 2) ^ ror(a, 13) ^ ror(a, 22)
        maj = (a & b) ^ (a & c) ^ (b & c)
        temp2 = (S0 + maj) & 0xffffffff

        h = g
        g = f
        f = e
        e = (d + temp1) & 0xffffffff
        d = c
        c = b
        b = a
        a = (temp1 + temp2) & 0xffffffff

    return [(state[i] + val) & 0xffffffff for i, val in enumerate([a, b, c, d, e, f, g, h])]

def sha256_padding(msg_len_bytes):
    pad = b"\x80"
    pad += b"\x00" * ((56 - (msg_len_bytes + 1) % 64) % 64)
    pad += struct.pack(">Q", msg_len_bytes * 8)
    return pad

def sha256_extend(orig_sig_hex, orig_data_len, extra_data):
    sig_bytes = bytes.fromhex(orig_sig_hex)
    state = list(struct.unpack(">8I", sig_bytes))

    pad = sha256_padding(orig_data_len)
    total_len_after_pad = orig_data_len + len(pad)

    extra_pad = b"\x80"
    extra_pad += b"\x00" * ((56 - (total_len_after_pad + len(extra_data) + 1) % 64) % 64)
    extra_pad += struct.pack(">Q", (total_len_after_pad + len(extra_data)) * 8)
    
    stream = extra_data + extra_pad
    cur_state = state
    for i in range(0, len(stream), 64):
        cur_state = sha256_compress(cur_state, stream[i:i+64])

    new_sig = "".join(f"{x:08x}" for x in cur_state)
    return pad, new_sig

def solve(base_url):
    s = requests.Session()
    s.verify = False

    orig_q = b"user=guest"
    print(f"[*] Querying sign endpoint for {orig_q.decode()}...")
    resp = s.get(f"{base_url}/api/sign", params={"q": orig_q.decode()})
    data = resp.json()
    orig_sig = data["sig"]
    print(f"[+] Base signature: {orig_sig}")

    extra = b"&admin=1"
    print("[*] Brute-forcing key length (1..64)...")
    for key_len in range(1, 65):
        pad, forged_sig = sha256_extend(orig_sig, key_len + len(orig_q), extra)
        forged_q_bytes = orig_q + pad + extra
        encoded_q = urllib.parse.quote_from_bytes(forged_q_bytes)
        
        admin_url = f"{base_url}/api/admin?q={encoded_q}&sig={forged_sig}"
        r = s.get(admin_url)
        if r.status_code == 200:
            print(f"[+] Success! Key length is {key_len}")
            print(f"[+] Response: {r.text}")
            try:
                res = r.json()
                flag = res.get("flag", r.text)
                return flag
            except Exception:
                return r.text
    print("[-] Exploit failed: no key length matched.")
    return None

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("url", nargs="?", default="http://localhost:5000", help="Target URL")
    parser.add_argument("--url", dest="opt_url", help="Optional remote URL adapter")
    return parser.parse_args()

if __name__ == "__main__":
    args = parse_args()
    target_url = args.opt_url if args.opt_url else args.url
    target_url = target_url.rstrip("/")
    flag = solve(target_url)
    print("Flag:", flag)
