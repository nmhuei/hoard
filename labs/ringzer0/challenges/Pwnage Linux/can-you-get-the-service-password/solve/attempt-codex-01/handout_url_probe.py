#!/usr/bin/env python3
import urllib.error
import urllib.request

BASES = [
    "https://ringzer0ctf.com/files/06ca482245c6435f2b13ee56e19762e5.zip",
    "https://ringzer0ctf.com/download/06ca482245c6435f2b13ee56e19762e5.zip",
    "https://ringzer0ctf.com/challenges/109/download",
    "https://ringzer0ctf.com/challenges/109/06ca482245c6435f2b13ee56e19762e5.zip",
]

for url in BASES:
    req = urllib.request.Request(url, method="GET", headers={"User-Agent": "ctf-workspace-readonly-intake"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            data = r.read(16)
            print(f"{url} status={r.status} type={r.headers.get('Content-Type')} len={r.headers.get('Content-Length')} first16={data!r}")
    except urllib.error.HTTPError as e:
        print(f"{url} HTTP {e.code} location={e.headers.get('Location')} type={e.headers.get('Content-Type')}")
    except Exception as e:
        print(f"{url} {type(e).__name__}: {e}")
