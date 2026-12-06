#!/usr/bin/env python3
import http.client
from urllib.parse import urlencode, urlparse

BASE = "http://challenges.ringzer0ctf.com:10085"

PATHS = [
    "/api.php?xml",
    "/api.php?source",
    "/api.php?debug",
    "/api.php?show",
    "/api.php?test",
    "/api.php?xml=1",
    "/api.php?xml=true",
    "/api.php?date",
    "/api.php?time",
    "/api.php?flag",
    "/api.php?facebook",
    "/api.php?fb",
]

FIELDS = [
    {"xml": "<date>FIELD_XML</date>"},
    {"date": "FIELD_DATE"},
    {"time": "FIELD_TIME"},
    {"data": "<date>FIELD_DATA</date>"},
    {"input": "<date>FIELD_INPUT</date>"},
    {"url": "http://example.com/"},
]


def request(method, path, fields=None):
    p = urlparse(BASE)
    body = None
    headers = {}
    if fields is not None:
        body = urlencode(fields)
        headers = {"Content-Type": "application/x-www-form-urlencoded"}
    c = http.client.HTTPConnection(p.hostname, p.port, timeout=8)
    c.request(method, path, body=body, headers=headers)
    r = c.getresponse()
    data = r.read().decode("utf-8", "replace")
    c.close()
    return r.status, data


def main():
    for path in PATHS:
        status, data = request("GET", path)
        print(f"GET {path} -> {status} len={len(data)} {data[:200]!r}")
    for path in PATHS:
        for fields in FIELDS:
            status, data = request("POST", path, fields)
            if data:
                print(f"POST {path} {fields} -> {status} len={len(data)} {data[:500]!r}")


if __name__ == "__main__":
    main()
