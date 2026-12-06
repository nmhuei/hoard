#!/usr/bin/env python3
import json
import re
import urllib.request

BASE = "https://api.github.com"
REPOS = [
    "RingZer0CTF/incus-track-deployment",
    "RingZer0CTF/ringzer0CTF",
    "RingZer0CTF/pyincus",
]
TERMS = [
    "announcement",
    "board",
    "spawn2pwn",
    "track",
    "availableTrack",
    "wireguard",
    "incus",
    "northsec",
    "14",
]


def get_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-recon"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())


def get_text(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-recon"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", "replace")


def walk(repo: str, path: str = ""):
    url = f"{BASE}/repos/{repo}/contents/{path}"
    try:
        data = get_json(url)
    except Exception as exc:
        print(f"ERR {repo}/{path}: {exc}")
        return
    if isinstance(data, dict):
        data = [data]
    for item in data:
        typ = item.get("type")
        ipath = item.get("path", "")
        if typ == "dir":
            if len(ipath.split("/")) < 5:
                yield from walk(repo, ipath)
        elif typ == "file":
            yield item


def main() -> None:
    for repo in REPOS:
        print(f"=== REPO {repo}")
        for item in walk(repo):
            path = item.get("path", "")
            if item.get("size", 0) > 250_000:
                continue
            if not re.search(r"\.(py|md|ya?ml|json|toml|sh|txt|env|ini|cfg)$|Dockerfile|README", path, re.I):
                continue
            try:
                text = get_text(item["download_url"])
            except Exception as exc:
                print(f"READ_ERR {path}: {exc}")
                continue
            hits = []
            low = text.lower()
            for term in TERMS:
                if term.lower() in low:
                    hits.append(term)
            if hits:
                print(f"-- {path} hits={','.join(hits)}")
                lines = text.splitlines()
                for i, line in enumerate(lines, 1):
                    if any(term.lower() in line.lower() for term in TERMS):
                        print(f"{i}: {line[:220]}")


if __name__ == "__main__":
    main()
