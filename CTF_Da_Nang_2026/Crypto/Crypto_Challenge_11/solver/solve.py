#!/usr/bin/env python3
"""
QuorumVote Solver (Crypto Challenge 11 - ID: 135)
Vulnerability:
  - Paillier cryptosystem with g = n + 1 (mod n^2)
  - Service provides an audit parity oracle: O(c) = D(c) mod 2.
  - Using Paillier's additive homomorphism, multiplying c by (1 + k*n) adds k to the plaintext.
  - Since n is odd, wrapping modulo n (m + k >= n) flips the parity:
      (m + k - n) mod 2 != (m + k) mod 2.
  - Therefore, testing whether m < n - k is solved in 1 parity query.
  - A 1024-step binary search reveals the exact plaintext m = flag_int.
  - Submitting m to /api/redeem returns the flag.
"""

import json
import time
import requests
import urllib3
from pathlib import Path

urllib3.disable_warnings()

def query_audit(session, base_url, c_hex, max_retries=15):
    payload = {"ciphertext": c_hex}
    for attempt in range(max_retries):
        try:
            resp = session.post(f"{base_url}/api/audit", json=payload, verify=False, timeout=10)
            if resp.status_code == 200:
                data = resp.json()
                if data.get("ok"):
                    time.sleep(0.035)  # Stay below nginx burst rate limit
                    return data["parity"]
            elif resp.status_code == 503:
                time.sleep(0.2 * (attempt + 1))
            else:
                time.sleep(0.1 * (attempt + 1))
        except Exception:
            time.sleep(0.1 * (attempt + 1))
    raise RuntimeError(f"Failed to query audit after {max_retries} attempts")

def solve():
    base_dir = Path(__file__).resolve().parent.parent
    chall_dir = base_dir / "challenge"
    chall_dir.mkdir(exist_ok=True)
    
    meta_path = base_dir / "metadata.json"
    with open(meta_path) as f:
        m = json.load(f)
    base_url = m.get("instance")
    if not base_url:
        raise ValueError("No active instance URL in metadata.json")
    base_url = base_url.rstrip("/")
    
    s = requests.Session()
    
    pub = s.get(f"{base_url}/pubkey", verify=False, timeout=10).json()
    n = int(pub["n"], 16)
    g = int(pub["g"], 16)
    n2 = n * n
    
    sealed = s.get(f"{base_url}/sealed", verify=False, timeout=10).json()
    c_orig = int(sealed["ciphertext"], 16)
    
    # Save artifacts locally
    (chall_dir / "pubkey.json").write_text(json.dumps(pub, indent=2))
    (chall_dir / "sealed.json").write_text(json.dumps(sealed, indent=2))
    
    print(f"Modulus n bit length: {n.bit_length()}")
    P0 = query_audit(s, base_url, hex(c_orig))
    print(f"Original ciphertext parity P0: {P0}")
    
    low = 0
    high = n - 1
    step = 0
    t0 = time.time()
    
    while low < high:
        mid = (low + high) // 2
        k = n - (mid + 1)
        
        mult = (1 + k * n) % n2
        c_k = (c_orig * mult) % n2
        
        parity = query_audit(s, base_url, hex(c_k))
        expected_if_less = (P0 + k) % 2
        
        if parity == expected_if_less:
            high = mid
        else:
            low = mid + 1
            
        step += 1
        if step % 100 == 0 or low == high:
            elapsed = time.time() - t0
            qps = step / elapsed if elapsed > 0 else 0
            rem_steps = 1024 - step
            eta = rem_steps / qps if qps > 0 else 0
            print(f"Step {step}/1024 ({step/10.24:.1f}%) | ETA: {eta:.1f}s | QPS: {qps:.1f}")
            
    m_val = low
    print(f"\n[+] Binary search completed in {time.time() - t0:.2f}s ({step} queries)!")
    print(f"Recovered m (hex): {hex(m_val)}")
    
    # Try decoding m_val directly as ASCII
    try:
        raw_bytes = m_val.to_bytes((m_val.bit_length() + 7) // 8, "big")
        print(f"Recovered plaintext bytes: {raw_bytes}")
        if b"flag{" in raw_bytes:
            flag_direct = raw_bytes[raw_bytes.index(b"flag{"):raw_bytes.index(b"}")+1].decode()
            print(f"Direct flag found: {flag_direct}")
    except Exception:
        pass
        
    # Redeem via /api/redeem
    print("\n[+] Redeeming at /api/redeem...")
    r_red = s.post(f"{base_url}/api/redeem", json={"value": hex(m_val)}, verify=False, timeout=10).json()
    print("Redeem response:", r_red)
    
    flag = r_red.get("flag") or r_red.get("data", {}).get("flag")
    if not flag:
        for val in r_red.values():
            if isinstance(val, str) and "flag{" in val:
                flag = val
                break
                
    if not flag:
        raise RuntimeError(f"Could not extract flag from redeem response: {r_red}")
        
    print(f"\n" + "="*50)
    print(f"FINAL FLAG: {flag}")
    print("="*50)
    
    (base_dir / "flag.txt").write_text(flag + "\n")
    return flag

if __name__ == "__main__":
    solve()
