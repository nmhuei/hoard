#!/usr/bin/env python3
import hashlib
import json
import urllib.error
import urllib.request


BASE = "http://chal4.teagod.tech:6767"


def request(path, method="GET", payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    headers = {"User-Agent": "codex-attempt10-light-inspect/1.0"}
    if payload is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(BASE + path, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            body = r.read()
            return r.status, dict(r.headers.items()), body
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers.items()), e.read()


def show(label, result):
    status, headers, body = result
    ctype = headers.get("Content-Type", "")
    print(f"LIGHT10 {label} status={status} ctype={ctype} len={len(body)} sha256={hashlib.sha256(body).hexdigest()}")
    text = body.decode("utf-8", errors="replace")
    print("LIGHT10_BODY_BEGIN")
    print(text[:1200].replace("\n", "\\n"))
    print("LIGHT10_BODY_END")


def main():
    show("root", request("/"))
    show("auth-me-no-cookie", request("/api/auth/me"))
    show("flags-empty-no-cookie", request("/api/flags/check", "POST", {"flag1": "", "flag2": "", "flag3": ""}))


if __name__ == "__main__":
    main()
