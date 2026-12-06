#!/usr/bin/env python3
import http.client
from urllib.parse import urlparse

BASE = "http://challenges.ringzer0ctf.com:10085/"


def get(path="/", headers=None):
    headers = headers or {}
    p = urlparse(BASE)
    c = http.client.HTTPConnection(p.hostname, p.port, timeout=10)
    c.request("GET", path, headers=headers)
    r = c.getresponse()
    b = r.read()
    print(f"--- GET {path} {headers} -> {r.status}")
    for k, v in r.getheaders():
        print(f"{k}: {v}")
    print()
    print(b.decode("utf-8", "replace"))
    c.close()


if __name__ == "__main__":
    get("/")
