#!/usr/bin/env python3
import json
import urllib.request

URL = "https://ringzer0ctf.com/api/challenge/writeups/232"


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": "ctf-intake-readonly/1.0"})
    with urllib.request.urlopen(req, timeout=12) as resp:
        obj = json.load(resp)
    print(json.dumps(obj, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
