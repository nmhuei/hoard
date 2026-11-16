#!/usr/bin/env python3
"""
Test script for Håstad's Broadcast Attack on Crypto Challenge 5 (e = 3).
"""
import json
import re
from pathlib import Path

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

def solve_local():
    broadcast_path = Path(__file__).resolve().parent / 'broadcasts.json'
    broadcasts = json.loads(broadcast_path.read_text())

    c = [int(b['c'], 16) for b in broadcasts]
    n = [int(b['n'], 16) for b in broadcasts]

    assert len(c) == 3 and len(n) == 3

    N = n[0] * n[1] * n[2]
    M0 = n[1] * n[2]
    M1 = n[0] * n[2]
    M2 = n[0] * n[1]

    y0 = pow(M0, -1, n[0])
    y1 = pow(M1, -1, n[1])
    y2 = pow(M2, -1, n[2])

    C = (c[0] * M0 * y0 + c[1] * M1 * y1 + c[2] * M2 * y2) % N

    m = integer_cube_root(C)
    assert m ** 3 == C, "m^3 did not match CRT result C"

    m_bytes = m.to_bytes((m.bit_length() + 7) // 8, 'big')
    print(f"[+] Decrypted raw wire payload ({len(m_bytes)} bytes): {m_bytes}")

    text = m_bytes.decode('utf-8', errors='replace')
    match = re.search(r'flag\{[0-9a-fA-F-]+\}', text)
    assert match, "Flag pattern not found"

    flag = match.group(0)
    print(f"[+] Verified Flag: {flag}")
    assert flag == "flag{c1ef87c8-15c6-4d18-b67a-6a72455b743a}"
    print("[+] Local verification PASSED!")

if __name__ == '__main__':
    solve_local()
