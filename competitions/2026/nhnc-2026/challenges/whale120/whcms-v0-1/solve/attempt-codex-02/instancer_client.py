#!/usr/bin/env python3
import argparse
import hashlib
import json
import sys
import time
import urllib.parse
import urllib.request
from http.cookiejar import CookieJar


class Client:
    def __init__(self, base):
        self.base = base if base.endswith("/") else base + "/"
        self.cookies = CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.cookies))
        self.opener.addheaders = [("User-Agent", "codex-ctf-instancer/1.0")]

    def request(self, path, method="GET", obj=None, timeout=20):
        url = urllib.parse.urljoin(self.base, path)
        data = None
        headers = {}
        if obj is not None:
            data = json.dumps(obj).encode()
            headers["Content-Type"] = "application/json"
        req = urllib.request.Request(url, data=data, method=method, headers=headers)
        started = time.time()
        try:
            with self.opener.open(req, timeout=timeout) as r:
                raw = r.read()
                text = raw.decode("utf-8", "replace")
                try:
                    parsed = json.loads(text)
                except Exception:
                    parsed = None
                return {
                    "method": method,
                    "url": url,
                    "status": r.status,
                    "headers": dict(r.headers.items()),
                    "elapsed_ms": int((time.time() - started) * 1000),
                    "body": parsed if parsed is not None else text,
                }
        except urllib.error.HTTPError as e:
            raw = e.read()
            text = raw.decode("utf-8", "replace")
            try:
                parsed = json.loads(text)
            except Exception:
                parsed = None
            return {
                "method": method,
                "url": url,
                "status": e.code,
                "headers": dict(e.headers.items()),
                "elapsed_ms": int((time.time() - started) * 1000),
                "body": parsed if parsed is not None else text,
            }
        except Exception as e:
            return {
                "method": method,
                "url": url,
                "error": type(e).__name__,
                "message": str(e),
                "elapsed_ms": int((time.time() - started) * 1000),
            }


def solve_pow(challenge, max_iters=50_000_000):
    token = challenge["token"]
    difficulty = int(challenge.get("difficulty_bits", challenge.get("difficulty", 0)))
    started = time.time()
    for nonce in range(max_iters):
        digest = hashlib.sha256(f"{token}:{nonce}".encode()).hexdigest()
        bits = bin(int(digest, 16))[2:].zfill(256)
        if bits.startswith("0" * difficulty):
            return {"token": token, "nonce": str(nonce), "digest": digest, "elapsed_s": round(time.time() - started, 3)}
    raise RuntimeError(f"no nonce below {max_iters}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="https://nhnc-whale.whale-tw.com/")
    ap.add_argument("--out", default="instancer_state.json")
    ap.add_argument("--start", action="store_true")
    ap.add_argument("--challenge-id")
    args = ap.parse_args()

    c = Client(args.base)
    transcript = []
    for path in ("api/health", "api/challenges", "api/instances"):
        res = c.request(path)
        transcript.append(res)
        print(f"{res.get('method')} {res.get('url')} -> {res.get('status', res.get('error'))}")
        print(json.dumps(res.get("body"), indent=2)[:3000])

    if args.start:
        challenges = next((r["body"].get("challenges", []) for r in transcript if r.get("url", "").endswith("/api/challenges") and isinstance(r.get("body"), dict)), [])
        if args.challenge_id:
            challenge_id = args.challenge_id
        elif len(challenges) == 1:
            challenge_id = challenges[0]["id"]
        else:
            print("Need --challenge-id; candidates:", [x.get("id") for x in challenges], file=sys.stderr)
            return 2
        pow_res = c.request("api/pow", "POST", {"challenge": challenge_id})
        transcript.append(pow_res)
        print(f"GET /api/pow -> {pow_res.get('status', pow_res.get('error'))}")
        print(json.dumps(pow_res.get("body"), indent=2)[:3000])
        if pow_res.get("status") != 200 or not isinstance(pow_res.get("body"), dict):
            print("Cannot start: no pow challenge", file=sys.stderr)
        else:
            solution = solve_pow(pow_res["body"])
            print("pow solution:", solution)
            start_res = c.request("api/instances", "POST", {"challenge": challenge_id, "pow": {"token": solution["token"], "nonce": solution["nonce"]}}, timeout=90)
            start_res["pow_solution"] = solution
            transcript.append(start_res)
            print(f"POST /api/instances -> {start_res.get('status', start_res.get('error'))}")
            print(json.dumps(start_res.get("body"), indent=2)[:3000])
            inst_res = c.request("api/instances")
            transcript.append(inst_res)
            print(f"GET /api/instances -> {inst_res.get('status', inst_res.get('error'))}")
            print(json.dumps(inst_res.get("body"), indent=2)[:3000])

    with open(args.out, "w", encoding="utf-8") as f:
        json.dump({"base": args.base, "transcript": transcript}, f, indent=2, sort_keys=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
