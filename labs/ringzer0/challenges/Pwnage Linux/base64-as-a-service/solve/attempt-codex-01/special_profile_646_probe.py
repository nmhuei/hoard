#!/usr/bin/env python3
import re
import urllib.request

URL = "https://ringzer0ctf.com/profile/646/garigouster"


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": "ctf-public-profile-lookup/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        html = resp.read().decode("utf-8", "replace")
    for pat in [
        r"Base64 As A Service.{0,400}",
        r"/challenges/wu/232/\?doc=\d+[^<]{0,120}",
        r"[^\"'>\s]*232[^\"'<\s]*",
        r"[^\"'>\s]*(?:b64|base64|Pwn)[^\"'<\s]*\.(?:py|pdf|txt)",
    ]:
        print(f"=== {pat} ===")
        for hit in re.findall(pat, html, flags=re.I | re.S)[:20]:
            print(hit.replace("\n", "\\n"))


if __name__ == "__main__":
    main()
