#!/usr/bin/env python3
"""
Solver for Crypto Challenge 7: Chronon TLS-lite Bleichenbacher PKCS#1 v1.5 Recovery
"""

import argparse
import json
import os
import sys
import time
import requests
import urllib3

urllib3.disable_warnings()

DEFAULT_URL = "https://94220e42-9d40-4322-ab78-2cf927e4d448.172.31.102.101.nip.io"
CHECKPOINT_FILE = os.path.join(os.path.dirname(__file__), "..", "script", "state.json")

def cdiv(a, b):
    return -((-a) // b)

def fdiv(a, b):
    return a // b

def merge_intervals(intervals):
    if not intervals:
        return []
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]
    for cur_a, cur_b in intervals[1:]:
        prev_a, prev_b = merged[-1]
        if cur_a <= prev_b:
            merged[-1] = (prev_a, max(prev_b, cur_b))
        else:
            merged.append((cur_a, cur_b))
    return merged

class BleichenbacherSolver:
    def __init__(self, base_url: str, pace_delay: float = 0.012):
        self.base_url = base_url.rstrip("/")
        self.pace_delay = pace_delay
        self.session = requests.Session()
        self.session.verify = False
        adapter = requests.adapters.HTTPAdapter(pool_connections=10, pool_maxsize=10)
        self.session.mount("https://", adapter)
        self.session.mount("http://", adapter)

        self.query_count = 0
        self.start_time = time.time()
        self.load_metadata()

    def load_metadata(self):
        print(f"[*] Fetching pubkey from {self.base_url}/api/pubkey ...")
        pk = self.session.get(f"{self.base_url}/api/pubkey", timeout=10).json()
        self.n = int(pk["n"], 16)
        self.e = pk["e"]
        self.k = pk.get("key_bytes", 128)
        self.B = 2 ** (8 * (self.k - 2))

        print(f"[*] Fetching target ciphertext from {self.base_url}/api/handshake/target ...")
        tgt = self.session.get(f"{self.base_url}/api/handshake/target", timeout=10).json()
        self.c0 = int(tgt["c"], 16)
        print(f"[+] Loaded public key: {self.n.bit_length()} bits, e={self.e}, k={self.k}")
        print(f"[+] Bound B: {self.B.bit_length()} bits")

    def oracle(self, c_val: int) -> bool:
        self.query_count += 1
        c_hex = hex(c_val)
        for attempt in range(10):
            try:
                r = self.session.post(
                    f"{self.base_url}/api/handshake/decrypt",
                    json={"c": c_hex},
                    timeout=10,
                )
                if r.status_code == 200:
                    time.sleep(self.pace_delay)
                    return r.json().get("conformant", False)
                elif r.status_code in (429, 503):
                    time.sleep(0.02 * (attempt + 1))
                else:
                    print(f"[-] HTTP {r.status_code}: {r.text}")
                    time.sleep(0.05)
            except Exception as ex:
                time.sleep(0.05 * (attempt + 1))
        return False

    def save_checkpoint(self, i, s, M, r_state=None, last_s=None):
        data = {
            "i": i,
            "s": str(s),
            "M": [(str(a), str(b)) for a, b in M],
            "query_count": self.query_count,
            "elapsed": time.time() - self.start_time,
            "r_state": r_state,
            "last_s": last_s,
        }
        try:
            with open(CHECKPOINT_FILE, "w") as f:
                json.dump(data, f, indent=2)
        except Exception:
            pass

    def run(self):
        # Step 1: Blinding (target is already conformant)
        print(f"[*] Verifying target conformance...")
        assert self.oracle(self.c0), "Target ciphertext is not conformant!"
        print(f"[+] Target is conformant. Starting interval narrowing.")

        M = [(2 * self.B, 3 * self.B - 1)]
        s = 1
        i = 1

        # Check for existing checkpoint
        start_r = 1
        start_s = None
        if os.path.exists(CHECKPOINT_FILE):
            try:
                with open(CHECKPOINT_FILE) as f:
                    ck = json.load(f)
                i = ck["i"]
                s = int(ck["s"])
                M = [(int(a), int(b)) for a, b in ck["M"]]
                self.query_count = ck.get("query_count", 0)
                if i == 1 and ck.get("r_state") is not None:
                    start_r = ck["r_state"]
                    start_s = ck.get("last_s")
                print(f"[+] Resumed from checkpoint: step i={i}, s={s}, intervals={len(M)}, queries={self.query_count}")
            except Exception as ex:
                print(f"[-] Could not load checkpoint ({ex}), starting fresh.")

        while True:
            # Step 2: Search for s_i
            if i == 1:
                # Step 2.a: Starting search
                found = False
                r = start_r
                print(f"[*] Step 2.a: Searching for s_1 across valid interval bands (starting r={r})...")
                last_log = time.time()
                while not found:
                    s_min = cdiv(2 * self.B + r * self.n, 3 * self.B - 1)
                    s_max = fdiv(3 * self.B - 1 + r * self.n, 2 * self.B)
                    cur_start = s_min if (start_s is None or r > start_r) else max(s_min, start_s + 1)
                    
                    span = s_max - cur_start + 1
                    if span > 0:
                        print(f"[*] Checking r={r}: s in [{cur_start}, {s_max}] ({span} candidates)...")
                    
                    for cand_s in range(cur_start, s_max + 1):
                        c_probe = (self.c0 * pow(cand_s, self.e, self.n)) % self.n
                        if self.oracle(c_probe):
                            s = cand_s
                            found = True
                            print(f"\n[+] Found s_1 = {s} at r={r}! (queries: {self.query_count})")
                            break
                        
                        now = time.time()
                        if now - last_log > 5.0:
                            qps = self.query_count / max(1, now - self.start_time)
                            pct = ((cand_s - s_min + 1) / max(1, s_max - s_min + 1)) * 100
                            print(f"    [r={r}] s={cand_s} ({pct:.1f}%), total_queries={self.query_count}, {qps:.1f} qps")
                            last_log = now
                            self.save_checkpoint(i=1, s=1, M=M, r_state=r, last_s=cand_s)
                    
                    if not found:
                        r += 1

            elif len(M) > 1:
                # Step 2.b: Searching with more than one interval
                print(f"[*] Step 2.b: Searching s with {len(M)} intervals (s > {s})...")
                found = False
                cand_s = s + 1
                while not found:
                    c_probe = (self.c0 * pow(cand_s, self.e, self.n)) % self.n
                    if self.oracle(c_probe):
                        s = cand_s
                        found = True
                        break
                    cand_s += 1
            else:
                # Step 2.c: Searching with one interval left
                a, b = M[0]
                found = False
                r = cdiv(2 * (b * s - 2 * self.B), self.n)
                while not found:
                    s_min = cdiv(2 * self.B + r * self.n, b)
                    s_max = fdiv(3 * self.B - 1 + r * self.n, a)
                    for cand_s in range(s_min, s_max + 1):
                        c_probe = (self.c0 * pow(cand_s, self.e, self.n)) % self.n
                        if self.oracle(c_probe):
                            s = cand_s
                            found = True
                            break
                    if not found:
                        r += 1

            # Step 3: Narrowing set of intervals
            new_M = []
            for a, b in M:
                r_min = cdiv(a * s - 3 * self.B + 1, self.n)
                r_max = fdiv(b * s - 2 * self.B, self.n)
                for r_val in range(r_min, r_max + 1):
                    new_a = max(a, cdiv(2 * self.B + r_val * self.n, s))
                    new_b = min(b, fdiv(3 * self.B - 1 + r_val * self.n, s))
                    if new_a <= new_b:
                        new_M.append((new_a, new_b))

            M = merge_intervals(new_M)
            width = M[0][1] - M[0][0] if len(M) == 1 else "multiple"
            qps = self.query_count / max(1, time.time() - self.start_time)
            print(f"[i={i}] Found s={s}, intervals={len(M)}, width_bits={width.bit_length() if isinstance(width, int) else 'N/A'}, total_queries={self.query_count} ({qps:.1f} qps)")
            self.save_checkpoint(i + 1, s, M)

            # Step 4: Computing the solution
            if len(M) == 1 and M[0][0] == M[0][1]:
                m = M[0][0]
                print(f"\n[+] SUCCESS! Narrowed interval to single point m in {self.query_count} queries!")
                raw_bytes = m.to_bytes(self.k, "big")
                print(f"[+] Raw recovered plaintext (hex): {raw_bytes.hex()}")
                
                # Unpad PKCS#1 v1.5: 00 02 [non-zero PS] 00 [Data]
                if raw_bytes[:2] == b"\x00\x02":
                    sep_idx = raw_bytes.find(b"\x00", 2)
                    if sep_idx != -1:
                        payload = raw_bytes[sep_idx + 1:]
                        print(f"[+] Extracted payload ({len(payload)} bytes): {payload}")
                        try:
                            flag_str = payload.decode("utf-8")
                            print(f"[+] Flag: {flag_str}")
                            return flag_str
                        except UnicodeDecodeError:
                            print(f"[+] Raw payload (hex): {payload.hex()}")
                            return payload.hex()
                return raw_bytes.hex()

            i += 1

def main():
    parser = argparse.ArgumentParser(description="Bleichenbacher PKCS#1 v1.5 Solver")
    parser.add_argument("--url", default=DEFAULT_URL, help="Base URL of target service")
    parser.add_argument("--pace", type=float, default=0.010, help="Pace delay between requests in seconds")
    args = parser.parse_args()

    solver = BleichenbacherSolver(args.url, pace_delay=args.pace)
    flag = solver.run()

    flag_path = os.path.join(os.path.dirname(__file__), "..", "flag.txt")
    with open(flag_path, "w") as f:
        f.write(str(flag) + "\n")
    print(f"[+] Flag saved to {flag_path}")

if __name__ == "__main__":
    main()
