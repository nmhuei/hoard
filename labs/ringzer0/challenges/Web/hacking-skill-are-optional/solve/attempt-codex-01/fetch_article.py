#!/usr/bin/env python3
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen

URL = "https://www.itgovernance.co.uk/blog/63-of-data-breaches-involve-weak-default-or-stolen-passwords"
OUT = Path(__file__).with_name("article.html")


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.scripts = []
        self.forms = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])
        if tag == "script" and attrs.get("src"):
            self.scripts.append(attrs["src"])
        if tag == "form":
            self.forms.append(attrs)


def main():
    req = Request(URL, headers={"User-Agent": "Mozilla/5.0"})
    data = urlopen(req, timeout=20).read()
    OUT.write_bytes(data)
    text = data.decode("utf-8", "replace")
    parser = LinkParser()
    parser.feed(text)

    plain = re.sub(r"<script\\b.*?</script>", " ", text, flags=re.I | re.S)
    plain = re.sub(r"<style\\b.*?</style>", " ", plain, flags=re.I | re.S)
    plain = re.sub(r"<[^>]+>", " ", plain)
    plain = re.sub(r"\\s+", " ", plain)

    patterns = {
        "flag_like": r"(?i)\\b(?:flag|rz|ringzer0|ctf)[-_\\{:\\[]?[A-Za-z0-9_{}\\-:]{4,80}",
        "credential_words": r"(?i)\\b(?:default|password|credential|username|admin|login|stolen|weak)\\b.{0,120}",
        "emails": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}",
        "quoted": r"['\\\"][A-Za-z0-9_@!#$%^&*().:+\\-/]{6,80}['\\\"]",
    }
    print(f"saved={OUT}")
    print(f"bytes={len(data)}")
    print("forms=", parser.forms[:10])
    print("scripts=", parser.scripts[:20])
    print("links sample=", parser.links[:40])
    for name, pat in patterns.items():
        hits = []
        for m in re.finditer(pat, text):
            s = m.group(0)
            if s not in hits:
                hits.append(s)
        print(f"\\n## {name} ({len(hits)})")
        for h in hits[:80]:
            print(h[:240])
    print("\\n## text snippets")
    for word in ["default", "password", "stolen", "credentials", "weak"]:
        idx = plain.lower().find(word)
        if idx != -1:
            print(plain[max(0, idx-180):idx+360])


if __name__ == "__main__":
    sys.exit(main())
