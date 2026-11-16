#!/usr/bin/env python3
# Solution for: Misc Challenge 1 (Misc)
import argparse
import io
import sys
import numpy as np
from PIL import Image
import urllib.request
import ssl

DEFAULT_URL = "https://75bfb01f-a303-40e2-9c54-34395710b322.172.31.102.101.nip.io/"

def parse_args():
    parser = argparse.ArgumentParser(description="Solver for Misc Challenge 1")
    parser.add_argument('--url', default=DEFAULT_URL, help='Base URL of challenge instance')
    parser.add_argument('--file', help='Path to local PNG file to decode')
    parser.add_argument('--remote', metavar='HOST:PORT', help='Optional remote TCP adapter')
    return parser.parse_args()

def extract_flag_from_bytes(image_data: bytes) -> str:
    img = Image.open(io.BytesIO(image_data))
    arr = np.array(img)
    R = arr[:, :, 0]
    bits = (R & 1).flatten()
    length_bits = bits[:32]
    length = int(''.join(map(str, length_bits)), 2)
    if length <= 0 or length > (len(bits) - 32) // 8:
        raise ValueError(f"Extracted payload length invalid: {length}")
    payload_bits = bits[32:32 + length * 8]
    payload_bytes = bytes(int(''.join(map(str, payload_bits[i:i+8])), 2) for i in range(0, len(payload_bits), 8))
    return payload_bytes.decode('utf-8', errors='replace')

def solve(options):
    print("[*] Solving Misc Challenge 1...")
    if options.file:
        with open(options.file, 'rb') as f:
            data = f.read()
    else:
        url = options.url.rstrip('/') + '/gallery.png'
        print(f"[*] Fetching image from {url}...")
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, context=ctx) as resp:
            data = resp.read()

    flag = extract_flag_from_bytes(data)
    print(f"[+] Flag recovered: {flag}")
    with open("flag.txt", "w") as f:
        f.write(flag.strip() + "\n")
    return flag

if __name__ == '__main__':
    solve(parse_args())
