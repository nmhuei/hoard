#!/usr/bin/env python3
import argparse
import base64
import hashlib
import json
import os
import re
import secrets
import subprocess
import sys
import time
from fractions import Fraction
from http.cookiejar import CookieJar
from pathlib import Path
from urllib.parse import urlencode, urljoin
from urllib.request import HTTPCookieProcessor, Request, build_opener

from ecdsa.curves import BRAINPOOLP512r1
from ecdsa.numbertheory import inverse_mod
from fpylll import IntegerMatrix, LLL

HERE = Path(__file__).resolve().parent
DIST = HERE / "workcopy" / "dist"
OUT = HERE / "crypto_nonce_recover_output.json"
LOG_PREFIX = "[crypto]"

ORDER = BRAINPOOLP512r1.generator.order()
G = BRAINPOOLP512r1.generator
ORDER_BYTES = (ORDER.bit_length() + 7) // 8
ADMIN_ACCOUNT = "whale@whale-tw.com"
ADMIN_MESSAGE = "codex nonce recovery"
FLAG_RE = re.compile(r"(?:NHNC|grey)\{[^}\r\n]{1,180}\}")
PAD = "\u0130"
PAD_COUNT = 36000
SELECTED = {"time": 2, "motion": 16, "place": 39, "seat": 13}


