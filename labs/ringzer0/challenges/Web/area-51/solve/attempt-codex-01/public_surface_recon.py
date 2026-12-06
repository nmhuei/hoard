#!/usr/bin/env python3
import json
import re
import urllib.error
import urllib.parse
import urllib.request

URLS = [
    "https://ringzer0ctf.com/api/challenges",
    "https://ringzer0ctf.com/api/challenges/48",
    "https://ringzer0ctf.com/api/challenge/48",
    "https://ringzer0ctf.com/api/challenges/48/details",
    "https://ringzer0ctf.com/api/challenges?search=Area%2051",
    "https://r.jina.ai/http://r.jina.ai/http://https://ringzer0ctf.com/challenges/48",
    "https://r.jina.ai/http://https://ringzer0ctf.com/challenges/48",
    "https://r.jina.ai/http://http://ringzer0ctf.com/challenges/48",
]


def fetch(url: str) -> tuple[int | None, str]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "ctf-solver-public-surface/1.0",
            "Accept": "application/json,text/plain,text/html,*/*",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")
    except Exception as e:
        return None, repr(e)


def summarize(body: str) -> str:
    flags = sorted(set(re.findall(r"FLAG-[A-Za-z0-9_{}\\-]+", body)))
    if flags:
        return "FLAGS=" + ",".join(flags)
    try:
        obj = json.loads(body)
        text = json.dumps(obj, sort_keys=True)[:800]
    except Exception:
        text = re.sub(r"<[^>]+>", " ", body)
        text = re.sub(r"\s+", " ", text).strip()[:800]
    return text


def main() -> int:
    for url in URLS:
        status, body = fetch(url)
        print(f"=== {url} status={status} len={len(body)} ===")
        print(summarize(body))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
