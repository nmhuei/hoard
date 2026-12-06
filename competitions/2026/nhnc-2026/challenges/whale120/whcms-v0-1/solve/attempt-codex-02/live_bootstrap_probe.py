#!/usr/bin/env python3
import argparse
import json
import time
import urllib.parse
import urllib.request
from http.cookiejar import CookieJar


def req(opener, base, path, method="GET", data=None, timeout=10):
    url = urllib.parse.urljoin(base, path)
    body = None
    headers = {"User-Agent": "codex-ctf-bootstrap/1.0"}
    if data is not None:
        body = urllib.parse.urlencode(data).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    r = urllib.request.Request(url, data=body, method=method, headers=headers)
    started = time.time()
    try:
        with opener.open(r, timeout=timeout) as resp:
            raw = resp.read()
            return {
                "url": resp.geturl(),
                "request_url": url,
                "status": resp.status,
                "headers": dict(resp.headers.items()),
                "elapsed_ms": int((time.time() - started) * 1000),
                "body": raw[:20000].decode("utf-8", "replace"),
            }
    except urllib.error.HTTPError as e:
        raw = e.read()
        return {
            "url": url,
            "status": e.code,
            "headers": dict(e.headers.items()),
            "elapsed_ms": int((time.time() - started) * 1000),
            "body": raw[:20000].decode("utf-8", "replace"),
        }
    except Exception as e:
        return {"url": url, "error": type(e).__name__, "message": str(e), "elapsed_ms": int((time.time() - started) * 1000)}


def cookie_list(cj):
    return [{"name": c.name, "value": c.value, "domain": c.domain, "path": c.path} for c in cj]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--out", default="live_bootstrap_probe.json")
    args = ap.parse_args()
    base = args.base if args.base.endswith("/") else args.base + "/"
    candidates = [
        ("reader", "reader"),
        ("reader", "readerpw"),
        ("reader", "password"),
        ("reader", "whcms"),
        ("whale", "whale"),
        ("whale", "whalepw"),
        ("whale", "password"),
        ("admin", "admin"),
        ("admin", "password"),
        ("guest", "guest"),
        ("demo", "demo"),
        ("test", "test"),
    ]
    route_paths = ["register", "signup", "debug", "health", "api", "api/health", "dashboard", "upload", "sign-token"]
    transcript = []

    for path in route_paths:
        cj = CookieJar()
        opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj), urllib.request.HTTPRedirectHandler())
        res = req(opener, base, path)
        res["cookies"] = cookie_list(cj)
        transcript.append({"kind": "route", "path": path, "result": res})
        print(f"route /{path}: {res.get('status', res.get('error'))} final={res.get('url')} setcookies={res['cookies']}")

    for username, password in candidates:
        cj = CookieJar()
        opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj), urllib.request.HTTPRedirectHandler())
        query = urllib.parse.urlencode({"username": username, "password": password})
        login = req(opener, base, "login?" + query, "GET")
        dash = req(opener, base, "dashboard")
        record = {
            "kind": "login",
            "username": username,
            "password": password,
            "login": login,
            "dashboard": dash,
            "cookies": cookie_list(cj),
            "dashboard_has_logout": "logout" in dash.get("body", "").lower(),
            "dashboard_has_realtime": "token" in dash.get("body", "").lower() or "websocket" in dash.get("body", "").lower(),
        }
        transcript.append(record)
        print(f"GET-login {username}:{password}: login={login.get('status', login.get('error'))} final={login.get('url')} dash={dash.get('status', dash.get('error'))} cookies={record['cookies']} auth={record['dashboard_has_logout'] or record['dashboard_has_realtime']}")

    with open(args.out, "w", encoding="utf-8") as f:
        json.dump({"base": base, "transcript": transcript}, f, indent=2, sort_keys=True)


if __name__ == "__main__":
    main()
