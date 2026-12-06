#!/usr/bin/env python3
import html
import re
import urllib.parse
import urllib.request

BASE = "http://challenges.ringzer0ctf.com:10356/"


def request(path="/", data=None):
    url = urllib.parse.urljoin(BASE, path)
    body = None
    headers = {"User-Agent": "codex-ctf-enum/1.0"}
    if data is not None:
        body = urllib.parse.urlencode(data).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    req = urllib.request.Request(url, data=body, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as r:
        return r.status, dict(r.headers), r.read().decode("utf-8", errors="replace")


def strip_tags(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]*>", " ", html.unescape(s))).strip()


def cards(text):
    out = []
    for block in re.findall(r'<div class="card">\s*<div class="card-body">(.*?)</div>\s*</div>\s*</div>', text, re.S):
        title = re.search(r"<h2>(.*?)</h2>", block, re.S)
        link = re.search(r'href="([^"]+)"', block)
        img = re.search(r'src="([^"]+)"', block)
        out.append({
            "title": strip_tags(title.group(1)) if title else "",
            "link": link.group(1) if link else "",
            "img": img.group(1) if img else "",
            "text": strip_tags(block),
        })
    return out


def main():
    status, headers, text = request("/")
    ids = sorted({int(x) for x in re.findall(r'\?id=(\d+)', text)})
    print(f"home status={status} ids={ids}")
    for i in range(1, max(ids + [1]) + 8):
        status, headers, detail = request(f"/?id={i}")
        clean = strip_tags(detail)
        flagish = re.findall(r"FLAG-[A-Za-z0-9_-]+|[A-Z0-9_]+\\{[^}]+\\}", clean)
        print(f"\n--- id={i} status={status} len={len(detail)} flagish={flagish}")
        marker = re.search(r"Results(.*)", clean)
        print((marker.group(1) if marker else clean)[:1000])

    tests = [
        ("baseline_org_blank", {"search": "search", "user##organization": ""}),
        ("region_skirkland", {"search": "search", "user_attribute##region": "Skirkland"}),
        ("farmer_cow", {"search": "search", "user_attribute##farmer_type": "Cow"}),
        ("org_quote", {"search": "search", "user##organization": "'"}),
        ("org_percent", {"search": "search", "user##organization": "%"}),
        ("org_like_art", {"search": "search", "user##organization": "Art"}),
        ("id_zero", {"search": "search", "id": "0"}),
    ]
    for name, data in tests:
        status, headers, text = request("/", data)
        cs = cards(text)
        clean = strip_tags(text)
        flagish = re.findall(r"FLAG-[A-Za-z0-9_-]+|[A-Z0-9_]+\\{[^}]+\\}", clean)
        print(f"\n=== post {name} status={status} cards={len(cs)} flagish={flagish}")
        print(clean[:1200])


if __name__ == "__main__":
    main()
