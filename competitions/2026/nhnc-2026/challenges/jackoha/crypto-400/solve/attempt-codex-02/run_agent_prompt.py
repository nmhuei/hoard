#!/usr/bin/env python3
import argparse
import http.cookiejar
import json
import socket
import time
import urllib.error
import urllib.request
from pathlib import Path


BASE = "http://chal4.teagod.tech:6767"
HERE = Path(__file__).resolve().parent
DEFAULT_TOKEN = HERE.parents[4] / ".token"


class Client:
    def __init__(self):
        self.jar = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.jar))

    def post_json(self, path, payload, timeout=180):
        data = json.dumps(payload).encode()
        req = urllib.request.Request(
            BASE + path,
            data=data,
            method="POST",
            headers={
                "Content-Type": "application/json",
                "User-Agent": "codex-ctf-attempt02-agent-runner/1.0",
            },
        )
        try:
            with self.opener.open(req, timeout=timeout) as r:
                return r.status, r.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            return e.code, e.read().decode("utf-8", errors="replace")


def load_token(path):
    token = Path(path).read_text().strip()
    if not token:
        raise SystemExit("empty token file")
    return token


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("prompt_file")
    ap.add_argument("--token-file", default=str(DEFAULT_TOKEN))
    ap.add_argument("--solve-timeout", type=int, default=180)
    ap.add_argument("--cooldown-retries", type=int, default=3)
    args = ap.parse_args()

    prompt = Path(args.prompt_file).read_text()
    client = Client()
    token = load_token(args.token_file)
    status, body = client.post_json("/api/auth/login", {"token": token}, timeout=30)
    token = None
    print(f"LOGIN_STATUS {status}", flush=True)
    if status != 200:
        print(body[:1000], flush=True)
        return 2

    for attempt in range(args.cooldown_retries + 1):
        try:
            status, body = client.post_json("/api/solve", {"prompt": prompt}, timeout=args.solve_timeout)
        except (TimeoutError, socket.timeout):
            print(f"SOLVE_TIMEOUT {args.solve_timeout}", flush=True)
            return 124
        print(f"SOLVE_STATUS {status}", flush=True)
        try:
            data = json.loads(body)
        except json.JSONDecodeError:
            print(body[:4000], flush=True)
            return 3
        if status == 429 and attempt < args.cooldown_retries:
            detail = data.get("detail", {})
            wait = int(detail.get("retry_after") or detail.get("cooldown_seconds") or 60)
            print(f"COOLDOWN {wait}", flush=True)
            time.sleep(wait + 2)
            continue
        if status != 200:
            print("RESPONSE_START")
            print(json.dumps(data, indent=2, sort_keys=True)[:4000])
            print("RESPONSE_END")
            return 4
        for key in ("exit_code", "agent_steps", "stderr"):
            if data.get(key):
                print(f"{key.upper()} {data[key]}")
        print("STDOUT_START")
        print(data.get("stdout", ""))
        print("STDOUT_END")
        return 0
    return 4


if __name__ == "__main__":
    raise SystemExit(main())
