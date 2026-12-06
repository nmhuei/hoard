#!/usr/bin/env python3
import hashlib
import os
import subprocess

import requests

URL = "http://challenges.ringzer0ctf.com:10191/VirtualWorld"
OUT = "solve/attempt-codex-01/VirtualWorld"


def run(cmd):
    print(f"\n$ {' '.join(cmd)}")
    p = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print(p.stdout[:12000])
    return p.returncode


def main():
    r = requests.get(URL, timeout=15)
    print(f"download status={r.status_code} len={len(r.content)}")
    r.raise_for_status()
    with open(OUT, "wb") as f:
        f.write(r.content)
    os.chmod(OUT, 0o755)
    print("sha256", hashlib.sha256(r.content).hexdigest())
    run(["file", OUT])
    run(["strings", "-a", "-n", "4", OUT])
    run(["objdump", "-d", "-M", "intel", OUT])


if __name__ == "__main__":
    main()