def b64u(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def b64u_decode(value: str) -> bytes:
    return base64.urlsafe_b64decode((value + "=" * (-len(value) % 4)).encode())


def canonical_payload(account: str, message: str) -> bytes:
    return json.dumps(
        {"account": account, "message": message},
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")


def message_hash(account: str, message: str) -> int:
    return int.from_bytes(hashlib.sha512(canonical_payload(account, message)).digest(), "big")


def pack_token(account: str, message: str, r: int, s: int) -> str:
    payload = canonical_payload(account, message)
    sig = r.to_bytes(ORDER_BYTES, "big") + s.to_bytes(ORDER_BYTES, "big")
    return f"singen.{b64u(payload)}.{b64u(sig)}"


def parse_token(token: str):
    _, payload_b64, sig_b64 = token.split(".")
    payload = json.loads(b64u_decode(payload_b64).decode())
    sig = b64u_decode(sig_b64)
    return payload, int.from_bytes(sig[:ORDER_BYTES], "big"), int.from_bytes(sig[ORDER_BYTES:], "big")


def make_account(i: int) -> str:
    # check_account accepts < 0x9999 Unicode codepoints, stored_account truncates to
    # 0x10000 codepoints, and SQLite stores the truncated account before signing.
    # The varying suffix is past the storage cutoff, so each DB user has the same
    # signed account but a distinct full-account fingerprint.
    return f"a@x.{PAD * PAD_COUNT}{i:08x}"


def request(opener, base, path, method="GET", data=None, json_body=None, timeout=30):
    headers = {"User-Agent": "Mozilla/5.0 Codex NHNC local-solved-client"}
    body = None
    if json_body is not None:
        body = json.dumps(json_body).encode()
        headers["Content-Type"] = "application/json"
    elif data is not None:
        body = urlencode(data).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    req = Request(urljoin(base, path), data=body, headers=headers, method=method)
    try:
        resp = opener.open(req, timeout=timeout)
        return resp.status, dict(resp.headers), resp.read().decode("utf-8", "replace")
    except Exception as exc:
        if hasattr(exc, "read"):
            return exc.code, dict(exc.headers), exc.read().decode("utf-8", "replace")
        raise


def collect_signature(base: str, i: int):
    opener = build_opener(HTTPCookieProcessor(CookieJar()))
    account = make_account(i)
    password = "pass-" + secrets.token_hex(12)
    st, _, body = request(opener, base, "register", "POST", data={"email": account, "password": password})
    if st not in (200, 302):
        raise RuntimeError(f"register {i} failed: HTTP {st}: {body[:200]}")
    st, _, body = request(opener, base, "login", "POST", data={"email": account, "password": password})
    if st not in (200, 302):
        raise RuntimeError(f"login {i} failed: HTTP {st}: {body[:200]}")
    st, _, body = request(opener, base, "api/generate", "POST", json_body=SELECTED)
    if st != 200:
        raise RuntimeError(f"generate {i} failed: HTTP {st}: {body[:300]}")
    obj = json.loads(body)
    payload, r, s = parse_token(obj["token"])
    return {
        "account": payload["account"],
        "message": payload["message"],
        "r": r,
        "s": s,
        "token": obj["token"],
    }


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def babai_nearest_plane(basis, target):
    nrows = len(basis)
    dim = len(target)
    bstar, norms = [], []
    for i, b in enumerate(basis):
        v = [Fraction(x) for x in b]
        for j in range(i):
            mu = Fraction(dot(b, bstar[j]), norms[j])
            if mu:
                for k in range(dim):
                    v[k] -= mu * bstar[j][k]
        bstar.append(v)
        norms.append(dot(v, v))
    residual = [Fraction(x) for x in target]
    for i in range(nrows - 1, -1, -1):
        c = Fraction(dot(residual, bstar[i]), norms[i])
        if c >= 0:
            ci = (c.numerator + c.denominator // 2) // c.denominator
        else:
            ci = -((-c.numerator + c.denominator // 2) // c.denominator)
        if ci:
            for k in range(dim):
                residual[k] -= ci * basis[i][k]
    return [target[k] - int(residual[k]) for k in range(dim)]


def centered(x, n):
    x %= n
    return x - n if x > n // 2 else x


def recover_private(rows, order: int, scale_bits: int):
    sigs = []
    for row in rows:
        z = message_hash(row["account"], row["message"])
        si = pow(row["s"], -1, order)
        sigs.append(((z * si) % order, (row["r"] * si) % order))
    a0, b0 = sigs[0]
    coeffs = [(b - b0) % order for a, b in sigs[1:]]
    consts = [(a - a0) % order for a, b in sigs[1:]]
    m = len(coeffs)
    scale = 1 << scale_bits
    mat = IntegerMatrix(m + 1, m + 1)
    for i in range(m):
        mat[i, i] = order * scale
    for i, c in enumerate(coeffs):
        mat[m, i] = c * scale
    mat[m, m] = 1
    target = [((-a) % order) * scale for a in consts] + [0]
    LLL.reduction(mat, delta=0.99)
    basis = [[int(mat[i, j]) for j in range(m + 1)] for i in range(m + 1)]
    close = babai_nearest_plane(basis, target)
    candidates = sorted({close[-1] % order, (-close[-1]) % order, (order - close[-1]) % order})
    scored = []
    for d in candidates:
        errors = [abs(centered((c * d + a) % order, order)) for c, a in zip(coeffs, consts)]
        scored.append(
            {
                "d": d,
                "scale_bits": scale_bits,
                "max_error_bits": max(errors).bit_length(),
                "sum_error_bits": sum(e.bit_length() for e in errors),
            }
        )
    scored.sort(key=lambda r: (r["max_error_bits"], r["sum_error_bits"]))
    return scored


def sign_with_scalar(d: int, account: str, message: str) -> str:
    # Any valid ECDSA nonce is accepted; choose deterministic private-sign nonce for reproducibility.
    seed = hashlib.sha512(b"codex-forge" + d.to_bytes(ORDER_BYTES, "big") + canonical_payload(account, message)).digest()
    k = int.from_bytes(seed + hashlib.sha512(seed).digest(), "big") % ORDER
    if k == 0:
        k = 1
    r = (k * G).x() % ORDER
    s = (inverse_mod(k, ORDER) * (message_hash(account, message) + r * d)) % ORDER
    return pack_token(account, message, r, s)


def verify_candidate(base: str, d: int):
    token = sign_with_scalar(d, ADMIN_ACCOUNT, ADMIN_MESSAGE)
    opener = build_opener(HTTPCookieProcessor(CookieJar()))
    st, _, body = request(opener, base, "api/verify", "POST", json_body={"token": token})
    return st, body, token


def exploit(base: str, samples: int, scale_bits_list):
    base = base.rstrip("/") + "/"
    opener = build_opener(HTTPCookieProcessor(CookieJar()))
    st, _, body = request(opener, base, "api/info")
    if st != 200:
        raise RuntimeError(f"api/info failed: HTTP {st}: {body[:300]}")
    info = json.loads(body)
    order = int(info["order"])
    rows = []
    for i in range(samples):
        row = collect_signature(base, i)
        rows.append(row)
        print(f"{LOG_PREFIX} sample {i + 1}/{samples}: stored_len={len(row['account'])} r_bits={row['r'].bit_length()}", flush=True)
    if len({row["account"] for row in rows}) != 1:
        raise RuntimeError("stored-account collision did not occur")

    all_scores = []
    for bits in scale_bits_list:
        all_scores.extend(recover_private(rows, order, bits))
        print(f"{LOG_PREFIX} lattice scale_bits={bits} best_max_error_bits={all_scores[-1]['max_error_bits']}", flush=True)
    all_scores.sort(key=lambda r: (r["max_error_bits"], r["sum_error_bits"]))
    for cand in all_scores[:8]:
        st, verify_body, token = verify_candidate(base, cand["d"])
        cand["verify_status"] = st
        cand["verify_body"] = verify_body[:500]
        m = FLAG_RE.search(verify_body)
        if m:
            result = {"info": info, "samples": len(rows), "best": cand, "flag": m.group(0), "token": token}
            OUT.write_text(json.dumps(result, indent=2), encoding="utf-8")
            print(f"{LOG_PREFIX} FLAG {m.group(0)}")
            return result
    result = {"info": info, "samples": len(rows), "best_scores": all_scores[:8], "flag": None}
    OUT.write_text(json.dumps(result, indent=2), encoding="utf-8")
    raise RuntimeError("no candidate verified as admin")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("base", nargs="?")
    ap.add_argument("--local", action="store_true")
    ap.add_argument("--samples", type=int, default=24)
    ap.add_argument("--scale-bits", default="384,383,385,382,386")
    args = ap.parse_args()
    proc = None
    try:
        if args.local:
            if not DIST.exists():
                raise SystemExit(f"missing extracted app at {DIST}; run extract_workcopy.sh first")
            data_dir = HERE / "crypto-local-data"
            env = os.environ.copy()
            env["FLAG"] = "NHNC{LOCAL_CRYPTO_NONCE_RECOVERY_OK}"
            env["SINGEN_DATA_DIR"] = str(data_dir)
            proc = subprocess.Popen([sys.executable, "app.py"], cwd=DIST, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            base = "http://127.0.0.1:5000/"
            for _ in range(120):
                try:
                    if request(build_opener(), base, "api/info", timeout=2)[0] == 200:
                        break
                except Exception:
                    time.sleep(0.1)
            else:
                raise RuntimeError("local app did not start")
        else:
            if not args.base:
                raise SystemExit("provide base URL or --local")
            base = args.base
        scale_bits = [int(x) for x in args.scale_bits.split(",") if x.strip()]
        exploit(base, args.samples, scale_bits)
    finally:
        if proc is not None:
            proc.terminate()
            try:
                proc.wait(timeout=3)
            except subprocess.TimeoutExpired:
                proc.kill()


if __name__ == "__main__":
    main()
