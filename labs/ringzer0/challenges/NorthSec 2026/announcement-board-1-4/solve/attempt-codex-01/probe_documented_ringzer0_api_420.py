#!/usr/bin/env python3
import json
import urllib.request

URLS = [
    "https://ringzer0ctf.com/api/challenge/info/420",
    "https://ringzer0ctf.com/api/challenge/users/420",
    "https://ringzer0ctf.com/api/challenge/writeups/420",
    "https://ringzer0ctf.com/api/challenge/writeups/420/10",
    "https://ringzer0ctf.com/api/user/info/39313",
    "https://ringzer0ctf.com/api/user/writeups/39313",
]


def main() -> None:
    for url in URLS:
        print(f"=== {url}")
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "ctf-recon"})
            with urllib.request.urlopen(req, timeout=20) as r:
                body = r.read(6000).decode("utf-8", "replace")
                print("status", r.status, "final", r.geturl())
                try:
                    parsed = json.loads(body)
                    print(json.dumps(parsed, indent=2)[:6000])
                except Exception:
                    print(body[:2000])
        except Exception as exc:
            print("ERR", repr(exc))


if __name__ == "__main__":
    main()
