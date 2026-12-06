#!/usr/bin/env python3
import argparse
import http.cookiejar
import json
import re
import urllib.error
import urllib.request

BASE = "http://chal4.teagod.tech:6767"


class Client:
    def __init__(self):
        self.jar = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.jar))

    def post_json(self, path, payload, timeout=60):
        data = json.dumps(payload).encode()
        req = urllib.request.Request(
            BASE + path,
            data=data,
            method="POST",
            headers={"Content-Type": "application/json", "User-Agent": "codex-ctf-flag-check/1.0"},
        )
        try:
            with self.opener.open(req, timeout=timeout) as r:
                return r.status, r.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            return e.code, e.read().decode("utf-8", errors="replace")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--token-file", default="/work/.token")
    ap.add_argument("--flag1", required=True)
    ap.add_argument("--flag2", required=True)
    ap.add_argument("--flag3", required=True)
    args = ap.parse_args()

    token = open(args.token_file, "r", encoding="utf-8").read().strip()
    client = Client()
    status, body = client.post_json("/api/auth/login", {"token": token}, timeout=30)
    token = None
    print(f"LOGIN_STATUS {status}")
    if status != 200:
        print(body[:1000])
        return 2
    status, body = client.post_json(
        "/api/flags/check",
        {"flag1": args.flag1, "flag2": args.flag2, "flag3": args.flag3},
        timeout=60,
    )
    print(f"CHECK_STATUS {status}")
    print(body)
    m = re.search(r"NHNC\\{[^\\n\\r}]+\\}", body)
    if m:
        print("FINAL_FLAG", m.group(0))
    return 0 if status == 200 else 1


if __name__ == "__main__":
    raise SystemExit(main())
