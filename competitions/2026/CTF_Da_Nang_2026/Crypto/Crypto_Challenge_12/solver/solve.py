#!/usr/bin/env python3
"""
NacreDH Solver (Crypto Challenge 12 - ID: 136)
Vulnerability:
  - 2048-bit Diffie-Hellman compatibility prime p has an almost entirely smooth p - 1:
    p - 1 = 2^1477 * 3^6 * 101^2 * 103^2 * ... * 283^2 * 593149
  - Each compatibility profile uses a base with prime factors <= 283.
  - Across the 3 compatibility profiles, the bases span disjoint prime factors of p - 1.
  - Using Pohlig-Hellman and Chinese Remainder Theorem (CRT), the 512-bit key-vault secret k
    is completely and uniquely recovered (557 bits of CRT information > 512 bits of k).
  - The shared DH secret for group 14 is S = (client_public)^k mod p_lic.
  - HKDF-SHA256 derives the AES-256-GCM key, decrypting flag.enc.
"""

import json
import struct
import math
import hashlib
from pathlib import Path
from sympy.ntheory.modular import crt
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes

def dlog_prime_power(g, h, q, e, p):
    g0 = pow(g, q ** (e - 1), p)
    table = {}
    cur = 1
    for d in range(q):
        table[cur] = d
        cur = (cur * g0) % p
        
    x = 0
    q_pow = 1
    g_inv = pow(g, -1, p)
    
    for j in range(e):
        rem = (h * pow(g_inv, x, p)) % p
        target = pow(rem, q ** (e - 1 - j), p)
        if target not in table:
            raise ValueError(f"Dlog failed for q={q}, step j={j}")
        xj = table[target]
        x += xj * q_pow
        q_pow *= q
    return x

def solve():
    base_dir = Path(__file__).resolve().parent.parent
    chall_dir = base_dir / "challenge"
    
    with open(chall_dir / "params.txt") as f:
        params = json.load(f)
    p = int(params["compatibility"]["p"], 16)
    p_lic = int(params["licence"]["p"], 16)
    g_lic = int(params["licence"]["g"], 16)
    
    session_raw = open(chall_dir / "session.bin", "rb").read()
    magic = session_raw[:4]
    assert magic == b"NDH2"
    comp_count = session_raw[20]
    
    comp_orders = [
        {2: 8, 3: 6, 229: 2, 233: 2, 239: 2, 241: 2, 251: 2, 257: 2, 263: 2, 269: 2, 271: 2, 277: 2, 281: 2, 283: 2},
        {2: 8, 3: 6, 163: 2, 167: 2, 173: 2, 179: 2, 181: 2, 191: 2, 193: 2, 197: 2, 199: 2, 211: 2, 223: 2, 227: 2},
        {2: 8, 3: 6, 101: 2, 103: 2, 107: 2, 109: 2, 113: 2, 127: 2, 131: 2, 137: 2, 139: 2, 149: 2, 151: 2, 157: 2}
    ]
    
    idx = 21
    congruences = []
    
    for i in range(comp_count):
        profile = session_raw[idx]; idx += 1
        slot = session_raw[idx:idx+8]; idx += 8
        scale = struct.unpack(">I", session_raw[idx:idx+4])[0]; idx += 4
        offset = int.from_bytes(session_raw[idx:idx+16], "big"); idx += 16
        base = int.from_bytes(session_raw[idx:idx+256], "big"); idx += 256
        pub = int.from_bytes(session_raw[idx:idx+256], "big"); idx += 256
        
        ords = comp_orders[i]
        N = 1
        for q, e in ords.items():
            N *= q ** e
            
        for q, e in ords.items():
            mod_q_e = q ** e
            proj = N // mod_q_e
            g = pow(base, proj, p)
            h = pow(pub, proj, p)
            E = dlog_prime_power(g, h, q, e, p)
            
            rhs = (E - offset) % mod_q_e
            g_gcd = math.gcd(scale, mod_q_e)
            if g_gcd == 1:
                k_rem = (rhs * pow(scale, -1, mod_q_e)) % mod_q_e
                congruences.append((k_rem, mod_q_e))
            else:
                red_mod = mod_q_e // g_gcd
                red_rhs = (rhs // g_gcd) % red_mod
                red_scale = (scale // g_gcd) % red_mod
                k_rem = (red_rhs * pow(red_scale, -1, red_mod)) % red_mod
                congruences.append((k_rem, red_mod))
                
    dedup = {}
    for rem, mod in congruences:
        if mod in dedup:
            assert dedup[mod] == rem, f"Inconsistency for mod {mod}"
        else:
            dedup[mod] = rem
            
    mods = list(dedup.keys())
    rems = [dedup[m] for m in mods]
    k_recovered, _ = crt(mods, rems)
    
    # Read licence session parameters
    lic_grp = session_raw[idx]; idx += 1
    lic_slot = session_raw[idx:idx+8]; idx += 8
    srv_pub = int.from_bytes(session_raw[idx:idx+256], "big"); idx += 256
    cli_pub = int.from_bytes(session_raw[idx:idx+256], "big"); idx += 256
    salt = session_raw[idx:idx+32]; idx += 32
    
    assert pow(g_lic, k_recovered, p_lic) == srv_pub, "Server public key does not match k!"
    
    # Shared secret
    S = pow(cli_pub, k_recovered, p_lic)
    ikm = S.to_bytes(256, "big")
    session_hash = hashlib.sha256(session_raw).digest()
    info = b"nacredh/v2/licence" + session_hash
    
    hkdf = HKDF(algorithm=hashes.SHA256(), length=32, salt=salt, info=info)
    aes_key = hkdf.derive(ikm)
    
    flag_data = json.load(open(chall_dir / "flag.enc"))
    nonce = bytes.fromhex(flag_data["nonce"])
    ct = bytes.fromhex(flag_data["ciphertext"])
    tag = bytes.fromhex(flag_data["tag"])
    
    aesgcm = AESGCM(aes_key)
    pt = aesgcm.decrypt(nonce, ct + tag, associated_data=session_hash)
    flag = pt.decode()
    print("Recovered Flag:", flag)
    
    flag_file = base_dir / "flag.txt"
    flag_file.write_text(flag + "\n")
    return flag

if __name__ == "__main__":
    solve()
