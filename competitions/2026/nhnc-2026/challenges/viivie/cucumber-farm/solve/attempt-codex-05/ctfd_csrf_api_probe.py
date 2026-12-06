#!/usr/bin/env python3
import datetime as dt
import http.cookiejar
import json
import re
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ATTEMPT_DIR = Path(__file__).resolve().parent
COMP_DIR = ATTEMPT_DIR.parents[4]
TOKEN_FILE = COMP_DIR / ".token"
BASE = "https://nhnc.ic3dt3a.org"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"


def stamp() -> str:
    return dt.datetime.utcnow().strftime("%Y%m%d-%H%M%S")


def compact(text: str, limit: int = 1400) -> str:
    text = re.sub(r"([A-Za-z0-9_-]{32,})", lambda m: f"<redacted:{len(m.group(1))} chars>", text)
    return text[:limit].replace("\r", "\\r").replace("\n", "\\n")


def extract_chal3(text: str) -> list[str]:
    urls = set(re.findall(r"https?://[A-Za-z0-9_.:-]*chal3\.teagod\.tech(?::8001)?/?", text))
    hosts = re.findall(r"\b[0-9a-f]{16,64}\.chal3\.teagod\.tech(?::8001)?\b", text)
    for host in hosts:
        if ":" not in host:
            host += ":8001"
        urls.add("http://" + host.rstrip("/") + "/")
    return sorted(url.rstrip("/") + "/" for url in urls)


def parse_nonce(html: str) -> str:
    match = re.search(r"csrfNonce['\"]?\s*:\s*['\"]([0-9a-fA-F]+)['\"]", html)
    return match.group(1) if match else ""


def make_opener() -> urllib.request.OpenerDirector:
    jar = http.cookiejar.CookieJar()
    return urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))


def fetch(opener, path: str, extra_headers: dict[str, str] | None = None) -> tuple[dict, str]:
    headers = {
        "User-Agent": UA,
        "Accept": "application/json,text/plain,*/*",
        "X-Requested-With": "XMLHttpRequest",
        "Referer": BASE + "/challenges",
    }
    if extra_headers:
        headers.update(extra_headers)
    req = urllib.request.Request(urllib.parse.urljoin(BASE + "/", path.lstrip("/")), headers=headers)
    try:
        with opener.open(req, timeout=20) as resp:
            body = resp.read().decode("utf-8", "replace")
            return {
                "path": path,
                "status": resp.status,
                "content_type": resp.headers.get("Content-Type", ""),
                "error": "",
            }, body
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        return {
            "path": path,
            "status": e.code,
            "content_type": e.headers.get("Content-Type", ""),
            "error": f"HTTPError:{e.code}",
        }, body
    except Exception as e:
        return {
            "path": path,
            "status": 0,
            "content_type": "",
            "error": f"{type(e).__name__}:{e}",
        }, ""


def summarize_body(body: str) -> dict:
    out = {
        "body_preview": compact(body),
        "chal3_urls": extract_chal3(body),
        "mentions_cucumber": "cucumber" in body.lower(),
        "mentions_viivie": "viivie" in body.lower(),
        "json_success": None,
        "matches": [],
    }
    try:
        obj = json.loads(body)
    except Exception:
        return out
    out["json_success"] = obj.get("success")
    data = obj.get("data")
    if isinstance(data, list):
        for item in data:
            blob = json.dumps(item, ensure_ascii=False)
            if "cucumber" in blob.lower() or "viivie" in blob.lower() or "chal3.teagod" in blob:
                out["matches"].append(item)
    elif isinstance(data, dict):
        out["data_keys"] = sorted(data.keys())
        blob = json.dumps(data, ensure_ascii=False)
        if "cucumber" in blob.lower() or "viivie" in blob.lower() or "chal3.teagod" in blob:
            out["matches"].append(data)
    return out


def main() -> int:
    outdir = ATTEMPT_DIR / "ctfd-csrf-api-probe" / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    token = TOKEN_FILE.read_text(encoding="utf-8").strip() if TOKEN_FILE.exists() else ""
    opener = make_opener()
    page_rec, page_body = fetch(opener, "/challenges", {})
    nonce = parse_nonce(page_body)
    variants = [
        ("cookie-only", {}),
        ("csrf-token", {"CSRF-Token": nonce}),
        ("x-csrftoken", {"X-CSRFToken": nonce}),
        ("x-csrf-token", {"X-CSRF-Token": nonce}),
    ]
    if token:
        variants.append(("token-plus-csrf", {"Authorization": f"Token {token}", "CSRF-Token": nonce}))
    paths = ["/api/v1/challenges", "/api/v1/challenges?view=all"]
    records = []
    for label, headers in variants:
        safe_headers = {k: ("<redacted>" if k.lower() == "authorization" else v) for k, v in headers.items()}
        for path in paths:
            rec, body = fetch(opener, path, headers)
            records.append({
                **rec,
                "variant": label,
                "headers": safe_headers,
                **summarize_body(body),
            })
    summary = {
        "approach": "CTFd API with normal cookie jar and CSRF nonce from rendered challenge page",
        "base": BASE,
        "token_present": bool(token),
        "token": f"<redacted:{len(token)} chars>" if token else "",
        "csrf_nonce_present": bool(nonce),
        "challenge_page": {**page_rec, "body_preview": compact(page_body), "user_id_zero": "userId': 0" in page_body or '"userId": 0' in page_body},
        "records": records,
        "chal3_urls": sorted(set(url for r in records for url in r.get("chal3_urls", []))),
    }
    (outdir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if summary["chal3_urls"] or any(r["matches"] for r in records) else 2


if __name__ == "__main__":
    raise SystemExit(main())
