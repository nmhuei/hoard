#!/usr/bin/env python3
import requests

BASE = "http://challenges.ringzer0ctf.com:10191/"
PATHS = [
    "index.php~", "index.php.bak", "index.php.save", "index.php.swp", ".index.php.swp",
    "index.phps", "index.php.txt", "backup", "backup.zip", "www.zip", "site.zip",
    "VirtualWorld.c", "virt.c", "virt", "run.php", "execute.php", "exec.php",
    ".git/HEAD", ".svn/entries", "phpinfo.php",
    "bootstrap.min.css", "starter-template.css",
]


def main():
    s = requests.Session()
    for path in PATHS:
        try:
            r = s.get(BASE + path, timeout=8)
            kind = r.headers.get("Content-Type", "")
            print(f"{path:20} status={r.status_code} len={len(r.content)} type={kind}")
            if r.status_code == 200 and path not in ("bootstrap.min.css",):
                print(r.text[:1000])
        except Exception as e:
            print(path, "ERR", e)


if __name__ == "__main__":
    main()
