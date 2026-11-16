#!/usr/bin/env python3
import requests
import json
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

BASE_URL = "https://15683da5-70f0-42c1-beed-72d90de09992.172.31.102.101.nip.io"

def xor_bytes(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))

def main():
    session = requests.Session()
    session.verify = False

    # Probe length within max allowed (512 bytes)
    probe_len = 512
    probe_plaintext = b"A" * probe_len

    print(f"[*] Sending probe plaintext of length {probe_len} to /api/send...")
    resp = session.post(f"{BASE_URL}/api/send", json={"text": probe_plaintext.decode("latin1")})
    print(f"[+] Send response: {resp.status_code} {resp.text}")

    print("[*] Fetching /api/log...")
    log_resp = session.get(f"{BASE_URL}/api/log")
    log_data = log_resp.json()

    # The last message is our probe
    messages = log_data.get("messages", [])
    if not messages:
        print("[-] No messages found in log!")
        return

    last_msg = messages[-1]
    probe_ct = bytes.fromhex(last_msg["ciphertext_hex"])
    print(f"[+] Probe ciphertext length: {len(probe_ct)} bytes")

    # Recover keystream
    keystream = xor_bytes(probe_plaintext[:len(probe_ct)], probe_ct)
    print(f"[+] Recovered keystream length: {len(keystream)} bytes")

    print("\n[*] Decrypting all messages in the transcript:")
    for m in messages:
        ct = bytes.fromhex(m["ciphertext_hex"])
        if len(ct) > len(keystream):
            print(f"[-] Ciphertext too long ({len(ct)} > {len(keystream)}) for message seq {m.get('seq')}")
            continue
        pt = xor_bytes(ct, keystream[:len(ct)])
        print(f"\n--- seq {m.get('seq')} from {m.get('from')} (len {len(ct)}) ---")
        try:
            pt_str = pt.decode('utf-8')
            print(pt_str)
        except UnicodeDecodeError:
            print(f"(raw bytes): {pt}")

if __name__ == '__main__':
    main()
