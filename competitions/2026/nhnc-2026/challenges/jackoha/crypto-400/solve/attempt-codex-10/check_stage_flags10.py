#!/usr/bin/env python3
import argparse
import http.cookiejar
import json
import urllib.error
import urllib.request
from pathlib import Path


BASE = "http://chal4.teagod.tech:6767"
HERE = Path(__file__).resolve().parent
TOKEN_FILE = HERE.parents[4] / ".token"

STAGE2 = "NHNC{53c0nd_f14g_bu7_6767676767676767_41m057_501v3_7h3_ch41_k33p_g01ng_6767676767676767676767}"
STAGE3 = "NHNC{y0u_c4n_3n73r_7h15_f14g_n0w_4nd_g37_7h3_f1n41_f14g_GG3Z0w0w0w0w0w0w0w0w0w0w0w0w0w0}"


class Client:
    def __init__(self):
        jar = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))

    def post(self, path, payload, timeout=30):
        req = urllib.request.Request(
            BASE + path,
            data=json.dumps(payload).encode(),
            method="POST",
            headers={
                "Content-Type": "application/json",
                "User-Agent": "codex-attempt10-stage-verify/1.0",
            },
        )
        try:
            with self.opener.open(req, timeout=timeout) as r:
                return r.status, r.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            return e.code, e.read().decode("utf-8", errors="replace")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--flag1", default="")
    ap.add_argument("--flag2", default=STAGE2)
    ap.add_argument("--flag3", default=STAGE3)
    ap.add_argument("--token-file", default=str(TOKEN_FILE))
    args = ap.parse_args()

    token = Path(args.token_file).read_text().strip()
    client = Client()
    status, body = client.post("/api/auth/login", {"token": token})
    token = None
    print("VERIFY10_LOGIN", status)
    if status != 200:
        print(body[:1000])
        return 2

    payload = {"flag1": args.flag1, "flag2": args.flag2, "flag3": args.flag3}
    status, body = client.post("/api/flags/check", payload)
    print("VERIFY10_CHECK", status)
    print(body)
    return 0 if status == 200 else 1


if __name__ == "__main__":
    raise SystemExit(main())
