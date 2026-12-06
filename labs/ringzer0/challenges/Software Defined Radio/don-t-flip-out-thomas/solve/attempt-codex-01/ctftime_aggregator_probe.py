#!/usr/bin/env python3
import os
import re
import urllib.parse
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "ctftime_aggregator_probe")
URLS = [
    "https://ctftime.org/event/list/?q=Trustwave+CTF+2020",
    "https://ctftime.org/writeups?search=Don%27t+flip+out+Thomas",
    "https://ctftime.org/writeups?search=sdr-challenge3",
    "https://ctftime.org/writeups?search=Trustwave+CTF+2020+SDR",
    "https://r.jina.ai/http://r.jina.ai/http://ctftime.org/writeups?search=Don%27t+flip+out+Thomas",
    "https://r.jina.ai/http://r.jina.ai/http://ctftime.org/writeups?search=sdr-challenge3",
    "https://r.jina.ai/http://r.jina.ai/http://ctftime.org/writeups?search=Trustwave+CTF+2020+SDR",
    "https://r.jina.ai/http://r.jina.ai/http://github.com/search?q=%22sdr-challenge3%22&type=repositories",
    "https://r.jina.ai/http://r.jina.ai/http://github.com/search?q=%22Don%27t+flip+out%2C+Thomas%22&type=repositories",
]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-aggregator-probe/1.0"})
    with urllib.request.urlopen(req, timeout=18) as r:
        return r.geturl(), r.headers.get_content_type(), r.read()


def main():
    os.makedirs(OUT, exist_ok=True)
    for i, url in enumerate(URLS):
        try:
            final, ctype, data = fetch(url)
        except Exception as exc:
            print(f"ERR {url}: {exc}")
            continue
        path = os.path.join(OUT, f"{i:02d}.body")
        with open(path, "wb") as f:
            f.write(data)
        text = data.decode("utf-8", "replace")
        flags = sorted(set(re.findall(r"FLAG-[A-Za-z0-9_-]+", text)))
        terms = [t for t in ["sdr-challenge3", "Don", "Thomas", "Trustwave", "RingZer0", "FLAG-"] if t.lower() in text.lower()]
        print(f"FETCH {i:02d} {final} {ctype} {len(data)} terms={terms} flags={flags} file={path}")
        for link in sorted(set(re.findall(r"https?://[^\s\"'<>)]{5,}", text)))[:40]:
            if any(k in link.lower() for k in ["ctftime", "github", "gitlab", "radionugget", "ringzer0", "sdr", "trustwave"]):
                print("LINK", urllib.parse.unquote(link)[:300])


if __name__ == "__main__":
    main()
