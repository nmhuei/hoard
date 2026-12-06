#!/usr/bin/env python3
# Solution for: Crypto Challenge 1 (Crypto)
import argparse
import json
import re
import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

DEFAULT_URL = "https://15683da5-70f0-42c1-beed-72d90de09992.172.31.102.101.nip.io"

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--url', default=DEFAULT_URL, help='Optional remote URL adapter')
    parser.add_argument('--remote', metavar='HOST:PORT', help='Optional remote TCP adapter')
    return parser.parse_args()

def xor_bytes(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))

def solve(options):
    base_url = options.url.rstrip('/') if options.url else DEFAULT_URL
    session = requests.Session()
    session.verify = False

    probe_len = 512
    probe_plaintext = b"A" * probe_len

    # Send probe to oracle
    resp = session.post(f"{base_url}/api/send", json={"text": probe_plaintext.decode("latin1")})
    resp.raise_for_status()

    # Retrieve transcript
    log_resp = session.get(f"{base_url}/api/log")
    log_resp.raise_for_status()
    log_data = log_resp.json()

    messages = log_data.get("messages", [])
    if not messages:
        raise RuntimeError("No messages found in transcript")

    # The latest message is our probe
    last_msg = messages[-1]
    probe_ct = bytes.fromhex(last_msg["ciphertext_hex"])
    keystream = xor_bytes(probe_plaintext[:len(probe_ct)], probe_ct)

    found_flag = None
    for m in messages:
        ct = bytes.fromhex(m["ciphertext_hex"])
        if len(ct) <= len(keystream):
            pt = xor_bytes(ct, keystream[:len(ct)])
            match = re.search(rb"flag\{[a-zA-Z0-9_\-]+\}", pt)
            if match:
                found_flag = match.group(0).decode("utf-8")
                break

    if found_flag:
        print(f"[+] Found flag: {found_flag}")
        with open("flag.txt", "w") as f:
            f.write(found_flag + "\n")
        return found_flag
    else:
        raise RuntimeError("Flag not found in decrypted messages")

if __name__ == '__main__':
    solve(parse_args())
