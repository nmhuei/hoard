#!/usr/bin/env python3
import http.cookiejar
import json
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import HTTPCookieProcessor, Request, build_opener

BASE = "https://nhnc-whale.whale-tw.com/"
ROOT = Path(__file__).resolve().parent
COOKIE = ROOT / "instancer.cookies"
UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
)


def api(opener, method, path):
    req = Request(urljoin(BASE, path), method=method, headers={"user-agent": UA, "accept": "application/json"})
    with opener.open(req, timeout=60) as r:
        raw = r.read()
    return json.loads(raw.decode() or "{}")


def main():
    jar = http.cookiejar.MozillaCookieJar(str(COOKIE))
    jar.load(ignore_discard=True, ignore_expires=True)
    opener = build_opener(HTTPCookieProcessor(jar))
    instances = api(opener, "GET", "/api/instances").get("instances", [])
    print("instances", json.dumps(instances, indent=2))
    for inst in instances:
        print("stopping", inst["id"])
        try:
            print(api(opener, "DELETE", f"/api/instances/{inst['id']}"))
        except Exception as exc:
            print("stop_error", exc)
    print("after", json.dumps(api(opener, "GET", "/api/instances"), indent=2))


if __name__ == "__main__":
    main()
