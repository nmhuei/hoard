#!/usr/bin/env python3
import itertools
import requests

BASE = "http://challenges.ringzer0ctf.com:10191/"
NAMES = [
    "index", "run", "exec", "execute", "opcode", "sandbox", "unisandbox",
    "virtualworld", "VirtualWorld", "vm", "api", "submit", "upload", "debug",
    "source", "src", "backup", "old", "test",
]
EXTS = ["", ".php", ".phps", ".txt", ".bak", ".old", "~", ".save", ".inc", ".html"]


def interesting(r, baseline_404):
    if r.status_code not in (403, 404):
        return True
    if r.status_code == 403:
        return True
    if len(r.content) != baseline_404:
        return True
    return False


def main():
    s = requests.Session()
    s.headers["User-Agent"] = "codex-targeted-route-probe"
    baseline = len(s.get(BASE + "definitely-not-a-real-route-ctf-probe", timeout=8).content)
    for name, ext in itertools.product(NAMES, EXTS):
        path = name + ext
        try:
            r = s.get(BASE + path, timeout=8)
        except Exception as e:
            print("ERR", path, e)
            continue
        if interesting(r, baseline):
            print(f"{path:24} status={r.status_code} len={len(r.content)} type={r.headers.get('Content-Type','')}")
            print(r.text[:500].replace("\n", "\\n"))


if __name__ == "__main__":
    main()
