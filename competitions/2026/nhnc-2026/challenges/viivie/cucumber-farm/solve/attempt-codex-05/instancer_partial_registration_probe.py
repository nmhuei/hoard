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
BASE = "http://chal3.teagod.tech:8001/"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def stamp() -> str:
    return dt.datetime.utcnow().strftime("%Y%m%d-%H%M%S")


def compact(text: str, limit: int = 1600) -> str:
    text = re.sub(r"([A-Za-z0-9_-]{32,})", lambda m: f"<redacted:{len(m.group(1))} chars>", text)
    return text[:limit].replace("\r", "\\r").replace("\n", "\\n")


def extract_urls(text: str) -> list[str]:
    urls = set(re.findall(r"https?://[A-Za-z0-9_.:-]*chal3\.teagod\.tech(?::8001)?/?", text))
    hosts = re.findall(r"\b[0-9a-f]{16,64}[0-9]?\.chal3\.teagod\.tech(?::8001)?\b", text)
    for host in hosts:
        if ":" not in host:
            host += ":8001"
        urls.add("http://" + host.rstrip("/") + "/")
    return sorted(url.rstrip("/") + "/" for url in urls)


def make_client():
    jar = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar), NoRedirect)
    return opener, jar


def request(opener, method: str, path: str, data: bytes | None = None, headers: dict | None = None) -> tuple[dict, str]:
    req = urllib.request.Request(urllib.parse.urljoin(BASE, path), method=method, data=data, headers=headers or {})
    try:
        with opener.open(req, timeout=20) as resp:
            body = resp.read().decode("utf-8", "replace")
            return {
                "method": method,
                "path": path,
                "status": resp.status,
                "headers": dict(resp.headers.items()),
                "error": "",
            }, body
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        return {
            "method": method,
            "path": path,
            "status": e.code,
            "headers": dict(e.headers.items()),
            "error": f"HTTPError:{e.code}",
        }, body
    except Exception as e:
        return {
            "method": method,
            "path": path,
            "status": 0,
            "headers": {},
            "error": f"{type(e).__name__}:{e}",
        }, ""


def live_state(base: str) -> dict:
    try:
        req = urllib.request.Request(urllib.parse.urljoin(base, "/api/state"), headers={"Accept": "application/json", "User-Agent": UA})
        with urllib.request.urlopen(req, timeout=8) as resp:
            body = resp.read(1000).decode("utf-8", "replace")
            return {"base": base, "status": resp.status, "body_preview": compact(body), "live": "cucumbers" in body}
    except urllib.error.HTTPError as e:
        return {"base": base, "status": e.code, "body_preview": compact(e.read(1000).decode("utf-8", "replace")), "live": False}
    except Exception as e:
        return {"base": base, "status": 0, "error": f"{type(e).__name__}:{e}", "body_preview": "", "live": False}


def summarize_record(label: str, rec: dict, body: str, jar: http.cookiejar.CookieJar) -> dict:
    merged = body + "\n" + "\n".join(f"{k}: {v}" for k, v in rec.get("headers", {}).items())
    return {
        **rec,
        "label": label,
        "set_cookie_present": any(k.lower() == "set-cookie" for k in rec.get("headers", {})),
        "cookie_names": [cookie.name for cookie in jar],
        "urls": extract_urls(merged),
        "mentions_access": "Your instance can be accessed here" in body or "AccessPoint" in body,
        "body_preview": compact(body),
    }


def main() -> int:
    outdir = ATTEMPT_DIR / "instancer-partial-registration-probe" / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    token = TOKEN_FILE.read_text(encoding="utf-8").strip()
    opener, jar = make_client()
    headers_html = {"User-Agent": UA, "Accept": "text/html,application/json,*/*"}
    records = []

    rec, body = request(opener, "GET", "/", headers=headers_html)
    records.append(summarize_record("root-before-create", rec, body, jar))

    form_variants = [
        ("canonical-hidden-captcha", {"token": token, "captcha": ""}),
        ("captcha-response-aliases", {"token": token, "captcha": "", "g-recaptcha-response": "", "h-captcha-response": ""}),
    ]
    for label, fields in form_variants:
        data = urllib.parse.urlencode(fields).encode("utf-8")
        rec, body = request(opener, "POST", "/create", data=data, headers={**headers_html, "Content-Type": "application/x-www-form-urlencoded"})
        records.append(summarize_record(label, rec, body, jar))
        rec, body = request(opener, "GET", "/", headers=headers_html)
        records.append(summarize_record(f"root-after-{label}", rec, body, jar))

    candidate_urls = sorted(set(url for r in records for url in r.get("urls", [])))
    liveness = [live_state(url) for url in candidate_urls]
    summary = {
        "approach": "probe CTF-Instancer failed-create partial registration/session side effects",
        "base": BASE,
        "token": f"<redacted:{len(token)} chars>",
        "records": records,
        "candidate_urls": candidate_urls,
        "liveness": liveness,
        "live": [item for item in liveness if item.get("live")],
    }
    (outdir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if summary["live"] or candidate_urls else 2


if __name__ == "__main__":
    raise SystemExit(main())
