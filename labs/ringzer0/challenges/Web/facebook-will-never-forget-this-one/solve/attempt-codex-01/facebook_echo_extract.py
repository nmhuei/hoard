#!/usr/bin/env python3
import html
import re
import urllib.parse
import urllib.request

TARGET = "http://challenges.ringzer0ctf.com:10085/"
URLS = [
    "https://developers.facebook.com/tools/debug/echo/?q=" + urllib.parse.quote(TARGET, safe=""),
    "https://developers.facebook.com/tools/debug/?q=" + urllib.parse.quote(TARGET, safe=""),
    "https://developers.facebook.com/tools/debug/sharing/?q=" + urllib.parse.quote(TARGET, safe=""),
]
NEEDLES = ["FLAG-", "Be always", "right time", "RingZer0", "10085", "date", "Scraped", "canonical", "og:"]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 codex-ctf-repro"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", "replace")


def snippets(text, needle):
    out = []
    for m in re.finditer(re.escape(needle), text, flags=re.IGNORECASE):
        a, b = max(0, m.start() - 300), min(len(text), m.end() + 500)
        out.append(text[a:b])
    return out[:5]


def main():
    for url in URLS:
        print("===", url, "===")
        try:
            body = fetch(url)
        except Exception as e:
            print("ERR", repr(e))
            continue
        print("len", len(body), "flags", re.findall(r"FLAG-[A-Za-z0-9_{}\\-]+", body))
        decoded = html.unescape(body)
        for needle in NEEDLES:
            ss = snippets(decoded, needle)
            if ss:
                print(f"--- {needle} ({len(ss)}) ---")
                for s in ss:
                    print(s[:1000].replace("\n", "\\n"))


if __name__ == "__main__":
    main()
