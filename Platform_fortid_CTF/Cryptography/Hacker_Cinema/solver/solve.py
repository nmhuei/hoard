#!/usr/bin/env python3
"""
Hacker Cinema Solver / Exploit
Vulnerability: ECDSA Nonce Reuse via PHP calendar / timestamp disparity around Year 0000.
ticket_date_from_timestamp(-62164643200) -> 0000-01-30
kiosk_partition_date(-62164643200)       -> 0000-01-29
ticket_date_from_timestamp(-62164729600) -> 0000-01-29
kiosk_partition_date(-62164729600)       -> 0000-01-29

Both tickets share the same kiosk partition date ('0000-01-29'), reusing the deterministic
HMAC-SHA256 nonce k. Because the ticket messages have different dates, the message hashes
differ (zA != zB). This allows algebraic private key recovery:
    k = (z_A - z_B) / (s_A - s_B) mod N
    d = (s_A * k - z_A) / r mod N
With d recovered, we sign a winning ticket ('winner': True) and submit it to /check.
"""

import argparse
import hashlib
import http.cookiejar
import io
import json
import re
import socket
import subprocess
import urllib.parse
import urllib.request
import qrcode

# secp256k1 parameters
P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
Gx = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
Gy = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
G = (Gx, Gy)


def inv_mod(x, m):
    return pow(x % m, m - 2, m)


def point_add(p, q):
    if p is None:
        return q
    if q is None:
        return p
    x1, y1 = p
    x2, y2 = q
    if x1 == x2 and (y1 + y2) % P == 0:
        return None
    if x1 == x2 and y1 == y2:
        lam = (3 * x1 * x1 * inv_mod(2 * y1, P)) % P
    else:
        lam = ((y2 - y1) * inv_mod(x2 - x1, P)) % P
    x3 = (lam * lam - x1 - x2) % P
    y3 = (lam * (x1 - x3) - y1) % P
    return (x3, y3)


def scalar_mul(k, point=None):
    k = k % N
    result = None
    addend = point if point is not None else G
    while k > 0:
        if k & 1:
            result = point_add(result, addend)
        addend = point_add(addend, addend)
        k >>= 1
    return result


def canonical_json(val):
    if isinstance(val, dict):
        items = sorted(val.items())
        return "{" + ",".join(f"{json.dumps(k)}:{canonical_json(v)}" for k, v in items) + "}"
    elif isinstance(val, list):
        return "[" + ",".join(canonical_json(x) for x in val) + "]"
    elif isinstance(val, bool):
        return "true" if val else "false"
    elif isinstance(val, int):
        return str(val)
    elif isinstance(val, str):
        return json.dumps(val)
    return json.dumps(val)


def sha256_int(msg):
    h = hashlib.sha256(msg.encode("utf-8")).digest()
    return int.from_bytes(h, "big") % N


def buy_ticket(opener, base, seat, screening_ts):
    data = urllib.parse.urlencode({"seat": seat, "screening": str(screening_ts)}).encode()
    req = urllib.request.Request(f"{base}/buy", data=data, headers={"User-Agent": "curl/7.88.1"})
    try:
        resp = opener.open(req)
        final_url = resp.geturl()
    except urllib.error.HTTPError as e:
        if e.code in (302, 303):
            final_url = e.headers["Location"]
        else:
            raise
    m = re.search(r"id=([^&]+)", final_url)
    ticket_id = urllib.parse.unquote(m.group(1))

    png_req = urllib.request.Request(f"{base}/ticket.png?id={ticket_id}&download=1", headers={"User-Agent": "curl/7.88.1"})
    with opener.open(png_req) as png_resp:
        png_bytes = png_resp.read()

    proc = subprocess.run(["zbarimg", "--raw", "-q", "-"], input=png_bytes, capture_output=True, check=True)
    out = proc.stdout.decode()
    line = out.strip().split("\n")[0]
    return json.loads(line)


def main():
    # Force IPv4 resolution
    orig_getaddrinfo = socket.getaddrinfo

    def ipv4_getaddrinfo(host, port, family=0, type=0, proto=0, flags=0):
        return orig_getaddrinfo(host, port, socket.AF_INET, type, proto, flags)

    socket.getaddrinfo = ipv4_getaddrinfo

    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="https://hacker-cinema-e7f9f9a37b0e.inst5.ctf.fortid.com")
    args = ap.parse_args()
    base = args.url.rstrip("/")

    cj = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))

    print(f"[*] Connecting to {base}...")
    print("[*] Buying ticket A (ts = -62164729600)...")
    env_A = buy_ticket(opener, base, "A01", -62164729600)
    print("[*] Buying ticket B (ts = -62164643200)...")
    env_B = buy_ticket(opener, base, "A01", -62164643200)

    r = int(env_A["signature"]["r"], 16)
    s_A = int(env_A["signature"]["s"], 16)
    s_B = int(env_B["signature"]["s"], 16)

    msg_A = canonical_json(env_A["ticket"])
    msg_B = canonical_json(env_B["ticket"])

    z_A = sha256_int(msg_A)
    z_B = sha256_int(msg_B)

    # Recover nonce k and private key d
    k = ((z_A - z_B) * inv_mod(s_A - s_B, N)) % N
    d = (((s_A * k - z_A) % N) * inv_mod(r, N)) % N
    print(f"[+] Recovered private key d: {hex(d)}")

    # Forge winning ticket
    win_ticket = {
        "date": "2026-10-11",
        "movie": "Hackers",
        "screen": "mainframe-1",
        "seat": "A01",
        "winner": True,
    }
    win_msg = canonical_json(win_ticket)
    z_win = sha256_int(win_msg)

    k_forge = 133713371337
    R_forge = scalar_mul(k_forge)
    r_forge = R_forge[0] % N
    s_forge = (inv_mod(k_forge, N) * (z_win + r_forge * d)) % N

    win_env = {
        "signature": {
            "alg": "ECDSA-secp256k1-SHA256",
            "r": f"{r_forge:064x}",
            "s": f"{s_forge:064x}",
        },
        "ticket": win_ticket,
    }
    win_payload = canonical_json(win_env)
    print("[+] Forged winning ticket payload generated.")

    # Generate QR PNG
    img = qrcode.make(win_payload)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    win_qr_bytes = buf.getvalue()

    # Submit to /check
    boundary = "---------------------------boundary12345"
    body = (
        f"--{boundary}\r\n"
        f"Content-Disposition: form-data; name=\"qr\"; filename=\"ticket.png\"\r\n"
        f"Content-Type: image/png\r\n\r\n"
    ).encode("utf-8") + win_qr_bytes + f"\r\n--{boundary}--\r\n".encode("utf-8")

    req = urllib.request.Request(
        f"{base}/check",
        data=body,
        headers={
            "Content-Type": f"multipart/form-data; boundary={boundary}",
            "User-Agent": "curl/7.88.1",
        },
    )
    with opener.open(req) as resp:
        check_html = resp.read().decode("utf-8")

    flag_match = re.search(r"FortID\{[^}]+\}", check_html)
    if flag_match:
        print(f"\n[+] Flag recovered: {flag_match.group(0)}")
    else:
        print("[-] Flag not found in HTML response:")
        print(check_html[:500])


if __name__ == "__main__":
    main()
