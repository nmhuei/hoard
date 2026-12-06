#!/usr/bin/env python3
import http.client
import socket
from urllib.parse import urlencode, urlparse

BASE = "http://challenges.ringzer0ctf.com:10085"

CASES = [
    ("/api.php?facebook", {"xml": "<date>FB_XML</date>"}),
    ("/api.php?facebook", {"url": "http://challenges.ringzer0ctf.com:10085/"}),
    ("/api.php?facebook", {"u": "http://challenges.ringzer0ctf.com:10085/"}),
    ("/api.php?facebook", {"href": "http://challenges.ringzer0ctf.com:10085/"}),
    ("/api.php?fb", {"xml": "<date>FB_XML</date>"}),
    ("/api.php?facebook=1", {"xml": "<date>FB_XML</date>"}),
]


def request(path, fields):
    p = urlparse(BASE)
    body = urlencode(fields)
    c = http.client.HTTPConnection(p.hostname, p.port, timeout=3)
    try:
        c.request("POST", path, body=body, headers={"Content-Type": "application/x-www-form-urlencoded"})
        r = c.getresponse()
        data = r.read().decode("utf-8", "replace")
        return f"status={r.status} len={len(data)} body={data[:500]!r}"
    except (TimeoutError, socket.timeout) as e:
        return f"TIMEOUT {type(e).__name__}"
    except Exception as e:
        return f"ERROR {type(e).__name__}: {e}"
    finally:
        c.close()


def main():
    for path, fields in CASES:
        print(f"=== {path} {fields} ===")
        print(request(path, fields))


if __name__ == "__main__":
    main()
