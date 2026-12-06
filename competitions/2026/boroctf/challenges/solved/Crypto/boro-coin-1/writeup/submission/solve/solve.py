#!/usr/bin/env python3
"""Boro Coin 1: ECDSA nonce reuse on secp256k1.

Two Outgoing transactions (signed by Suspect's key) share the same r => same nonce k.
Recover private key d.

Run from: writeup/submission/solve/
Expects: ../../handout/transactions.json  (relative to this script via parents[3])
"""
import json, hashlib
from pathlib import Path
from collections import defaultdict

# secp256k1 order
n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141

def der_parse(der_hex):
    b = bytes.fromhex(der_hex)
    assert b[0] == 0x30
    i = 2
    assert b[i] == 0x02; i += 1
    lr = b[i]; i += 1
    r = int.from_bytes(b[i:i+lr], 'big'); i += lr
    assert b[i] == 0x02; i += 1
    ls = b[i]; i += 1
    s = int.from_bytes(b[i:i+ls], 'big'); i += ls
    return r, s

def msg_hash(sender, recipient, amount):
    m = f"{sender}:{recipient}:{amount}"
    return int.from_bytes(hashlib.sha256(m.encode()).digest(), 'big') % n

# Load handout relative to this script (solve/ is 3 levels inside the challenge root)
handout = Path(__file__).resolve().parents[3] / 'handout' / 'transactions.json'
data = json.loads(handout.read_text())

# Parse all sigs; track outgoing (signed by Suspect) grouped by r
by_r = defaultdict(list)
for tx_name, v in data.items():
    r, s = der_parse(v['signature_der'])
    h = msg_hash(v['sender'], v['recipient'], v['amount'])
    if v['flow'] == 'Outgoing':
        by_r[r].append((tx_name, r, s, h))

# Find repeated r (nonce reuse)
for r, group in by_r.items():
    if len(group) >= 2:
        tx1, _, s1, h1 = group[0]
        tx2, _, s2, h2 = group[1]
        print(f"Nonce reuse: {tx1} and {tx2}")
        print(f"  r = {hex(r)}")

        # Recover nonce k, then private key d
        k = (h1 - h2) * pow(s1 - s2, -1, n) % n
        d = (s1 * k - h1) * pow(r, -1, n) % n

        # Self-verify: both s values should reproduce
        s1_check = pow(k, -1, n) * (h1 + r * d) % n
        s2_check = pow(k, -1, n) * (h2 + r * d) % n
        assert s1_check == s1, "s1 mismatch"
        assert s2_check == s2, "s2 mismatch"

        privkey = format(d, '064x')
        print(f"Private key: {privkey}")
        print(f"Flag: boroCTF{{{privkey}}}")
