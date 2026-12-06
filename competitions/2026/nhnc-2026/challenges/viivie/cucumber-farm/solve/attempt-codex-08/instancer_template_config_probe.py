#!/usr/bin/env python3
import hashlib
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "instancer-template-config-probe"
REPO = "Jimmy01240397/CTF-Instancer"
RAW = f"https://raw.githubusercontent.com/{REPO}/master"
UA = "codex-cucumber-instancer-template-config/08"
LIVE = "http://chal3.teagod.tech:8001/"
FILES = [
    "template/index.tmpl",
    "utils/captcha/captcha.go",
    "utils/errutil/err.go",
    "utils/errutil/utils.go",
    "utils/config/env.go",
    "utils/config/config.go",
    "README.md",
]


def redact(text):
    if text is None:
        return text
    text = str(text)
    text = re.sub(r"NHNC\{[^}\r\n]{1,220}\}", "<redacted-flag-like>", text)
    return re.sub(r"(ctfd_)[0-9a-f]{48,}", r"\1<redacted>", text)


def fetch(url, timeout=12):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/plain,text/html,application/json,*/*"})
    start = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
            return {"url": url, "status": resp.status, "headers": dict(resp.headers.items()), "body": raw, "elapsed_ms": round((time.time() - start) * 1000, 2)}
    except urllib.error.HTTPError as e:
        return {"url": url, "status": e.code, "headers": dict(e.headers.items()), "body": e.read(), "elapsed_ms": round((time.time() - start) * 1000, 2)}
    except Exception as e:
        return {"url": url, "error": repr(e), "body": b"", "elapsed_ms": round((time.time() - start) * 1000, 2)}


def live_request(path="/", method="GET", body=None):
    headers = {"User-Agent": UA, "Accept": "text/html,application/json,*/*"}
    if body is not None:
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    req = urllib.request.Request(urllib.parse.urljoin(LIVE, path), data=body, headers=headers, method=method)
    start = time.time()
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            raw = resp.read()
            status = resp.status
            hdrs = dict(resp.headers.items())
    except urllib.error.HTTPError as e:
        raw = e.read()
        status = e.code
        hdrs = dict(e.headers.items())
    except Exception as e:
        return {"path": path, "method": method, "error": repr(e), "elapsed_ms": round((time.time() - start) * 1000, 2)}
    text = raw.decode("utf-8", "replace")
    return {
        "path": path,
        "method": method,
        "status": status,
        "elapsed_ms": round((time.time() - start) * 1000, 2),
        "content_type": hdrs.get("Content-Type", ""),
        "headers": {k: redact(v) for k, v in hdrs.items() if k.lower() in ("content-type", "server", "set-cookie", "location")},
        "body_len": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "preview": redact(text[:900]),
        "text": text,
    }


def mine_template_fields(text):
    fields = set()
    for m in re.finditer(r'name=["\']([^"\']+)["\']', text):
        fields.add(m.group(1))
    for m in re.finditer(r'\{\{\s*\.([A-Za-z0-9_]+)\s*\}\}', text):
        fields.add("tmpl:" + m.group(1))
    return sorted(fields)


def analyze_sources(fetched):
    combined = "\n".join(f"// FILE {p}\n{v.get('text','')}" for p, v in fetched.items())
    return {
        "routes_or_fields": sorted(set(re.findall(r'"/[A-Za-z0-9_./?=&:-]*"', combined)))[:80],
        "env_names": sorted(set(re.findall(r'os\.Getenv\("([A-Z0-9_]+)"\)|LookupEnv\("([A-Z0-9_]+)"\)', combined)))[:80],
        "captcha_mentions": re.findall(r"CAPTCHA_[A-Z_]+", combined),
        "session_mentions": re.findall(r"SESSION[A-Z_]*|Sessionname|sessions\.[A-Za-z]+", combined),
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    fetched = {}
    for rel in FILES:
        res = fetch(f"{RAW}/" + "/".join(urllib.parse.quote(x) for x in rel.split("/")))
        body = res.get("body", b"")
        item = {k: v for k, v in res.items() if k != "body"}
        item["sha256"] = hashlib.sha256(body).hexdigest()
        item["size"] = len(body)
        if res.get("status") == 200:
            item["text"] = body.decode("utf-8", "replace")
            save = OUT / "raw" / rel
            save.parent.mkdir(parents=True, exist_ok=True)
            save.write_bytes(body)
        fetched[rel] = item

    live_root = live_request("/")
    live_destroy = live_request("/destroy", method="POST", body=b"")
    live_text = live_root.get("text", "")
    for row in (live_root, live_destroy):
        row.pop("text", None)

    source_analysis = analyze_sources(fetched)
    root_fields = mine_template_fields(live_text)
    template_fields = mine_template_fields(fetched.get("template/index.tmpl", {}).get("text", ""))
    summary = {
        "started_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "fetched": {k: {kk: vv for kk, vv in v.items() if kk != "text"} for k, v in fetched.items()},
        "source_analysis": source_analysis,
        "template_fields": template_fields,
        "live_root_fields": root_fields,
        "live": [live_root, live_destroy],
        "conclusion": [
            "This checks public CTF-Instancer template/captcha/config plumbing only; no challenge source/data traversal is attempted.",
            "Useful findings would be hidden form fields, alternate lifecycle routes, captcha response names, or reflected config values not covered by prior probes.",
        ],
    }
    out = OUT / ("summary-" + time.strftime("%Y%m%d-%H%M%S") + ".json")
    out.write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    compact = {
        "summary": str(out.relative_to(ROOT)),
        "fetched_ok": [k for k, v in fetched.items() if v.get("status") == 200],
        "template_fields": template_fields,
        "live_root_fields": root_fields,
        "routes_or_fields": source_analysis["routes_or_fields"],
        "captcha_mentions": sorted(set(source_analysis["captcha_mentions"])),
        "live_statuses": [{"path": r.get("path"), "status": r.get("status"), "headers": r.get("headers"), "preview": r.get("preview", "")[:220]} for r in [live_root, live_destroy]],
    }
    print(json.dumps(compact, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
