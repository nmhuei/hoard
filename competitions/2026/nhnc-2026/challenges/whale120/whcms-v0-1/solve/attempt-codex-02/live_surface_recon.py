#!/usr/bin/env python3
import argparse
import html.parser
import json
import re
import ssl
import sys
import time
import urllib.parse
import urllib.request
from http.cookiejar import CookieJar


class LinkParser(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.forms = []
        self.comments = []
        self._form = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in {"a", "link", "script", "img"}:
            for key in ("href", "src"):
                if key in attrs:
                    self.links.append({"tag": tag, "attr": key, "url": attrs[key]})
        if tag == "form":
            self._form = {"attrs": attrs, "inputs": []}
        if tag == "input" and self._form is not None:
            self._form["inputs"].append(attrs)

    def handle_endtag(self, tag):
        if tag == "form" and self._form is not None:
            self.forms.append(self._form)
            self._form = None

    def handle_comment(self, data):
        self.comments.append(data)


def fetch(opener, url, method="GET", data=None, headers=None, timeout=12):
    headers = dict(headers or {})
    body = None
    if data is not None:
        body = urllib.parse.urlencode(data).encode()
        headers.setdefault("Content-Type", "application/x-www-form-urlencoded")
    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    started = time.time()
    try:
        with opener.open(req, timeout=timeout) as r:
            raw = r.read()
            return {
                "url": url,
                "method": method,
                "status": r.status,
                "reason": r.reason,
                "elapsed_ms": int((time.time() - started) * 1000),
                "headers": dict(r.headers.items()),
                "body_text": raw[:200000].decode("utf-8", "replace"),
                "body_len": len(raw),
            }
    except urllib.error.HTTPError as e:
        raw = e.read()
        return {
            "url": url,
            "method": method,
            "status": e.code,
            "reason": e.reason,
            "elapsed_ms": int((time.time() - started) * 1000),
            "headers": dict(e.headers.items()),
            "body_text": raw[:200000].decode("utf-8", "replace"),
            "body_len": len(raw),
        }
    except Exception as e:
        return {
            "url": url,
            "method": method,
            "error": type(e).__name__,
            "message": str(e),
            "elapsed_ms": int((time.time() - started) * 1000),
        }


def parse_html(text):
    parser = LinkParser()
    try:
        parser.feed(text)
    except Exception:
        pass
    return {
        "links": parser.links,
        "forms": parser.forms,
        "comments": parser.comments,
        "flag_like": sorted(set(re.findall(r"NHNC\{[^}]{0,120}\}", text))),
        "credential_words": sorted(set(re.findall(r"(?i)(?:admin|reader|whale|demo|guest|password|passwd|login|register|instance|token|secret|key)[^\n<]{0,120}", text)))[:200],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="https://nhnc-whale.whale-tw.com/")
    ap.add_argument("--out", default="live_surface_recon.json")
    args = ap.parse_args()

    base = args.base if args.base.endswith("/") else args.base + "/"
    cj = CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
    opener.addheaders = [("User-Agent", "codex-ctf-live-recon/1.0")]

    paths = ["", "login", "robots.txt", "public-key", "favicon.ico"]
    results = []
    seen = set()
    for p in paths:
        url = urllib.parse.urljoin(base, p)
        if url not in seen:
            seen.add(url)
            results.append(fetch(opener, url))

    assets = []
    for res in list(results):
        ctype = res.get("headers", {}).get("Content-Type", "")
        if "html" in ctype or res.get("body_text", "").lstrip().startswith("<"):
            parsed = parse_html(res.get("body_text", ""))
            res["parsed"] = parsed
            for link in parsed["links"]:
                u = urllib.parse.urljoin(res["url"], link["url"])
                if urllib.parse.urlparse(u).netloc == urllib.parse.urlparse(base).netloc:
                    assets.append(u)

    for url in sorted(set(assets)):
        if url not in seen and len(results) < 40:
            seen.add(url)
            results.append(fetch(opener, url))

    for res in results:
        ctype = res.get("headers", {}).get("Content-Type", "")
        if "html" in ctype or "javascript" in ctype or "css" in ctype or res.get("body_text"):
            res.setdefault("parsed", parse_html(res.get("body_text", "")))

    summary = {
        "base": base,
        "fetched_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "cookies": [c.name + "=" + c.value for c in cj],
        "results": results,
    }
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, sort_keys=True)

    for res in results:
        print(f"{res.get('method')} {res.get('url')} -> {res.get('status', res.get('error'))} {res.get('body_len', '')} {res.get('headers', {}).get('Content-Type', '')}")
        parsed = res.get("parsed") or {}
        for hit in parsed.get("flag_like", []):
            print(f"  flag-like: {hit}")
        for comment in parsed.get("comments", [])[:5]:
            print(f"  comment: {comment[:160]!r}")
        for form in parsed.get("forms", []):
            print(f"  form: {form}")


if __name__ == "__main__":
    sys.exit(main())
