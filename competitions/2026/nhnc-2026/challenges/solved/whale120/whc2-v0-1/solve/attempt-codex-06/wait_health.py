#!/usr/bin/env python3
import json
import os
import subprocess
import time

BASE = "https://c2-www-web-where.whale-tw.com"
OUT = os.path.join(os.path.dirname(__file__), "wait_health.jsonl")


def check():
    cmd = [
        "curl",
        "-skS",
        "--http1.1",
        "-m",
        "8",
        "-w",
        "\n%{http_code}\n",
        BASE + "/download",
    ]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    lines = p.stdout.splitlines()
    status = None
    if lines:
        try:
            status = int(lines[-1])
        except Exception:
            pass
    body = b"\n".join(lines[:-1]) if lines else b""
    return {
        "ts": int(time.time()),
        "returncode": p.returncode,
        "status": status,
        "body": body[:300].decode("utf-8", "replace"),
        "stderr": p.stderr.decode("utf-8", "replace")[:300],
    }


def main():
    deadline = time.time() + 16 * 60
    while True:
        r = check()
        with open(OUT, "a") as f:
            f.write(json.dumps(r) + "\n")
        print(json.dumps(r), flush=True)
        if r["status"] == 200 and "status.txt" in r["body"]:
            return
        if time.time() > deadline:
            raise SystemExit(124)
        time.sleep(20)


if __name__ == "__main__":
    main()
