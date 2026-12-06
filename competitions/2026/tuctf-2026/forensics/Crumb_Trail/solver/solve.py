import hashlib
import os
import re
import zipfile
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad


def load_artifacts(base_dir):
    zip_candidates = [
        os.path.join(base_dir, "logged.zip"),
        os.path.join(base_dir, "challenge", "logged.zip"),
    ]
    for zp in zip_candidates:
        if os.path.isfile(zp):
            with zipfile.ZipFile(zp, "r") as zf:
                dbg = zf.read("logged/debug.log").decode("utf-8", errors="replace")
                fenc = zf.read("logged/flag.enc")
                return dbg, fenc
    for root, _, files in os.walk(base_dir):
        if "debug.log" in files and "flag.enc" in files:
            with open(os.path.join(root, "debug.log"), "r", encoding="utf-8", errors="replace") as f:
                dbg = f.read()
            with open(os.path.join(root, "flag.enc"), "rb") as f:
                fenc = f.read()
            return dbg, fenc
    raise FileNotFoundError("Could not locate debug.log and flag.enc")


def recover_key(pt, ct):
    sha256 = hashlib.sha256
    aes_new = AES.new
    mode = AES.MODE_ECB
    for i in range(1000000):
        key = sha256(str(i).encode()).digest()[:16]
        if aes_new(key, mode).encrypt(pt) == ct:
            return key
    raise RuntimeError("Failed to recover AES key from known-plaintext pair")


def main():
    base_dir = os.environ.get(
        "CTF_CHALLENGE_DIR",
        "/home/light/Downloads/tuctf-ws/forensics/Crumb_Trail/challenge",
    )
    dbg, fenc = load_artifacts(base_dir)
    match = re.search(r"AES\(([^)]+)\)=([0-9a-fA-F]+)", dbg)
    if not match:
        raise ValueError("Invalid debug.log format")
    pt = match.group(1).encode("utf-8")
    ct = bytes.fromhex(match.group(2))
    key = recover_key(pt, ct)
    raw = AES.new(key, AES.MODE_ECB).decrypt(fenc)
    try:
        dec = unpad(raw, 16)
    except ValueError:
        dec = raw
    text = dec.decode("utf-8", errors="replace")
    flag_match = re.search(r"TUCTF\{[^}]+\}", text)
    if not flag_match:
        raise ValueError("Flag pattern not found in decrypted output")
    print(flag_match.group(0))


if __name__ == "__main__":
    main()
