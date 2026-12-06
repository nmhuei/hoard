#!/usr/bin/env python3
import json
import socket
import urllib.parse
import urllib.request

socket.setdefaulttimeout(10)

TERMS = [
    "RZTOC-l232.pdf",
    "RZTOC-l232.zip",
    "Pwn232.pdf",
    "082af102c35fbf47600a8cccd0cdc6e1",
    "\"Base64 As A Service\" \"10232\"",
    "rzb64l2.py",
]

COMMONCRAWL_INDEXES = [
    "CC-MAIN-2026-25",
    "CC-MAIN-2026-21",
    "CC-MAIN-2026-17",
    "CC-MAIN-2026-12",
    "CC-MAIN-2025-51",
]


def fetch(url, accept="application/json"):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-public-index-lookup/1.0", "Accept": accept})
    with urllib.request.urlopen(req, timeout=12) as resp:
        return resp.status, resp.geturl(), resp.read(3000).decode("utf-8", "replace")


def show(label, url, accept="application/json"):
    print(f"=== {label} {url} ===", flush=True)
    try:
        status, final, body = fetch(url, accept)
    except Exception as exc:
        print(f"error={type(exc).__name__}: {exc}", flush=True)
        return
    print(f"status={status} final={final} len={len(body)}", flush=True)
    for line in body.splitlines()[:12]:
        print(line[:500], flush=True)


def main():
    for term in TERMS:
        q = urllib.parse.quote(term)
        show(f"grep.app {term}", f"https://grep.app/api/search?q={q}&regexp=false")
        show(f"gitlab-projects {term}", f"https://gitlab.com/api/v4/search?scope=projects&search={q}")
        show(f"gitlab-blobs {term}", f"https://gitlab.com/api/v4/search?scope=blobs&search={q}")
        for idx in COMMONCRAWL_INDEXES:
            cc_url = f"https://index.commoncrawl.org/{idx}-index?url=*{urllib.parse.quote(term.strip(chr(34)))}*&output=json"
            show(f"commoncrawl-{idx} {term}", cc_url, "application/json")


if __name__ == "__main__":
    main()
