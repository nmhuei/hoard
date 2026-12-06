#!/usr/bin/env python3
import datetime as dt
import html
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


def stamp():
    return dt.datetime.utcnow().strftime("%Y%m%d-%H%M%S")


def redact(value):
    return f"<redacted:{len(value)} chars>" if value else ""


def compact(data, limit=1000):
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


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class Client:
    def __init__(self, outdir):
        self.outdir = Path(outdir)
        self.outdir.mkdir(parents=True, exist_ok=True)
        self.jar = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.jar), NoRedirect)
        self.trace = self.outdir / "trace.jsonl"

    def req(self, method, path, data=None, headers=None, label=""):
        headers = dict(headers or {})
        url = urllib.parse.urljoin(BASE, path)
        req = urllib.request.Request(url, method=method, data=data, headers=headers)
        status = 0
        resp_headers = {}
        body = b""
        err = ""
        try:
            with self.opener.open(req, timeout=20) as resp:
                status = resp.status
                resp_headers = dict(resp.headers.items())
                body = resp.read()
        except urllib.error.HTTPError as e:
            status = e.code
            resp_headers = dict(e.headers.items())
            body = e.read()
            err = f"HTTPError:{e.code}"
        except Exception as e:
            err = f"{type(e).__name__}:{e}"
        text = body.decode("utf-8", "replace")
        rec = {
            "ts": dt.datetime.utcnow().replace(microsecond=0).isoformat() + "Z",
            "label": label,
            "method": method,
            "path": path,
            "status": status,
            "headers": resp_headers,
            "body_preview": compact(text),
            "urls": extract_urls(text + "\n" + resp_headers.get("Location", "")),
            "cookies": [c.name for c in self.jar],
            "error": err,
        }
        with self.trace.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False, sort_keys=True) + "\n")
        return rec, text


def live_state(url):
    try:
        req = urllib.request.Request(urllib.parse.urljoin(url, "/api/state"), headers={"Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            body = resp.read()
            return {
                "base": url,
                "status": resp.status,
                "headers": dict(resp.headers.items()),
                "body_preview": compact(body),
                "live": resp.status == 200 and body[:1] in (b"{", b"["),
            }
    except urllib.error.HTTPError as e:
        return {"base": url, "status": e.code, "body_preview": compact(e.read()), "live": False}
    except Exception as e:
        return {"base": url, "status": 0, "body_preview": "", "error": f"{type(e).__name__}:{e}", "live": False}


def main():
    outdir = ATTEMPT_DIR / "instancer-lifecycle-recovery" / stamp()
    token = TOKEN_FILE.read_text(encoding="utf-8").strip()
    meta = {
        "base": BASE,
        "token_present": bool(token),
        "token": redact(token),
        "token_source": "competition-token-file",
    }
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "run_meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    c = Client(outdir)

    records = []
    root1, root1_text = c.req("GET", "/", headers={"Accept": "text/html"}, label="root-before")
    records.append(root1)

    destroy_body = urllib.parse.urlencode({}).encode("utf-8")
    destroy, destroy_text = c.req(
        "POST", "/destroy", data=destroy_body,
        headers={"Content-Type": "application/x-www-form-urlencoded", "Accept": "text/html,application/json"},
        label="destroy-existing-session-if-any",
    )
    records.append(destroy)

    root2, root2_text = c.req("GET", "/", headers={"Accept": "text/html"}, label="root-after-destroy")
    records.append(root2)

    create_body = urllib.parse.urlencode({"token": token, "captcha": ""}).encode("utf-8")
    create, create_text = c.req(
        "POST", "/create", data=create_body,
        headers={"Content-Type": "application/x-www-form-urlencoded", "Accept": "text/html,application/json"},
        label="create-after-destroy",
    )
    records.append(create)

    root3, root3_text = c.req("GET", "/", headers={"Accept": "text/html"}, label="root-after-create")
    records.append(root3)

    all_text = "\n".join([root1_text, destroy_text, root2_text, create_text, root3_text])
    urls = sorted(set(url for rec in records for url in rec.get("urls", [])) | set(extract_urls(all_text)))
    liveness = [live_state(url) for url in urls]
    summary = {
        "records": records,
        "candidate_urls": urls,
        "liveness": liveness,
        "live": [item for item in liveness if item.get("live")],
    }
    (outdir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if summary["live"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
