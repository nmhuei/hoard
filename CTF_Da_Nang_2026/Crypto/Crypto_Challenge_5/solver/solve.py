#!/usr/bin/env python3
# Solution for: Crypto Challenge 5 (Trikey KMS - Håstad's Broadcast Attack e=3)
import argparse
import json
import os
import re
import ssl
import sys
import urllib.request
from pathlib import Path

def parse_args():
    parser = argparse.ArgumentParser(description="Solver for Crypto Challenge 5 (Håstad's Broadcast Attack)")
    parser.add_argument('--url', help='Remote instance URL', default=None)
    parser.add_argument('--remote', metavar='HOST:PORT', help='Optional remote TCP adapter')
    return parser.parse_args()

def integer_cube_root(n: int) -> int:
    low = 0
    high = 1 << ((n.bit_length() + 2) // 3 + 1)
    while low < high:
        mid = (low + high) // 2
        if mid ** 3 < n:
            low = mid + 1
        else:
            high = mid
    return low

def fetch_broadcasts(base_url: str):
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE

    broadcasts = []
    for i in range(3):
        url = f"{base_url.rstrip('/')}/api/broadcast/{i}"
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, context=ctx, timeout=10) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            broadcasts.append(data)
    return broadcasts

def solve(options):
    base_url = options.url
    if not base_url:
        meta_path = Path(__file__).resolve().parent.parent / 'metadata.json'
        if meta_path.exists():
            try:
                meta = json.loads(meta_path.read_text())
                base_url = meta.get("instance") or meta.get("connection_info")
            except Exception:
                pass

    if base_url:
        print(f"[*] Fetching broadcast parameters from: {base_url}")
        try:
            broadcasts = fetch_broadcasts(base_url)
        except Exception as e:
            print(f"[-] Failed to fetch from remote URL: {e}")
            broadcasts = None
    else:
        broadcasts = None

    if not broadcasts:
        local_bcast = Path(__file__).resolve().parent.parent / 'script' / 'broadcasts.json'
        if local_bcast.exists():
            print(f"[*] Loading broadcasts from local cache: {local_bcast}")
            broadcasts = json.loads(local_bcast.read_text())
        else:
            print("[-] No URL specified and local broadcasts.json not found.")
            sys.exit(1)

    c = [int(b['c'], 16) for b in broadcasts]
    n = [int(b['n'], 16) for b in broadcasts]

    print(f"[*] Moduli bit lengths: {[mod.bit_length() for mod in n]}")

    N = n[0] * n[1] * n[2]
    M0 = n[1] * n[2]
    M1 = n[0] * n[2]
    M2 = n[0] * n[1]

    y0 = pow(M0, -1, n[0])
    y1 = pow(M1, -1, n[1])
    y2 = pow(M2, -1, n[2])

    C = (c[0] * M0 * y0 + c[1] * M1 * y1 + c[2] * M2 * y2) % N

    m = integer_cube_root(C)
    if m ** 3 != C:
        print("[-] Error: Integer cube root verification failed (m^3 != C).")
        sys.exit(1)

    m_bytes = m.to_bytes((m.bit_length() + 7) // 8, 'big')
    print(f"[+] Decrypted wire payload ({len(m_bytes)} bytes): {m_bytes}")

    text = m_bytes.decode('utf-8', errors='replace')
    match = re.search(r'flag\{[0-9a-fA-F-]+\}', text)
    if match:
        flag = match.group(0)
        print(f"[+] Recovered Flag: {flag}")
        return flag
    else:
        print("[-] Flag pattern not found in decrypted plaintext.")
        sys.exit(1)

if __name__ == '__main__':
    solve(parse_args())
