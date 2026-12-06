#!/usr/bin/env python3
import json
import urllib.request

USERS = [5223, 646, 2099, 560, 1512]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-user-writeup-api-lookup/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.load(resp)


def main():
    for uid in USERS:
        for suffix in ["", "/100", "/1000"]:
            url = f"https://ringzer0ctf.com/api/user/writeups/{uid}{suffix}"
            print(f"=== {url} ===", flush=True)
            try:
                obj = fetch(url)
            except Exception as exc:
                print(f"error={type(exc).__name__}: {exc}", flush=True)
                continue
            text = json.dumps(obj, indent=2, sort_keys=True)
            for line in text.splitlines():
                if "232" in line or "Pwn232" in line or "Base64 As A Service" in line or "4659" in line:
                    print(line)


if __name__ == "__main__":
    main()
