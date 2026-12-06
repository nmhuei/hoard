#!/usr/bin/env python3
import base64
import hashlib
import json
import re
import secrets
import sys
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import Request, urlopen

from ecdsa.curves import BRAINPOOLP512r1
from ecdsa.numbertheory import inverse_mod

HERE = Path(__file__).resolve().parent
RECOVERY = HERE / "crypto_nonce_recover_output.json"
OUT = HERE / "verify_remote_nonce_output.json"
ORDER = BRAINPOOLP512r1.generator.order()
G = BRAINPOOLP512r1.generator
ORDER_BYTES = (ORDER.bit_length() + 7) // 8
ADMIN_ACCOUNT = "whale@whale-tw.com"
FLAG_RE = re.compile(r"(?:NHNC|grey)\{[^}\r\n]{1,180}\}")


def b64u(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def canonical_payload(account: str, message: str) -> bytes:
    return json.dumps({"account": account, "message": message}, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def message_hash(account: str, message: str) -> int:
    return int.from_bytes(hashlib.sha512(canonical_payload(account, message)).digest(), "big")


def pack_token(account: str, message: str, r: int, s: int) -> str:
    payload = canonical_payload(account, message)
    sig = r.to_bytes(ORDER_BYTES, "big") + s.to_bytes(ORDER_BYTES, "big")
    return f"singen.{b64u(payload)}.{b64u(sig)}"


def sign(d: int, account: str, message: str) -> str:
    seed = hashlib.sha512(b"verify-nonce" + d.to_bytes(ORDER_BYTES, "big") + canonical_payload(account, message)).digest()
    k = int.from_bytes(seed + hashlib.sha512(seed).digest(), "big") % ORDER or 1
    r = (k * G).x() % ORDER
    s = (inverse_mod(k, ORDER) * (message_hash(account, message) + r * d)) % ORDER
    return pack_token(account, message, r, s)


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: verify_remote_nonce.py <instance-url>")
    base = sys.argv[1].rstrip("/") + "/"
    recovered = json.loads(RECOVERY.read_text())
    d = int(recovered["best"]["d"])
    nonce = "codex-verify-" + secrets.token_hex(8)
    message = f"nonce gate {nonce}"
    token = sign(d, ADMIN_ACCOUNT, message)
    body = json.dumps({"token": token}).encode()
    req = Request(urljoin(base, "api/verify"), data=body, headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0 Codex NHNC local-solved-client"}, method="POST")
    resp = urlopen(req, timeout=30)
    text = resp.read().decode("utf-8", "replace")
    result = {"nonce": nonce, "message": message, "status": resp.status, "body": text}
    m = FLAG_RE.search(text)
    result["flag"] = m.group(0) if m else None
    result["nonce_echoed"] = nonce in text
    OUT.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))
    if not (result["flag"] and result["nonce_echoed"]):
        raise SystemExit("nonce verification failed")


if __name__ == "__main__":
    main()
