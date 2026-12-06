#!/usr/bin/env python3
import json
import re
import socket
import urllib.request

API = "https://ringzer0ctf.com/api/challenge/writeups/232"
socket.setdefaulttimeout(8)


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-public-profile-lookup/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read().decode("utf-8", "replace"), resp.geturl()


def main():
    data, _ = fetch(API)
    obj = json.loads(data)
    users = {u["user"]["id"]: u["user"]["username"] for u in obj["data"]["users"]}
    writeups = []
    for cat in obj["data"]["categories"]:
        for ch in cat["category"]["challenges"]:
            writeups.extend(w["writeUp"] for w in ch["challenge"].get("writeUps", []))
    for w in writeups:
        uid = w["userId"]
        name = users.get(uid, str(uid))
        url = f"https://ringzer0ctf.com/profile/{uid}/{name}"
        print(f"=== {uid} {name} doc={w['id']} special={w['isSpecialMention']} ===", flush=True)
        try:
            html, final = fetch(url)
        except Exception as exc:
            print(f"error={type(exc).__name__}: {exc}", flush=True)
            continue
        print(f"final={final} len={len(html)}", flush=True)
        needles = [
            r"[^\"'>\s]*Pwn232[^\"'<\s]*",
            r"[^\"'>\s]*232[^\"'<\s]*\.pdf",
            r"/challenges/wu/232/\?doc=\d+",
            r"writeup_[0-9]+\.pdf",
            r"Base64 As A Service.{0,240}",
        ]
        for pat in needles:
            hits = re.findall(pat, html, flags=re.I | re.S)
            if hits:
                print(f"PAT {pat} -> {hits[:8]}", flush=True)


if __name__ == "__main__":
    main()
