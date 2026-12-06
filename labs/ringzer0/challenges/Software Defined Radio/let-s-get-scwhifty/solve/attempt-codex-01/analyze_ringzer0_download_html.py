#!/usr/bin/env python3
import html
import os
import re
import urllib.parse
import urllib.request

ROOT = os.path.dirname(__file__)
ROUTE = os.path.join(ROOT, "route_probe")
OUT = os.path.join(ROOT, "download_html_analysis")
os.makedirs(OUT, exist_ok=True)
UA = "ctf-solving-intake/1.0"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.geturl(), r.headers.get("content-type", ""), r.read()


def main():
    bodies = []
    for name in sorted(os.listdir(ROUTE)):
        if name.endswith(".html") or name.endswith(".json"):
            path = os.path.join(ROUTE, name)
            data = open(path, "rb").read()
            bodies.append((path, data.decode("utf-8", "replace")))
    endpoints = set()
    scripts = set()
    for path, text in bodies:
        print("FILE", path, len(text))
        for m in re.finditer(r"(?:href|src|action)=['\"]([^'\"]+)['\"]", text, re.I):
            u = html.unescape(m.group(1))
            absu = urllib.parse.urljoin("https://ringzer0ctf.com/", u)
            if any(k in absu.lower() for k in ["download", "file", "challenge", "api", "ajax", "assets", ".js"]):
                endpoints.add(absu)
            if absu.endswith(".js"):
                scripts.add(absu)
        for m in re.finditer(r".{0,100}(?:download|files|not authorized|csrf|token|ajax|api).{0,140}", text, re.I | re.S):
            print("SNIP", re.sub(r"\s+", " ", html.unescape(m.group(0)))[:320])
    print("ENDPOINTS")
    for e in sorted(endpoints):
        print(e)
    print("SCRIPTS")
    for s in sorted(scripts):
        print(s)
        try:
            final, ct, body = fetch(s)
        except Exception as e:
            print("  FAIL", e)
            continue
        text = body.decode("utf-8", "replace")
        out = os.path.join(OUT, re.sub(r"[^a-zA-Z0-9_.-]+", "_", urllib.parse.urlparse(final).path)[:120])
        open(out, "wb").write(body)
        print("  GOT", final, ct, len(body), "->", out)
        for m in re.finditer(r".{0,100}(?:download|files|challenge|api|ajax|csrf|token).{0,140}", text, re.I | re.S):
            print("  JS_SNIP", re.sub(r"\s+", " ", m.group(0))[:320])


if __name__ == "__main__":
    main()
