#!/usr/bin/env python3
import html
import re
import urllib.request


URLS = [
    "https://ringzer0ctf.com/files/58196f3e73a495996056d98ba70f230e.zip",
    "https://ringzer0ctf.com/download/58196f3e73a495996056d98ba70f230e.zip",
    "https://ringzer0ctf.com/d/58196f3e73a495996056d98ba70f230e.zip",
    "https://ringzer0ctf.com/download",
    "https://ringzer0ctf.com/files",
]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-download-center-analyze/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.geturl(), r.headers.get("content-type"), r.read().decode("utf-8", "replace")


def compact(s):
    s = re.sub(r"<script.*?</script>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S | re.I)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def main():
    for url in URLS:
        print(f"=== {url}")
        try:
            final, ctype, text = fetch(url)
        except Exception as e:
            print(f"ERROR {type(e).__name__}: {e}")
            continue
        print("FINAL", final)
        print("TYPE", ctype, "LEN", len(text))
        title = re.search(r"<title>(.*?)</title>", text, re.S | re.I)
        print("TITLE", compact(title.group(1)) if title else None)
        for label, pat in [
            ("FORM", r"<form\\b.*?</form>"),
            ("LINK", r"<a\\b[^>]*href=[\"'][^\"']+[\"'][^>]*>.*?</a>"),
            ("INPUT", r"<input\\b[^>]*>"),
            ("SCRIPTSRC", r"<script\\b[^>]*src=[\"'][^\"']+[\"'][^>]*>"),
        ]:
            hits = re.findall(pat, text, re.S | re.I)
            print(label, len(hits))
            for hit in hits[:20]:
                print(compact(hit)[:300])
        needle_hits = [m.group(0) for m in re.finditer(r".{0,80}(download|file|md5|58196|challenge).{0,80}", text, re.I)]
        for h in needle_hits[:20]:
            print("NEEDLE", compact(h)[:300])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
