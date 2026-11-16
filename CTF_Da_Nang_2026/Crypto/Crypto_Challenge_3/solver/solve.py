#!/usr/bin/env python3
# Solution for: Crypto Challenge 3 (VinAI Sessions - AES-CBC Padding Oracle Decryption)
import argparse
import binascii
import http.client
import json
import os
import re
import ssl
import string
import sys
import time
import urllib.parse

DEFAULT_URL = "https://dd726fd7-f7df-430d-b254-d1f0053f8e4e.172.31.102.101.nip.io/"

common_pt_chars = (
    b"\"abcdefghijklmnopqrstuvwxyz0123456789 -_:,{}"
    + bytes(range(1, 17))
    + string.ascii_uppercase.encode()
)
remaining_pt_chars = [b for b in range(256) if b not in common_pt_chars]
PT_CANDIDATES = list(common_pt_chars) + remaining_pt_chars

def parse_args():
    parser = argparse.ArgumentParser(description="Solver for Crypto Challenge 3 (Padding Oracle)")
    parser.add_argument('--url', help='Remote instance URL', default=None)
    parser.add_argument('--remote', metavar='HOST:PORT', help='Optional remote TCP adapter')
    return parser.parse_args()

class PaddingOracleSolver:
    def __init__(self, base_url: str):
        parsed = urllib.parse.urlparse(base_url)
        self.host = parsed.netloc
        self.ctx = ssl.create_default_context()
        self.ctx.check_hostname = False
        self.ctx.verify_mode = ssl.CERT_NONE
        self.conn = http.client.HTTPSConnection(self.host, context=self.ctx)

    def is_padding_valid(self, cookie_hex: str) -> bool:
        for retry in range(5):
            try:
                self.conn.request(
                    "POST",
                    "/api/login",
                    json.dumps({"cookie": cookie_hex}),
                    {"Content-Type": "application/json"}
                )
                r = self.conn.getresponse()
                r.read()
                if r.status == 503:
                    time.sleep(0.1 * (retry + 1))
                    continue
                return r.status != 400
            except Exception:
                time.sleep(0.1)
                self.conn = http.client.HTTPSConnection(self.host, context=self.ctx)
        return False

    def get_admin_cookie(self) -> str:
        for _ in range(3):
            try:
                self.conn.request("GET", "/api/admin/cookie")
                r = self.conn.getresponse()
                data = json.loads(r.read().decode())
                return data["cookie"]
            except Exception:
                self.conn = http.client.HTTPSConnection(self.host, context=self.ctx)
        raise RuntimeError("Failed to fetch admin cookie")

    def decrypt_block(self, prev_block: bytes, target_block: bytes, block_idx: int) -> bytes:
        D = bytearray(16)
        P = bytearray(16)
        print(f"[*] Decrypting block {block_idx}...")

        for pos in range(15, -1, -1):
            pad_val = 16 - pos
            R = bytearray(16)
            for k in range(pos + 1, 16):
                R[k] = D[k] ^ pad_val

            candidate_guesses = [(pt ^ prev_block[pos] ^ pad_val) for pt in PT_CANDIDATES]

            found = False
            for g in candidate_guesses:
                R[pos] = g
                cookie_hex = binascii.hexlify(R + target_block).decode()
                time.sleep(0.02)
                if self.is_padding_valid(cookie_hex):
                    if pos == 15:
                        R[14] ^= 1
                        cookie_fp = binascii.hexlify(R + target_block).decode()
                        time.sleep(0.02)
                        valid = self.is_padding_valid(cookie_fp)
                        R[14] ^= 1
                        if not valid:
                            continue
                    D[pos] = g ^ pad_val
                    P[pos] = D[pos] ^ prev_block[pos]
                    found = True
                    break

            if not found:
                raise RuntimeError(f"Failed to resolve byte at block {block_idx}, pos {pos}")

        recovered = bytes(P)
        print(f"[+] Block {block_idx}: {repr(recovered)}")
        return recovered

    def decrypt_ciphertext(self, ct_hex: str) -> str:
        raw = binascii.unhexlify(ct_hex)
        blocks = [raw[i:i+16] for i in range(0, len(raw), 16)]
        plaintext = bytearray()
        for i in range(1, len(blocks)):
            p = self.decrypt_block(blocks[i-1], blocks[i], i)
            plaintext.extend(p)

        pad_len = plaintext[-1]
        if 1 <= pad_len <= 16 and plaintext[-pad_len:] == bytes([pad_len]) * pad_len:
            unpadded = bytes(plaintext[:-pad_len])
        else:
            unpadded = bytes(plaintext)
        return unpadded.decode("utf-8", errors="replace")

def solve(options):
    base_url = options.url
    if not base_url:
        meta_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "metadata.json")
        if os.path.exists(meta_path):
            with open(meta_path) as f:
                meta = json.load(f)
                base_url = meta.get("instance") or meta.get("connection_info")
    if not base_url:
        base_url = DEFAULT_URL
    base_url = base_url.rstrip("/")

    print(f"[*] Target endpoint: {base_url}")
    solver = PaddingOracleSolver(base_url)
    cookie_hex = solver.get_admin_cookie()
    print(f"[*] Admin ciphertext: {cookie_hex[:32]}... ({len(cookie_hex)} chars)")

    plaintext = solver.decrypt_ciphertext(cookie_hex)
    print(f"[+] Decrypted JSON: {plaintext}")

    match = re.search(r"flag\{[a-zA-Z0-9_-]+\}", plaintext)
    if match:
        flag = match.group(0)
        print(f"[+] Found Flag: {flag}")
        return flag
    else:
        print("[-] Flag pattern not found in decrypted plaintext.")
        sys.exit(1)

if __name__ == '__main__':
    solve(parse_args())
