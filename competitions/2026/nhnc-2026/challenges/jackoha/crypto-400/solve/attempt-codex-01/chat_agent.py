#!/usr/bin/env python3
import argparse
import http.cookiejar
import json
import socket
import urllib.error
import urllib.request

BASE = "http://chal4.teagod.tech:6767"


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
            headers={"Content-Type": "application/json", "User-Agent": "codex-ctf-solver/1.0"},
        )
        try:
            with self.opener.open(req, timeout=timeout) as r:
                body = r.read().decode("utf-8", errors="replace")
                return r.status, body
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="replace")
            return e.code, body


def load_token(path):
    token = open(path, "r", encoding="utf-8").read().strip()
    if not token:
        raise SystemExit("empty token")
    return token


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--token-file", default="/work/.token")
    ap.add_argument("--prompt-file", required=True)
    ap.add_argument("--solve-timeout", type=int, default=180)
    args = ap.parse_args()

    prompt = open(args.prompt_file, "r", encoding="utf-8").read()
    client = Client()
    token = load_token(args.token_file)
    status, body = client.post_json("/api/auth/login", {"token": token}, timeout=30)
    token = None
    if status != 200:
        print(f"LOGIN_STATUS {status}")
        print(body[:1000])
        return 2
    try:
        user = json.loads(body).get("user", {})
    except Exception:
        user = {}
    print(f"LOGIN_STATUS {status}")
    print(f"USER {user.get('name') or user.get('username') or user.get('id') or 'ok'}")
    try:
        status, body = client.post_json("/api/solve", {"prompt": prompt}, timeout=args.solve_timeout)
    except TimeoutError:
        print(f"SOLVE_TIMEOUT {args.solve_timeout}")
        return 124
    except socket.timeout:
        print(f"SOLVE_TIMEOUT {args.solve_timeout}")
        return 124
    print(f"SOLVE_STATUS {status}")
    try:
        data = json.loads(body)
    except json.JSONDecodeError:
        print(body[:4000])
        return 3
    if status != 200:
        print("RESPONSE_START")
        print(json.dumps(data, indent=2, sort_keys=True)[:4000])
        print("RESPONSE_END")
        return 4
    for key in ("exit_code", "agent_steps", "stderr"):
        if key in data and data[key]:
            print(f"{key.upper()} {data[key]}")
    print("STDOUT_START")
    print(data.get("stdout", ""))
    print("STDOUT_END")
    return 0 if status == 200 else 4


if __name__ == "__main__":
    raise SystemExit(main())
