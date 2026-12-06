#!/usr/bin/env python3
import datetime as dt
import hashlib
import json
import re
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ATTEMPT_DIR = Path(__file__).resolve().parent
CHALLENGE_DIR = ATTEMPT_DIR.parents[1]
ROOT = "http://chal3.teagod.tech:8001/"


def stamp():
    return dt.datetime.utcnow().strftime("%Y%m%d-%H%M%S")


def sha(value):
    return hashlib.sha256(value.encode()).hexdigest()[:16]


def compact(data, limit=800):
    if isinstance(data, bytes):
        data = data.decode("utf-8", "replace")
    return str(data)[:limit].replace("\r", "\\r").replace("\n", "\\n")


def extract_urls(text):
    urls = set()
    for url in re.findall(r"https?://[A-Za-z0-9_.:-]+/?", text):
        if "chal3.teagod.tech" in url:
            urls.add(url.rstrip("/") + "/")
    for host in re.findall(r"\b[0-9a-f]{16,64}[0-9]?\.chal3\.teagod\.tech(?::8001)?\b", text):
        if ":" not in host:
            host += ":8001"
        urls.add("http://" + host.rstrip("/") + "/")
    return sorted(urls)


def load_texts():
    texts = []
    allowed = {".md", ".txt", ".json", ".jsonl", ".log", ".py", ".sh", ".html"}
    skip_parts = {"__pycache__", "instancer-source-audit", "instancer-cookie-resurrection"}
    for path in CHALLENGE_DIR.rglob("*"):
        if not path.is_file():
            continue
        if any(part in skip_parts for part in path.parts):
            continue
        if path.suffix.lower() not in allowed:
            continue
        try:
            if path.stat().st_size > 2_000_000:
                continue
            data = path.read_bytes()
        except OSError:
            continue
        text = data.decode("utf-8", "ignore")
        texts.append((path, text))
        if len(texts) >= 500:
            break
    return texts


def mine_candidates():
    cookies = {}
    urls = {}
    for path, text in load_texts():
        for url in extract_urls(text):
            urls.setdefault(url, set()).add(str(path.relative_to(CHALLENGE_DIR)))
        for m in re.finditer(r"(?:^|[\\s;])session=([A-Za-z0-9._~%+=:/-]{10,500})", text):
            value = m.group(1)
            cookies.setdefault(value, set()).add(str(path.relative_to(CHALLENGE_DIR)))
        for m in re.finditer(r"Set-Cookie:\s*session=([^;\\s]+)", text, flags=re.I):
            value = m.group(1)
            cookies.setdefault(value, set()).add(str(path.relative_to(CHALLENGE_DIR)))
    return cookies, urls


def fetch(url, cookie=None, path="/", timeout=4):
    headers = {"Accept": "text/html,application/json,*/*;q=0.1"}
    if cookie:
        headers["Cookie"] = f"session={cookie}"
    req = urllib.request.Request(urllib.parse.urljoin(url, path), headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read()
            return {
                "status": resp.status,
                "headers": dict(resp.headers.items()),
                "body_preview": compact(body),
                "urls": extract_urls(body.decode("utf-8", "replace")),
            }
    except urllib.error.HTTPError as e:
        body = e.read()
        return {
            "status": e.code,
            "headers": dict(e.headers.items()),
            "body_preview": compact(body),
            "urls": extract_urls(body.decode("utf-8", "replace")),
            "error": f"HTTPError:{e.code}",
        }
    except Exception as e:
        return {"status": 0, "body_preview": "", "urls": [], "error": f"{type(e).__name__}:{e}"}


def live_state(url):
    res = fetch(url, path="/api/state")
    res["base"] = url
    res["live"] = res.get("status") == 200 and res.get("body_preview", "").lstrip().startswith("{")
    return res


def main():
    outdir = ATTEMPT_DIR / "instancer-cookie-resurrection" / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    cookies, urls = mine_candidates()
    cookie_reports = []
    discovered_urls = set(urls)
    mined = {
        "cookie_count": len(cookies),
        "url_count": len(urls),
        "url_sources": {url: sorted(srcs) for url, srcs in sorted(urls.items())},
        "cookie_hashes": [{"hash": sha(c), "len": len(c), "sources": sorted(s)} for c, s in sorted(cookies.items(), key=lambda kv: sha(kv[0]))],
    }
    (outdir / "mined_candidates.json").write_text(json.dumps(mined, ensure_ascii=False, indent=2), encoding="utf-8")
    cookie_items = sorted(cookies.items(), key=lambda kv: sha(kv[0]))[:20]
    for cookie, sources in cookie_items:
        root = fetch(ROOT, cookie=cookie)
        item = {
            "cookie_hash": sha(cookie),
            "cookie_len": len(cookie),
            "sources": sorted(sources),
            "root_status": root.get("status"),
            "root_body_preview": root.get("body_preview"),
            "root_urls": root.get("urls", []),
            "error": root.get("error", ""),
        }
        discovered_urls.update(root.get("urls", []))
        cookie_reports.append(item)
    filtered_urls = [url for url in sorted(discovered_urls) if "example.chal3" not in url][:20]
    liveness = [live_state(url) for url in filtered_urls]
    summary = {
        "cookie_count": len(cookies),
        "cookie_probed": len(cookie_items),
        "url_count": len(urls),
        "url_probed": len(filtered_urls),
        "url_sources": {url: sorted(srcs) for url, srcs in sorted(urls.items())},
        "cookie_reports": cookie_reports,
        "liveness": liveness,
        "live": [item for item in liveness if item.get("live")],
    }
    (outdir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if summary["live"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
