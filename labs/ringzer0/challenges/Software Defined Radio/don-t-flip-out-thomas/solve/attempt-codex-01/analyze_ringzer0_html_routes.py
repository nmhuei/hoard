#!/usr/bin/env python3
import html
import os
import re
import urllib.parse
import urllib.request

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "html_route_analysis")
SOURCES = [
    os.path.join(BASE, "route_probe"),
    os.path.join(BASE, "pdf_route_probe"),
    os.path.join(BASE, "writeup_probe"),
]
KEYS = [
    "6a265b9d1dedbdd4a4afb25aff74ad71",
    "334",
    "download",
    "files",
    "writeup",
    "csrf",
    "token",
    "SDR-334",
    "Thomas",
]


def compact(s):
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def read(path):
    try:
        with open(path, "rb") as f:
            return f.read().decode("utf-8", "replace")
    except Exception:
        return ""


def absolute(href):
    return urllib.parse.urljoin("https://ringzer0ctf.com/", html.unescape(href))


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-readonly-html-route-analysis/1.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        data = r.read(200000)
        return r.status, r.geturl(), r.headers.get_content_type(), data


def main():
    os.makedirs(OUT, exist_ok=True)
    derived = set()
    for root in SOURCES:
        if not os.path.isdir(root):
            continue
        for name in sorted(os.listdir(root)):
            path = os.path.join(root, name)
            text = read(path)
            if not text:
                continue
            hits = [k for k in KEYS if k.lower() in text.lower()]
            if hits:
                print(f"=== SOURCE {path} hits={hits}")
                title = re.search(r"<title[^>]*>(.*?)</title>", text, re.I | re.S)
                if title:
                    print("TITLE", compact(re.sub(r"<[^>]+>", " ", title.group(1))))
                for form in re.findall(r"<form\b(.*?)</form>", text, re.I | re.S)[:8]:
                    print("FORM", compact(re.sub(r"<[^>]+>", " ", form))[:1000])
                    attrs = dict(re.findall(r'([a-zA-Z_:.-]+)=["\']([^"\']*)["\']', form))
                    if attrs.get("action"):
                        derived.add(absolute(attrs["action"]))
                for href in re.findall(r'(?:href|src)=["\']([^"\']+)["\']', text, re.I):
                    if any(k.lower() in href.lower() for k in ["download", "file", "writeup", "wu/", "challenge"]):
                        full = absolute(href)
                        derived.add(full)
                        print("LINK", full)
                for m in re.finditer(r".{0,90}(?:6a265b9d|SDR-334|Thomas|download|files|writeup).{0,90}", text, re.I | re.S):
                    print("CTX", compact(m.group(0))[:260])
    print("=== DERIVED_FETCH")
    for url in sorted(derived):
        if not url.startswith("https://ringzer0ctf.com/"):
            continue
        try:
            status, final, ctype, data = fetch(url)
        except Exception as exc:
            print(f"ERR {url}: {exc}")
            continue
        flags = sorted(set(re.findall(rb"FLAG-[A-Za-z0-9_-]+", data)))
        magic = data[:8]
        print(f"GET {status} {url} -> {final} {ctype} {len(data)} magic={magic!r} flags={[f.decode() for f in flags]}")


if __name__ == "__main__":
    main()
