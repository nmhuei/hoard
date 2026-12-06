#!/usr/bin/env python3
import html
import re
import urllib.parse
import urllib.request

QUERIES = [
    '"Let\'s Play Scrabble!" "FLAG-"',
    '"Let\'s Play Scrabble" "RingZer0" "FLAG"',
    '"Let\'s Play Scrabble" "RingZer0" "score"',
    '"Let\'s Play Scrabble" "RingZer0" "rack"',
    '"Let\'s Play Scrabble" "RingZer0" "word"',
    '"RingZer0" "Scrabble" "FLAG-"',
    '"RingZer0" "Scrabble" "cipher"',
    '"44479a2a71d33c7db1e676fb39d0ec1a"',
]

UA = "Mozilla/5.0 (compatible; CTF public search recon)"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", errors="replace")


def strip_tags(s):
    s = re.sub(r"<script.*?</script>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


for q in QUERIES:
    url = "https://html.duckduckgo.com/html/?" + urllib.parse.urlencode({"q": q})
    print(f"## QUERY {q}")
    try:
        body = get(url)
    except Exception as e:
        print(f"ERR {e}")
        continue
    body_lower = body.lower()
    print(f"bytes={len(body)} has_flag={'flag-' in body_lower} has_scrabble={'scrabble' in body_lower}")
    results = re.findall(r'<a rel="nofollow" class="result__a" href="([^"]+)">(.*?)</a>', body, flags=re.S)
    if not results:
        print(strip_tags(body)[:500])
    for href, title in results[:8]:
        print(f"- {strip_tags(title)} :: {html.unescape(href)}")
