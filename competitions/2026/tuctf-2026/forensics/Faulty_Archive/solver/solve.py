import base64
import math
import os
import re
import zipfile


def find_challenge_root():
    env_dir = os.environ.get("CTF_CHALLENGE_DIR")
    candidates = []
    if env_dir:
        candidates.append(env_dir)
        candidates.append(os.path.join(env_dir, "challenge"))
    candidates.append("/home/light/Downloads/tuctf-ws/forensics/Faulty_Archive/challenge")
    candidates.append("/home/light/Downloads/tuctf-ws/forensics/Faulty_Archive")
    candidates.append(".")
    for root in candidates:
        if os.path.isfile(os.path.join(root, "archive.zip")):
            return root, "zip"
        if os.path.isfile(os.path.join(root, "extracted", "archive", "public.pem")):
            return os.path.join(root, "extracted"), "dir"
        if os.path.isfile(os.path.join(root, "archive", "public.pem")):
            return root, "dir"
    raise FileNotFoundError("Could not locate challenge artifacts")


def read_artifacts(root, mode):
    if mode == "zip":
        with zipfile.ZipFile(os.path.join(root, "archive.zip"), "r") as zf:
            pub_raw = zf.read("archive/public.pem").decode("utf-8", errors="replace")
            log_raw = zf.read("archive/portal.log").decode("utf-8", errors="replace")
            enc_raw = zf.read("archive/flag.enc").decode("utf-8", errors="replace").strip()
        return pub_raw, log_raw, enc_raw
    base = os.path.join(root, "archive")
    with open(os.path.join(base, "public.pem"), "r", encoding="utf-8") as f:
        pub_raw = f.read()
    with open(os.path.join(base, "portal.log"), "r", encoding="utf-8") as f:
        log_raw = f.read()
    with open(os.path.join(base, "flag.enc"), "r", encoding="utf-8") as f:
        enc_raw = f.read().strip()
    return pub_raw, log_raw, enc_raw


def parse_kv(text):
    vals = {}
    for line in text.splitlines():
        line = line.strip()
        if "=" in line:
            k, v = line.split("=", 1)
            vals[k.strip()] = v.strip()
    return vals


def solve():
    root, mode = find_challenge_root()
    pub_raw, log_raw, enc_raw = read_artifacts(root, mode)

    pub_kv = parse_kv(pub_raw)
    n1 = int(pub_kv["n"])
    e = int(pub_kv["e"])
    c = int(enc_raw)

    n_candidates = []
    for line in log_raw.splitlines():
        if "payload=" in line:
            b64_part = line.split("payload=", 1)[1].strip()
            decoded = base64.b64decode(b64_part).decode("utf-8", errors="replace")
            kv = parse_kv(decoded)
            if "n" in kv:
                n_candidates.append(int(kv["n"]))

    for n2 in n_candidates:
        p = math.gcd(n1, n2)
        if 1 < p < n1:
            q = n1 // p
            phi = (p - 1) * (q - 1)
            d = pow(e, -1, phi)
            m = pow(c, d, n1)
            pt = m.to_bytes((m.bit_length() + 7) // 8, "big").decode("utf-8", errors="replace")
            match = re.search(r"TUCTF\{[^}]+\}", pt)
            if match:
                print(match.group(0))
                return
    raise RuntimeError("Failed to recover flag")


if __name__ == "__main__":
    solve()
