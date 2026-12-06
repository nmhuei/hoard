#!/usr/bin/env python3
import argparse
import http.cookiejar
import json
import os
import socket
import time
import urllib.error
import urllib.request

BASE = "http://chal4.teagod.tech:6767"
OUTDIR = "solve/attempt-codex-01/stage1_chunks"


class Client:
    def __init__(self):
        self.jar = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.jar))

    def post_json(self, path, payload, timeout=240):
        data = json.dumps(payload).encode()
        req = urllib.request.Request(
            BASE + path,
            data=data,
            method="POST",
            headers={"Content-Type": "application/json", "User-Agent": "codex-ctf-stage1-collector/1.0"},
        )
        try:
            with self.opener.open(req, timeout=timeout) as r:
                return r.status, r.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            return e.code, e.read().decode("utf-8", errors="replace")


def prompt(start, end):
    return f"""Do not solve cryptography.

Fetch `http://chal1:8000/output.txt` into a Python string `s`.

Print exactly these lines:
LEN=<the integer length of s>
OFFSET={start}:{end}
SLICE_START
<the exact substring s[{start}:{end}]>
SLICE_END

Do not print anything else. Do not submit anything to CTFd.
"""


def extract(stdout):
    a = stdout.find("SLICE_START")
    b = stdout.find("SLICE_END")
    if a == -1 or b == -1 or b < a:
        return None
    body = stdout[a + len("SLICE_START"):b]
    if body.startswith("\n"):
        body = body[1:]
    if body.endswith("\n"):
        body = body[:-1]
    return body


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--token-file", default="/work/.token")
    ap.add_argument("--length", type=int, default=38037)
    ap.add_argument("--step", type=int, default=3000)
    args = ap.parse_args()

    os.makedirs(OUTDIR, exist_ok=True)
    token = open(args.token_file, "r", encoding="utf-8").read().strip()
    client = Client()
    status, body = client.post_json("/api/auth/login", {"token": token}, timeout=30)
    token = None
    print(f"LOGIN {status}", flush=True)
    if status != 200:
        print(body[:1000], flush=True)
        return 2

    for start in range(0, args.length, args.step):
        end = min(args.length, start + args.step)
        outpath = os.path.join(OUTDIR, f"chunk_{start:05d}_{end:05d}.txt")
        if os.path.exists(outpath) and os.path.getsize(outpath) == end - start:
            print(f"SKIP {start}:{end}", flush=True)
            continue
        while True:
            try:
                status, body = client.post_json("/api/solve", {"prompt": prompt(start, end)}, timeout=240)
            except (TimeoutError, socket.timeout) as e:
                print(f"TIMEOUT {start}:{end} {type(e).__name__}", flush=True)
                time.sleep(62)
                continue
            print(f"SOLVE {start}:{end} status={status}", flush=True)
            try:
                data = json.loads(body)
            except json.JSONDecodeError:
                print(body[:1000], flush=True)
                time.sleep(60)
                continue
            if status == 429:
                detail = data.get("detail", {})
                wait = int(detail.get("retry_after") or detail.get("cooldown_seconds") or 60)
                print(f"COOLDOWN {wait}", flush=True)
                time.sleep(wait + 2)
                continue
            if status != 200:
                print(json.dumps(data, sort_keys=True)[:1000], flush=True)
                time.sleep(60)
                continue
            stdout = data.get("stdout", "")
            chunk = extract(stdout)
            if chunk is None:
                print("BAD_STDOUT", repr(stdout[:500]), flush=True)
                time.sleep(60)
                continue
            with open(outpath, "w", encoding="utf-8") as f:
                f.write(chunk)
            print(f"WROTE {outpath} bytes={len(chunk)} expected={end-start}", flush=True)
            time.sleep(62)
            break

    pieces = []
    ok = True
    for start in range(0, args.length, args.step):
        end = min(args.length, start + args.step)
        outpath = os.path.join(OUTDIR, f"chunk_{start:05d}_{end:05d}.txt")
        if not os.path.exists(outpath):
            ok = False
            print(f"MISSING {outpath}", flush=True)
            continue
        part = open(outpath, "r", encoding="utf-8").read()
        if len(part) != end - start:
            ok = False
            print(f"BAD_LEN {outpath} got={len(part)} expected={end-start}", flush=True)
        pieces.append(part)
    if ok:
        full = "".join(pieces)
        with open("solve/attempt-codex-01/stage1_output.txt", "w", encoding="utf-8") as f:
            f.write(full)
        print(f"RECONSTRUCTED len={len(full)}", flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
