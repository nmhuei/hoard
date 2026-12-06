#!/usr/bin/env python3
import argparse
import hashlib
import json
import time
from http.cookiejar import CookieJar
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import HTTPCookieProcessor, Request, build_opener

HERE = Path(__file__).resolve().parent
OUT = HERE / "instancer_instance.json"


def request(opener, base, path, method="GET", obj=None):
    data = None
    headers = {"User-Agent": "Mozilla/5.0 Codex NHNC local-solved-client"}
    if obj is not None:
        data = json.dumps(obj).encode()
        headers["Content-Type"] = "application/json"
    req = Request(urljoin(base, path), data=data, headers=headers, method=method)
    resp = opener.open(req, timeout=30)
    body = resp.read().decode("utf-8", "replace")
    return json.loads(body)


def has_leading_zero_bits(digest: bytes, bits: int) -> bool:
    full = bits // 8
    if any(digest[i] for i in range(full)):
        return False
    rest = bits % 8
    return rest == 0 or (digest[full] >> (8 - rest)) == 0


def solve_pow(token: str, difficulty: int):
    nonce = 0
    started = time.time()
    while True:
        digest = hashlib.sha256(f"{token}:{nonce}".encode()).digest()
        if has_leading_zero_bits(digest, difficulty):
            return {"token": token, "nonce": str(nonce), "attempts": nonce + 1, "seconds": time.time() - started}
        nonce += 1
        if nonce % 1000000 == 0:
            rate = nonce / max(0.001, time.time() - started)
            print(f"[instancer] pow attempts={nonce} rate={rate:.0f}/s", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="https://nhnc-whale.whale-tw.com/")
    ap.add_argument("--challenge", default=None)
    args = ap.parse_args()
    base = args.base.rstrip("/") + "/"
    opener = build_opener(HTTPCookieProcessor(CookieJar()))

    health = request(opener, base, "/api/health")
    challenges = request(opener, base, "/api/challenges")["challenges"]
    instances = request(opener, base, "/api/instances")["instances"]
    print("[instancer] health", health)
    print("[instancer] challenges", json.dumps(challenges, indent=2))
    if instances:
        print("[instancer] reusing active instance")
        OUT.write_text(json.dumps({"base": base, "instances": instances, "challenges": challenges}, indent=2), encoding="utf-8")
        print(OUT)
        return

    enabled = [c for c in challenges if c.get("enabled") and c.get("available")]
    if args.challenge:
        enabled = [c for c in enabled if c.get("id") == args.challenge or c.get("name") == args.challenge]
    if not enabled:
        raise RuntimeError("no enabled challenge available")
    challenge = enabled[0]
    pow_chal = request(opener, base, "/api/pow", "POST", {"challenge": challenge["id"]})
    print("[instancer] pow difficulty", pow_chal)
    pow_solution = solve_pow(pow_chal["token"], int(pow_chal["difficulty_bits"]))
    print("[instancer] pow solved", pow_solution)
    request(opener, base, "/api/instances", "POST", {"challenge": challenge["id"], "pow": {"token": pow_solution["token"], "nonce": pow_solution["nonce"]}})
    instances = request(opener, base, "/api/instances")["instances"]
    OUT.write_text(json.dumps({"base": base, "instances": instances, "challenges": challenges, "pow": pow_solution}, indent=2), encoding="utf-8")
    print(json.dumps(instances, indent=2))
    print(OUT)


if __name__ == "__main__":
    main()
