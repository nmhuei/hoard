#!/usr/bin/env python3
import json
import urllib.request


BASE = "https://api.github.com/repos/alirezaomidi/ctf/contents/ringzer0team/steganography/sig-id-level-2"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-public-recon/1.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode("utf-8", "replace")


def main():
    data = json.loads(get(BASE))
    print(f"ITEMS {len(data)}")
    for item in data:
        print(f"{item['type']} {item['name']} size={item.get('size')} raw={item.get('download_url')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
