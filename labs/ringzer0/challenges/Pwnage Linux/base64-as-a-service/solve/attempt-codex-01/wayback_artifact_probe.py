#!/usr/bin/env python3
import json
import socket
import urllib.parse
import urllib.request

socket.setdefaulttimeout(8)

TARGETS = [
    "https://ringzer0ctf.com/challenges/232",
    "https://ringzer0ctf.com/challenges/232/download",
    "https://ringzer0ctf.com/challenges/232/download/082af102c35fbf47600a8cccd0cdc6e1.zip",
    "https://ringzer0ctf.com/files/082af102c35fbf47600a8cccd0cdc6e1.zip",
    "https://ringzer0ctf.com/download/082af102c35fbf47600a8cccd0cdc6e1.zip",
    "https://ringzer0ctf.com/d/082af102c35fbf47600a8cccd0cdc6e1.zip",
    "https://ringzer0ctf.com/challenges/wu/232/?doc=4659",
    "https://ringzer0ctf.com/writeups/Pwn232.pdf",
    "https://ringzer0ctf.com/writeups/writeup_232.pdf",
]


def cdx(url):
    params = {
        "url": url,
        "output": "json",
        "fl": "timestamp,original,statuscode,mimetype,digest,length",
        "filter": "statuscode:200",
        "collapse": "digest",
    }
    api = "https://web.archive.org/cdx?%s" % urllib.parse.urlencode(params)
    req = urllib.request.Request(api, headers={"User-Agent": "ctf-archive-lookup/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = resp.read()
    if not data.strip():
        return []
    rows = json.loads(data)
    if rows and rows[0] == ["timestamp", "original", "statuscode", "mimetype", "digest", "length"]:
        rows = rows[1:]
    return rows


def main():
    for target in TARGETS:
        print(f"=== {target} ===", flush=True)
        try:
            rows = cdx(target)
        except Exception as exc:
            print(f"error={type(exc).__name__}: {exc}", flush=True)
            continue
        if not rows:
            print("no archived 200 captures", flush=True)
            continue
        for row in rows[:10]:
            ts, original, status, mimetype, digest, length = row
            replay = f"https://web.archive.org/web/{ts}id_/{original}"
            print(f"{ts} status={status} type={mimetype} len={length} digest={digest} replay={replay}", flush=True)


if __name__ == "__main__":
    main()
