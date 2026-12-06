#!/usr/bin/env python3
import html
import re
import urllib.request


BASES = [
    "https://ringzer0ctf.com/?lite=1",
    "https://ringzer0ctf.com/challenges?lite=1",
    "https://ringzer0ctf.com/challenges/137?lite=1",
    "https://ringzer0ctf.com/challenges/wu/137/?doc=12713&lite=1",
    "https://ringzer0ctf.com/profile/14785/sagefault?lite=1",
]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-lite-mode-recon/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.geturl(), r.headers.get("content-type"), r.read().decode("utf-8", "replace")


def clean(s):
    s = re.sub(r"<script.*?</script>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S | re.I)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def main():
    for url in BASES:
        print(f"=== {url}")
        try:
            final, ctype, body = fetch(url)
        except Exception as e:
            print(f"ERROR {type(e).__name__}: {e}")
            continue
        print("FINAL", final, "TYPE", ctype, "LEN", len(body))
        title = re.search(r"<title>(.*?)</title>", body, re.S | re.I)
        print("TITLE", clean(title.group(1)) if title else None)
        text = clean(body)
        for needle in ["SigID", "58196", "Download", "GNU", "sagefault", "sigid2", "Login", "flag"]:
            idx = text.lower().find(needle.lower())
            if idx >= 0:
                print("SNIP", text[max(0, idx - 160):idx + 320])
        hrefs = sorted(set(re.findall(r'href=["\\\']([^"\\\']+)["\\\']', body, re.I)))
        for h in hrefs:
            if any(x.lower() in h.lower() for x in ["137", "58196", "sigid", "download", "wu", "file"]):
                print("HREF", html.unescape(h))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
