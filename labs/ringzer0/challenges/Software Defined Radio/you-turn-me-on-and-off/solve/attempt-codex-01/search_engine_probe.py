#!/usr/bin/env python3
import os
import re
import urllib.parse
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "work", "search_engine_probe")
QUERIES = [
    '"2e76cce22d72041586086baa6ef09e66"',
    '"sdr-challenge1.cfile"',
    '"challenges/wu/332" "12711"',
    '"challenges/wu/332" "12544"',
    '"You Turn Me On And Off" "team_rocket"',
    '"You Turn Me On And Off" "theindian"',
    '"You Turn Me On And Off" "transcept"',
    '"You Turn Me On And Off" "gdenhez"',
    '"onandoff6.webp"',
    '"onandoff5.webp"',
]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.geturl(), r.read()


def clean(text):
    text = re.sub(r"<script.*?</script>|<style.*?</style>", " ", text, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", text)


def main():
    os.makedirs(OUT, exist_ok=True)
    for q in QUERIES:
        print("==", q)
        for engine, url in [
            ("ddg", "https://duckduckgo.com/html/?q=" + urllib.parse.quote(q)),
            ("bing", "https://www.bing.com/search?q=" + urllib.parse.quote(q)),
        ]:
            try:
                final, body = fetch(url)
            except Exception as e:
                print("ERR", engine, repr(e))
                continue
            name = engine + "_" + re.sub(r"[^A-Za-z0-9]+", "_", q)[:100] + ".html"
            open(os.path.join(OUT, name), "wb").write(body)
            text = clean(body.decode("utf-8", "replace"))
            print(engine, final, len(body))
            for needle in ["2e76", "sdr-challenge", "12711", "12544", "FLAG-", "You Turn", "onandoff"]:
                idx = text.lower().find(needle.lower())
                if idx >= 0:
                    print(text[max(0, idx - 250):idx + 750])
                    break


if __name__ == "__main__":
    main()
