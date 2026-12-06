#!/usr/bin/env python3
import argparse
import http.cookiejar
import json
import socket
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path


BASE = "http://chal4.teagod.tech:6767"
HERE = Path(__file__).resolve().parent
TOKEN_FILE = HERE.parents[4] / ".token"


class Client:
    def __init__(self):
        jar = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))

    def post_json(self, path, payload, timeout):
        data = json.dumps(payload).encode()
        req = urllib.request.Request(
            BASE + path,
            data=data,
            method="POST",
            headers={
                "Content-Type": "application/json",
                "User-Agent": "codex-attempt10-live-relay/1.0",
            },
        )
        try:
            with self.opener.open(req, timeout=timeout) as r:
                return r.status, r.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            return e.code, e.read().decode("utf-8", errors="replace")


def load_jsonish(body):
    try:
        return json.loads(body)
    except json.JSONDecodeError:
        return {"_raw": body}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("prompt_file")
    ap.add_argument("--timeout", type=int, default=240)
    ap.add_argument("--cooldown-retries", type=int, default=3)
    ap.add_argument("--token-file", default=str(TOKEN_FILE))
    args = ap.parse_args()

    prompt = Path(args.prompt_file).read_text()
    token_path = Path(args.token_file)
    token = token_path.read_text().strip()
    if not token:
        raise SystemExit("empty token file")

    client = Client()
    status, body = client.post_json("/api/auth/login", {"token": token}, 30)
    token = None
    print(f"LOGIN_STATUS {status}", flush=True)
    if status != 200:
        print(load_jsonish(body), flush=True)
        return 2

    for attempt in range(args.cooldown_retries + 1):
        try:
            status, body = client.post_json("/api/solve", {"prompt": prompt}, args.timeout)
        except (TimeoutError, socket.timeout):
            print(f"SOLVE_TIMEOUT {args.timeout}", flush=True)
            return 124

        print(f"SOLVE_STATUS {status}", flush=True)
        data = load_jsonish(body)
        if status == 429 and attempt < args.cooldown_retries:
            detail = data.get("detail", {}) if isinstance(data, dict) else {}
            wait = int(detail.get("retry_after") or detail.get("cooldown_seconds") or 60)
            print(f"COOLDOWN {wait}", flush=True)
            time.sleep(wait + 2)
            continue
        if status != 200:
            print("RESPONSE_START")
            print(json.dumps(data, indent=2, sort_keys=True)[:6000])
            print("RESPONSE_END")
            return 4

        if not isinstance(data, dict):
            print(data)
            return 3
        for key in ("exit_code", "agent_steps", "stderr"):
            if data.get(key):
                print(f"{key.upper()} {data[key]}", flush=True)
        print("STDOUT_START")
        print(data.get("stdout", ""), flush=True)
        print("STDOUT_END")
        return 0

    return 4


if __name__ == "__main__":
    sys.exit(main())
