#!/usr/bin/env python3
import json
import urllib.parse
import urllib.request


REPOS = [
    ("andrewaeva/RingZer0-CTF-Writeups", "Web"),
]


def gh_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "codex-ctf-repro/1.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode())


def main():
    for repo, path in REPOS:
        url = f"https://api.github.com/repos/{repo}/contents/{urllib.parse.quote(path)}"
        print("===", url, "===")
        items = gh_json(url)
        for item in items:
            name = item["name"]
            if any(s in name.lower() for s in ["facebook", "forget", "time"]):
                print(name, item.get("download_url"))


if __name__ == "__main__":
    main()
