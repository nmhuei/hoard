#!/usr/bin/env python3
import json
import urllib.error
import urllib.request

BASE = "http://chal4.teagod.tech:6767"


def request(path, method="GET", payload=None, cookie=None):
    data = None
    headers = {"User-Agent": "codex-ctf-recon/1.0"}
    if payload is not None:
        data = json.dumps(payload).encode()
        headers["Content-Type"] = "application/json"
    if cookie:
        headers["Cookie"] = cookie
    req = urllib.request.Request(BASE + path, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            body = r.read().decode("utf-8", errors="replace")
            return r.status, dict(r.headers.items()), body
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        return e.code, dict(e.headers.items()), body


def show(name, result):
    status, headers, body = result
    print(f"=== {name} ===")
    print(f"status={status}")
    interesting = {k: v for k, v in headers.items() if k.lower() in {"content-type", "set-cookie", "location"}}
    print(f"headers={interesting}")
    print(body[:2000])


def main():
    show("me-no-cookie", request("/api/auth/me"))
    show("solve-no-cookie", request("/api/solve", "POST", {"prompt": "hello"}))
    show("flags-empty", request("/api/flags/check", "POST", {"flag1": "", "flag2": "", "flag3": ""}))
    show("login-empty", request("/api/auth/login", "POST", {"token": ""}))
    show("login-dummy", request("/api/auth/login", "POST", {"token": "dummy"}))


if __name__ == "__main__":
    main()
