#!/usr/bin/env python3
# Solution for: Crypto Challenge 2 (NeuroPay Gateway PRNG Seed Recovery)
import argparse
import json
import os
import random
import ssl
import string
import sys
import urllib.request

DEFAULT_URL = "https://1f560b40-32f2-4cb1-936e-6e5e7f359ace.172.31.102.101.nip.io/"

def parse_args():
    parser = argparse.ArgumentParser(description="Solver for Crypto Challenge 2 (NeuroPay)")
    parser.add_argument('--url', help='Remote instance URL', default=None)
    parser.add_argument('--remote', metavar='HOST:PORT', help='Unused TCP adapter')
    return parser.parse_args()

def generate_token_for_seed(seed_time: int) -> str:
    alph = string.ascii_letters + string.digits
    random.seed(seed_time)
    return "".join(random.choices(alph, k=16))

def http_get_json(url: str):
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    req = urllib.request.Request(url, headers={"User-Agent": "NeuroPay-Auditor/2.7"})
    with urllib.request.urlopen(req, context=ctx) as resp:
        return json.loads(resp.read().decode("utf-8"))

def http_post_json(url: str, payload: dict):
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={
            "User-Agent": "NeuroPay-Auditor/2.7",
            "Content-Type": "application/json"
        }
    )
    with urllib.request.urlopen(req, context=ctx) as resp:
        return resp.status, json.loads(resp.read().decode("utf-8"))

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

    print(f"[*] Connecting to target instance: {base_url}")
    stats_url = f"{base_url}/api/stats"
    stats = http_get_json(stats_url)
    started_at = stats.get("started_at")
    print(f"[+] Server started_at: {started_at}")

    # Search around started_at for admin token
    flag_url = f"{base_url}/api/admin/flag"
    for delta in range(0, 10):
        for sign in ([0] if delta == 0 else [1, -1]):
            t = started_at + delta * sign
            cand_token = generate_token_for_seed(t)
            try:
                status, res = http_post_json(flag_url, {"token": cand_token})
                if res.get("authorized") and res.get("flag"):
                    flag = res["flag"]
                    print(f"[+] Admin token accepted: {cand_token} (seed: {t})")
                    print(f"[+] Recovered Flag: {flag}")
                    return flag
            except urllib.error.HTTPError as err:
                continue

    print("[-] Failed to recover flag.")
    sys.exit(1)

if __name__ == '__main__':
    solve(parse_args())
