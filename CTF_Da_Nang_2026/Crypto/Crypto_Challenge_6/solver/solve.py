#!/usr/bin/env python3
"""
Solver for Crypto Challenge 6: Chronon Signer (DSA-2048 Nonce Reuse Attack)
Recovers DSA private key x from two canary messages signed with identical nonce k,
then forges a valid signature for 'release_flag.pkg' to obtain the flag from /api/release.
"""

import argparse
import hashlib
import json
import secrets
import sys
import requests
import urllib3

urllib3.disable_warnings()

DEFAULT_BASE_URL = "https://dc4183c3-d033-480b-902a-f804aabf4c72.172.31.102.101.nip.io"
CANARY_1 = "chronon_audit_canary_92604c2f8d7ae815::TAG=a-84b021d8db2d589b119032355128171c"
CANARY_2 = "chronon_audit_canary_92604c2f8d7ae815::TAG=b-dca1254c4a90f40bf7b4ca0389e1b3a9"
TARGET_MSG = "release_flag.pkg"

def dsa_hash(msg: str, q: int) -> int:
    """Computes SHA-256 digest of message as integer mod q."""
    return int.from_bytes(hashlib.sha256(msg.encode("utf-8")).digest(), "big") % q

def solve(base_url: str):
    s = requests.Session()
    s.verify = False

    # 1. Retrieve public parameters
    print(f"[*] Fetching DSA public key parameters from {base_url}/api/pubkey ...")
    pub_resp = s.get(f"{base_url}/api/pubkey", timeout=10)
    pub_resp.raise_for_status()
    pub = pub_resp.json()

    p = int(pub["p"], 16)
    q = int(pub["q"], 16)
    g = int(pub["g"], 16)
    y = int(pub["y"], 16)
    print(f"[+] Retrieved parameters: |p|={p.bit_length()} bits, |q|={q.bit_length()} bits")

    # 2. Query signatures for both canary messages
    print("[*] Requesting signatures for canary messages...")
    sig1_resp = s.post(f"{base_url}/api/sign", json={"msg": CANARY_1}, timeout=10)
    sig2_resp = s.post(f"{base_url}/api/sign", json={"msg": CANARY_2}, timeout=10)
    sig1_resp.raise_for_status()
    sig2_resp.raise_for_status()

    sig1 = sig1_resp.json()
    sig2 = sig2_resp.json()

    r1, s1 = int(sig1["r"], 16), int(sig1["s"], 16)
    r2, s2 = int(sig2["r"], 16), int(sig2["s"], 16)

    print(f"[*] Signature 1: r={hex(r1)[:18]}..., s={hex(s1)[:18]}...")
    print(f"[*] Signature 2: r={hex(r2)[:18]}..., s={hex(s2)[:18]}...")

    if r1 != r2:
        raise ValueError(f"Nonce was not reused! r1 ({hex(r1)}) != r2 ({hex(r2)})")
    print("[+] Reused nonce confirmed: r1 == r2")

    # 3. Recover secret nonce k and private key x
    z1 = dsa_hash(CANARY_1, q)
    z2 = dsa_hash(CANARY_2, q)

    denom = (s1 - s2) % q
    if denom == 0:
        raise ValueError("Denominator (s1 - s2) mod q is zero!")

    k = ((z1 - z2) * pow(denom, -1, q)) % q
    x = ((s1 * k - z1) * pow(r1, -1, q)) % q

    # Verify public key relation y == g^x mod p
    if pow(g, x, p) != y:
        raise ValueError("Private key verification failed: g^x mod p != y")
    print(f"[+] Successfully recovered DSA private key: x={hex(x)}")

    # 4. Forge valid DSA signature for TARGET_MSG
    print(f"[*] Forging signature for '{TARGET_MSG}'...")
    z_target = dsa_hash(TARGET_MSG, q)
    k_new = secrets.randbelow(q - 2) + 1
    r_forged = pow(g, k_new, p) % q
    s_forged = (pow(k_new, -1, q) * (z_target + x * r_forged)) % q

    r_hex = hex(r_forged)
    s_hex = hex(s_forged)

    # 5. Verify forged signature with /api/verify
    ver_resp = s.post(f"{base_url}/api/verify", json={"msg": TARGET_MSG, "r": r_hex, "s": s_hex}, timeout=10)
    if not ver_resp.json().get("ok"):
        raise RuntimeError(f"Forged signature verification failed: {ver_resp.text}")
    print("[+] Forged signature verified by signer API!")

    # 6. Request release of flag
    print(f"[*] Releasing package via {base_url}/api/release ...")
    rel_resp = s.post(f"{base_url}/api/release", json={"msg": TARGET_MSG, "r": r_hex, "s": s_hex}, timeout=10)
    rel_data = rel_resp.json()
    flag = rel_data.get("flag")
    if not flag:
        raise RuntimeError(f"Release response did not contain flag: {rel_data}")

    print(f"[+] Extracted Flag: {flag}")
    return flag

def main():
    parser = argparse.ArgumentParser(description="DSA Nonce Reuse Solver for Crypto Challenge 6")
    parser.add_argument("--url", default=DEFAULT_BASE_URL, help="Base URL of challenge container")
    args = parser.parse_args()

    flag = solve(args.url.rstrip("/"))
    print(f"\n[SUCCESS] Final Flag: {flag}")

if __name__ == "__main__":
    main()
