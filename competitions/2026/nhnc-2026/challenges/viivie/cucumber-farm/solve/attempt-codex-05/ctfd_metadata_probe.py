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


def stamp():
    return dt.datetime.utcnow().strftime("%Y%m%d-%H%M%S")


def compact(data, limit=3000):
    if isinstance(data, bytes):
        data = data.decode("utf-8", "replace")
    return str(data)[:limit].replace("\r", "\\r").replace("\n", "\\n")


def extract_chal3(text):
    urls = set(re.findall(r"https?://[A-Za-z0-9_.:-]*chal3\.teagod\.tech(?::8001)?/?", text))
    hosts = re.findall(r"\b[0-9a-f]{16,64}\.chal3\.teagod\.tech(?::8001)?\b", text)
    for host in hosts:
        if ":" not in host:
            host += ":8001"
        urls.add("http://" + host.rstrip("/") + "/")
    return sorted(url.rstrip("/") + "/" for url in urls)


def fetch(path, token):
    url = BASE + path
    req = urllib.request.Request(url, headers={
        "Accept": "application/json,text/plain,*/*",
        "Authorization": f"Token {token}",
        "User-Agent": UA,
    })
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            body = resp.read()
            return {
                "url": url,
                "status": resp.status,
                "headers": dict(resp.headers.items()),
                "body": body.decode("utf-8", "replace"),
                "error": "",
            }
    except urllib.error.HTTPError as e:
        body = e.read()
        return {
            "url": url,
            "status": e.code,
            "headers": dict(e.headers.items()),
            "body": body.decode("utf-8", "replace"),
            "error": f"HTTPError:{e.code}",
        }
    except Exception as e:
        return {
            "url": url,
            "status": 0,
            "headers": {},
            "body": "",
            "error": f"{type(e).__name__}:{e}",
        }


def main():
    outdir = ATTEMPT_DIR / "ctfd-metadata-probe" / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    token = TOKEN_FILE.read_text(encoding="utf-8").strip()
    paths = [
        "/api/v1/users/me",
        "/api/v1/challenges",
        "/api/v1/challenges?view=admin",
    ]
    records = []
    challenge_ids = []
    for path in paths:
        rec = fetch(path, token)
        body = rec.pop("body")
        record = {
            **rec,
            "body_preview": compact(body),
            "chal3_urls": extract_chal3(body),
            "mentions_cucumber": "cucumber" in body.lower(),
            "mentions_viivie": "viivie" in body.lower(),
        }
        try:
            obj = json.loads(body)
            record["json_success"] = obj.get("success")
            data = obj.get("data")
            if isinstance(data, list):
                for item in data:
                    name = str(item.get("name", ""))
                    category = str(item.get("category", ""))
                    if "cucumber" in name.lower() or "viivie" in category.lower():
                        challenge_ids.append(item.get("id"))
                        record.setdefault("matching_challenges", []).append(item)
            elif isinstance(data, dict):
                record["data_keys"] = sorted(data.keys())
        except Exception:
            record["json_success"] = None
        records.append(record)
    for cid in sorted(set(cid for cid in challenge_ids if cid is not None)):
        rec = fetch(f"/api/v1/challenges/{cid}", token)
        body = rec.pop("body")
        record = {
            **rec,
            "challenge_id": cid,
            "body_preview": compact(body),
            "chal3_urls": extract_chal3(body),
            "mentions_cucumber": "cucumber" in body.lower(),
            "mentions_viivie": "viivie" in body.lower(),
        }
        try:
            obj = json.loads(body)
            record["json_success"] = obj.get("success")
            record["data"] = obj.get("data")
        except Exception:
            record["json_success"] = None
        records.append(record)
    summary = {
        "base": BASE,
        "token_present": bool(token),
        "token": f"<redacted:{len(token)} chars>",
        "records": records,
        "chal3_urls": sorted(set(url for r in records for url in r.get("chal3_urls", []))),
    }
    (outdir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if summary["chal3_urls"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
