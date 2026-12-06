#!/usr/bin/env python3
import hashlib
import html
import re
import urllib.parse
import urllib.request

BASE = "http://challenges.ringzer0ctf.com:10357/"


def request(path="/", data=None):
    url = urllib.parse.urljoin(BASE, path)
    body = None
    headers = {"User-Agent": "codex-farmer2-recon/1.0"}
    if data is not None:
        body = urllib.parse.urlencode(data).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    req = urllib.request.Request(url, data=body, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as r:
        return url, r.status, dict(r.headers), r.read()


def clean(text):
    text = re.sub(r"<script.*?</script>", " ", text, flags=re.I | re.S)
    text = re.sub(r"<style.*?</style>", " ", text, flags=re.I | re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def main():
    url, status, headers, data = request("/")
    text = data.decode("utf-8", errors="replace")
    print(f"url={url}")
    print(f"status={status}")
    print(f"sha256={hashlib.sha256(data).hexdigest()}")
    print("headers:")
    for k, v in headers.items():
        print(f"  {k}: {v}")
    print("links:")
    for m in re.finditer(r'''(?:href|src)=["']([^"']+)["']''', text, re.I):
        print(f"  {m.group(1)}")
    print("forms:")
    for form_match in re.finditer(r"<form\b[^>]*>(.*?)</form>", text, re.I | re.S):
        form = form_match.group(0)
        method = re.search(r'''method=["']?([^"'>\s]+)''', form, re.I)
        action = re.search(r'''action=["']?([^"'>\s]+)''', form, re.I)
        print(f"  method={(method.group(1) if method else 'GET')} action={(action.group(1) if action else '/')}")
        for im in re.finditer(r'''<input\b[^>]*>''', form, re.I):
            print(f"    {im.group(0)}")
    print("flagish:", re.findall(r"FLAG-[A-Za-z0-9_.:-]+|[A-Z0-9_]+\\{[^}]+\\}", clean(text)))
    print("body-clean:")
    print(clean(text)[:5000])
    print("body-html:")
    print(text[:12000])


if __name__ == "__main__":
    main()
