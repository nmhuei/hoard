#!/usr/bin/env python3
import datetime as dt
import json
import re
import urllib.error
import urllib.request
from pathlib import Path


ATTEMPT_DIR = Path(__file__).resolve().parent
COMP_DIR = ATTEMPT_DIR.parents[4]
TOKEN_FILE = COMP_DIR / ".token"
BASE = "https://nhnc.ic3dt3a.org"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"


def stamp() -> str:
    return dt.datetime.utcnow().strftime("%Y%m%d-%H%M%S")


def compact(text: str, limit: int = 2400) -> str:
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


def fetch(path: str, token: str) -> tuple[dict, str]:
    req = urllib.request.Request(
        BASE + path,
        headers={
            "User-Agent": UA,
            "Accept": "application/json",
            "Content-Type": "application/json",
            "Authorization": f"Token {token}",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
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


def summarize(path: str, token: str) -> dict:
    rec, body = fetch(path, token)
    out = {
        **rec,
        "json_success": None,
        "data_type": None,
        "matches": [],
        "chal3_urls": extract_chal3(body),
        "mentions_cucumber": "cucumber" in body.lower(),
        "mentions_viivie": "viivie" in body.lower(),
        "body_preview": compact(body),
    }
    try:
        obj = json.loads(body)
    except Exception as e:
        out["json_error"] = f"{type(e).__name__}:{e}"
        return out
    out["json_success"] = obj.get("success")
    data = obj.get("data")
    out["data_type"] = type(data).__name__
    if isinstance(data, dict):
        out["data_keys"] = sorted(data.keys())
        blob = json.dumps(data, ensure_ascii=False)
        if any(term in blob.lower() for term in ("cucumber", "viivie", "chal3.teagod")):
            out["matches"].append(data)
    elif isinstance(data, list):
        out["data_len"] = len(data)
        for item in data:
            blob = json.dumps(item, ensure_ascii=False)
            if any(term in blob.lower() for term in ("cucumber", "viivie", "chal3.teagod")):
                out["matches"].append(item)
    return out


def main() -> int:
    outdir = ATTEMPT_DIR / "ctfd-json-content-type-probe" / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    token = TOKEN_FILE.read_text(encoding="utf-8").strip()
    records = [summarize(path, token) for path in ("/api/v1/users/me", "/api/v1/challenges")]
    challenge_ids = []
    for rec in records:
        for item in rec.get("matches", []):
            if isinstance(item, dict) and item.get("id") is not None:
                challenge_ids.append(item["id"])
    for cid in sorted(set(challenge_ids)):
        records.append(summarize(f"/api/v1/challenges/{cid}", token))
    summary = {
        "approach": "CTFd GET API with adapter-required Content-Type: application/json",
        "base": BASE,
        "token": f"<redacted:{len(token)} chars>",
        "records": records,
        "chal3_urls": sorted(set(url for r in records for url in r.get("chal3_urls", []))),
    }
    (outdir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if summary["chal3_urls"] or any(r.get("matches") for r in records) else 2


if __name__ == "__main__":
    raise SystemExit(main())
