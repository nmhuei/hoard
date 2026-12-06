#!/usr/bin/env python3
import json
import re
import urllib.parse
import urllib.error
import urllib.request

TARGET = "http://challenges.ringzer0ctf.com:10085/"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "codex-ctf-repro/1.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        body = r.read()
        return r.status, dict(r.headers), body


def post_empty(url):
    data = b""
    req = urllib.request.Request(url, data=data, headers={"User-Agent": "codex-ctf-repro/1.0"}, method="POST")
    with urllib.request.urlopen(req, timeout=15) as r:
        body = r.read()
        return r.status, dict(r.headers), body


def main():
    urls = [
        "https://graph.facebook.com/?id=" + urllib.parse.quote(TARGET, safe=""),
        "https://graph.facebook.com/v2.9/?id=" + urllib.parse.quote(TARGET, safe=""),
        "https://graph.facebook.com/v2.11/?id=" + urllib.parse.quote(TARGET, safe=""),
        "https://www.facebook.com/sharer/sharer.php?u=" + urllib.parse.quote(TARGET, safe=""),
        "https://www.facebook.com/plugins/like.php?href=" + urllib.parse.quote(TARGET, safe=""),
        "https://developers.facebook.com/tools/debug/echo/?q=" + urllib.parse.quote(TARGET, safe=""),
        "https://developers.facebook.com/tools/debug/echo/?q=" + urllib.parse.quote(TARGET.rstrip("/"), safe=""),
    ]
    for url in urls:
        print("===", url, "===")
        try:
            status, headers, body = fetch(url)
            text = body.decode("utf-8", "replace")
            print("status", status, "ct", headers.get("Content-Type"), "len", len(body))
            print(text[:4000])
            print("flags", re.findall(r"FLAG-[A-Za-z0-9_{}\\-]+", text))
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace")
            print("HTTP_ERROR", e.code, body[:4000])
        except Exception as e:
            print("ERROR", repr(e))
    for url in [
        "https://graph.facebook.com/?scrape=true&id=" + urllib.parse.quote(TARGET, safe=""),
        "https://graph.facebook.com/v2.11/?scrape=true&id=" + urllib.parse.quote(TARGET, safe=""),
    ]:
        print("=== POST", url, "===")
        try:
            status, headers, body = post_empty(url)
            text = body.decode("utf-8", "replace")
            print("status", status, "ct", headers.get("Content-Type"), "len", len(body))
            print(text[:4000])
            print("flags", re.findall(r"FLAG-[A-Za-z0-9_{}\\-]+", text))
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace")
            print("HTTP_ERROR", e.code, body[:4000])
        except Exception as e:
            print("ERROR", repr(e))


if __name__ == "__main__":
    main()
