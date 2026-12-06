#!/usr/bin/env python3
import html
import re
import urllib.parse
import urllib.request


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-api-docs-recon/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.geturl(), r.headers.get("content-type"), r.read().decode("utf-8", "replace")


def clean(s):
    s = re.sub(r"<script.*?</script>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S | re.I)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def main():
    final, ctype, home = fetch("https://ringzer0ctf.com/home")
    print("HOME", final, ctype, len(home))
    hrefs = sorted(set(re.findall(r'href=["\\\']([^"\\\']+)["\\\']', home, re.I)))
    api_docs = []
    for h in hrefs:
        label_window = ""
        if "api" in h.lower():
            api_docs.append(urllib.parse.urljoin(final, html.unescape(h)))
        print("HREF", html.unescape(h))
    print("API_DOC_CANDIDATES", api_docs)
    for url in api_docs:
        print(f"=== DOC {url}")
        try:
            f, c, body = fetch(url)
        except Exception as e:
            print(f"ERROR {type(e).__name__}: {e}")
            continue
        print("FINAL", f, "TYPE", c, "LEN", len(body))
        text = clean(body)
        for needle in ["api", "challenge", "writeup", "file", "download", "category", "137"]:
            idx = text.lower().find(needle)
            if idx >= 0:
                print("SNIP", text[max(0, idx - 180):idx + 420])
        for pat in [r"/api/[A-Za-z0-9_./?=&:-]+", r"https?://[^\\s<>'\"]+"]:
            for hit in sorted(set(re.findall(pat, body, re.I)))[:100]:
                print("ROUTE", html.unescape(hit))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
