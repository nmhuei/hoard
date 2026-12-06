#!/usr/bin/env python3
import argparse
import http.cookiejar
import json
import re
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

    def post(self, path, payload, timeout=30):
        req = urllib.request.Request(
            BASE + path,
            data=json.dumps(payload).encode(),
            method="POST",
            headers={"Content-Type": "application/json", "User-Agent": "codex-attempt02-flag-check/1.0"},
        )
        try:
            with self.opener.open(req, timeout=timeout) as r:
                return r.status, r.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            return e.code, e.read().decode("utf-8", errors="replace")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--token-file", default=str(DEFAULT_TOKEN))
    ap.add_argument("--flag1", default="")
    ap.add_argument("--flag2", default="")
    ap.add_argument("--flag3", default="")
    args = ap.parse_args()

    token = Path(args.token_file).read_text().strip()
    client = Client()
    status, body = client.post("/api/auth/login", {"token": token})
    token = None
    print("LOGIN", status)
    if status != 200:
        print(body[:1000])
        return 2
    status, body = client.post("/api/flags/check", {"flag1": args.flag1, "flag2": args.flag2, "flag3": args.flag3})
    print("CHECK", status)
    print(body)
    m = re.search(r"NHNC\{[^}\r\n]+\}", body)
    if m:
        print("FINAL_OR_STAGE", m.group(0))
    return 0 if status == 200 else 1


if __name__ == "__main__":
    raise SystemExit(main())
