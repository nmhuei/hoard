#!/usr/bin/env python3
import html
import json
import os
import re
import subprocess
import urllib.request

BASE = "https://ringzer0ctf.com"
UA = {"User-Agent": "ctf-solve-readonly/1.0"}
ROOT = "/Users/jeromequeck/CTF"


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", "replace")


def api(path):
    return json.loads(get(BASE + path))


def strip_tags(s):
    s = re.sub(r"<script.*?</script>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


data = api("/api/challenge/writeups/300/100")
users = {u["user"]["id"]: u["user"]["username"] for u in data["data"]["users"]}
writeups = data["data"]["categories"][0]["category"]["challenges"][0]["challenge"]["writeUps"]
print("WRITEUPS")
for row in writeups:
    w = row["writeUp"]
    uid = w["userId"]
    print(f"doc={w['id']} user={uid}:{users.get(uid)} special={w['isSpecialMention']} received={w['receivedTime']}")

print("\nPROFILE_LINK_CONTEXT")
for uid, username in users.items():
    page = get(f"{BASE}/profile/{uid}/{username}")
    text = strip_tags(page)
    m = re.search(r"Cryptography\s+Let's Play Scrabble!\s+ch300\.\w+", text)
    if m:
        print(f"{username}: {m.group(0)}")
    else:
        links = re.findall(r'href="([^"]*wu/300[^"]*)">([^<]+)', page)
        if links:
            print(f"{username}: {links}")

print("\nLOCAL_ARTIFACT_HITS")
patterns = [
    "Let.s Play Scrabble",
    "44479a2a71d33c7db1e676fb39d0ec1a",
    "ch300.py",
    "doc=10163",
    "challenge 300",
]
for pat in patterns:
    print(f"-- {pat}")
    cmd = [
        "rg",
        "-n",
        "-i",
        pat,
        ROOT,
        "-g",
        "!**/.git/**",
        "-g",
        "!**/__pycache__/**",
    ]
    try:
        out = subprocess.check_output(cmd, text=True, stderr=subprocess.STDOUT, timeout=20)
    except subprocess.CalledProcessError as e:
        out = e.output
    except subprocess.TimeoutExpired:
        out = "[timeout]\n"
    lines = [ln for ln in out.splitlines() if "attempt-codex-01/session.log" not in ln]
    print("\n".join(lines[:50]) if lines else "(none)")
