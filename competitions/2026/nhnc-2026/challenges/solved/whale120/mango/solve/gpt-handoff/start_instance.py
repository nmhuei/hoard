#!/usr/bin/env python3
import hashlib
import http.cookiejar
import json
import sys
import time
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import HTTPCookieProcessor, Request, build_opener


BASE = sys.argv[1] if len(sys.argv) > 1 else "https://nhnc-whale.whale-tw.com/"
OUT = Path(__file__).resolve().parent / "instance_state.json"
COOKIE = Path(__file__).resolve().parent / "instancer.cookies"
UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
)


def leading_zero_bits(data: bytes, bits: int) -> bool:
    full, rest = divmod(bits, 8)
    if any(data[i] != 0 for i in range(full)):
        return False
    if rest == 0:
        return True
    return data[full] >> (8 - rest) == 0


def api(opener, method: str, path: str, json_body=None, timeout=90):
    url = urljoin(BASE, path)
    headers = {"accept": "application/json", "user-agent": UA}
    body = None
    if json_body is not None:
        body = json.dumps(json_body).encode()
        headers["content-type"] = "application/json"
    req = Request(url, data=body, headers=headers, method=method)
    try:
        with opener.open(req, timeout=timeout) as r:
            raw = r.read()
            status = r.status
    except Exception as exc:
        raise RuntimeError(f"{method} {path} failed: {exc}") from exc
    try:
        data = json.loads(raw.decode())
    except Exception:
        data = {"raw": raw[:500].decode(errors="replace")}
    if status >= 400:
        raise RuntimeError(f"{method} {path} -> HTTP {status}: {data}")
    return data


def solve_pow(token: str, difficulty: int):
    nonce = 0
    started = time.time()
    while True:
        digest = hashlib.sha256(f"{token}:{nonce}".encode()).digest()
        if leading_zero_bits(digest, difficulty):
            return {"token": token, "nonce": str(nonce), "seconds": time.time() - started}
        nonce += 1


def main():
    jar = http.cookiejar.MozillaCookieJar(str(COOKIE))
    if COOKIE.exists():
        jar.load(ignore_discard=True, ignore_expires=True)
    opener = build_opener(HTTPCookieProcessor(jar))
    health = api(opener, "GET", "/api/health")
    challenges = api(opener, "GET", "/api/challenges")["challenges"]
    instances = api(opener, "GET", "/api/instances")["instances"]
    print("health", health)
    print("instances_before", json.dumps(instances, indent=2))
    print("challenges", json.dumps(challenges, indent=2))
    if instances:
        state = {"base": BASE, "instances": instances, "reused": True}
        OUT.write_text(json.dumps(state, indent=2) + "\n")
        print("reused existing instance")
        print(json.dumps(state, indent=2))
        return
    if not challenges:
        raise RuntimeError("no challenges from instancer")
    challenge_id = challenges[0]["id"]
    pow_challenge = api(opener, "POST", "/api/pow", json_body={"challenge": challenge_id})
    print("pow_challenge", pow_challenge)
    pow_solution = solve_pow(pow_challenge["token"], int(pow_challenge["difficulty_bits"]))
    print("pow_solution", pow_solution)
    create_error = None
    try:
        created = api(opener, "POST", "/api/instances", json_body={
            "challenge": challenge_id,
            "pow": {"token": pow_solution["token"], "nonce": pow_solution["nonce"]},
        }, timeout=150)
        print("created", json.dumps(created, indent=2))
    except Exception as exc:
        create_error = str(exc)
        print("create_error", create_error)
    finally:
        jar.save(ignore_discard=True, ignore_expires=True)
    time.sleep(3)
    instances = api(opener, "GET", "/api/instances")["instances"]
    state = {"base": BASE, "instances": instances, "reused": False, "create_error": create_error}
    OUT.write_text(json.dumps(state, indent=2) + "\n")
    print("instances_after", json.dumps(instances, indent=2))


if __name__ == "__main__":
    main()
