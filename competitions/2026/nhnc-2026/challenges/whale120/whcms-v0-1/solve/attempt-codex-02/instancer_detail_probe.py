#!/usr/bin/env python3
import argparse
import json
import urllib.parse
import urllib.request
from http.cookiejar import CookieJar


def req(opener, base, path, method="GET", cookie=None):
    url = urllib.parse.urljoin(base, path)
    headers = {"User-Agent": "codex-ctf-instancer-detail/1.0"}
    if cookie:
        headers["Cookie"] = cookie
    r = urllib.request.Request(url, method=method, headers=headers)
    try:
        with opener.open(r, timeout=12) as resp:
            raw = resp.read()
            text = raw[:50000].decode("utf-8", "replace")
            try:
                body = json.loads(text)
            except Exception:
                body = text
            return {"method": method, "url": url, "status": resp.status, "headers": dict(resp.headers.items()), "body": body}
    except urllib.error.HTTPError as e:
        raw = e.read()
        text = raw[:50000].decode("utf-8", "replace")
        try:
            body = json.loads(text)
        except Exception:
            body = text
        return {"method": method, "url": url, "status": e.code, "headers": dict(e.headers.items()), "body": body}
    except Exception as e:
        return {"method": method, "url": url, "error": type(e).__name__, "message": str(e)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="https://nhnc-whale.whale-tw.com/")
    ap.add_argument("--instance-id", required=True)
    ap.add_argument("--cookie", default="")
    ap.add_argument("--out", default="instancer_detail_probe.json")
    args = ap.parse_args()
    base = args.base if args.base.endswith("/") else args.base + "/"
    iid = urllib.parse.quote(args.instance_id, safe="")
    paths = [
        f"api/instances/{iid}",
        f"api/instances/{iid}/logs",
        f"api/instances/{iid}/log",
        f"api/instances/{iid}/stdout",
        f"api/instances/{iid}/stderr",
        f"api/instances/{iid}/status",
        f"api/instances/{iid}/env",
        f"api/instances/{iid}/credentials",
        f"api/instances/{iid}/secrets",
        f"api/instances/{iid}/files",
    ]
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(CookieJar()))
    transcript = []
    for path in paths:
        res = req(opener, base, path, cookie=args.cookie)
        transcript.append(res)
        body = res.get("body")
        preview = json.dumps(body, indent=2)[:400] if not isinstance(body, str) else body[:400]
        print(f"{res['method']} /{path} -> {res.get('status', res.get('error'))} {preview!r}")
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump({"base": base, "instance_id": args.instance_id, "transcript": transcript}, f, indent=2, sort_keys=True)


if __name__ == "__main__":
    main()
