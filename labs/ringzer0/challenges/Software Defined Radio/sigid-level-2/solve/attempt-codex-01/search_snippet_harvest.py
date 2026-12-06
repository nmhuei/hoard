#!/usr/bin/env python3
import html
import re
import urllib.parse
import urllib.request


QUERIES = [
    '"sagefault-sigid2-all-ruby.rb"',
    '"writeup-RZ137-SigID2-madness.pdf"',
    '"Steganography-137-SigID Level2.pdf"',
    '"SigID Level 2" "GNU Radio"',
    '"SigID Level 2" "flag is"',
    '"RingZer0" "SigID Level 2" "flag"',
    '"58196f3e73a495996056d98ba70f230e"',
    '"USE GNU RADIO" "ringzer0"',
    '"Close to the solution" "ringzer0team.com"',
]


def fetch(url):
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; ctf-snippet-harvest/1.0)",
            "Accept-Language": "en-US,en;q=0.8",
        },
    )
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.geturl(), r.read().decode("utf-8", "replace")


def textify(s):
    s = re.sub(r"<script.*?</script>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def snippets(body, needles):
    text = textify(body)
    out = []
    for needle in needles:
        for m in re.finditer(re.escape(needle), text, re.I):
            out.append(text[max(0, m.start() - 180):m.end() + 260])
    for pat in [r"flag.{0,80}", r"GNU Radio.{0,120}", r"sigid.{0,120}", r"58196.{0,120}"]:
        for m in re.finditer(pat, text, re.I):
            out.append(m.group(0))
    seen = set()
    for s in out:
        s = s.strip()
        if s and s not in seen:
            seen.add(s)
            print("SNIP", s[:500])


def main():
    for q in QUERIES:
        print(f"=== QUERY {q}")
        urls = [
            "https://duckduckgo.com/html/?q=" + urllib.parse.quote(q),
            "https://www.bing.com/search?q=" + urllib.parse.quote(q),
        ]
        for url in urls:
            print(f"--- ENGINE {url}")
            try:
                final, body = fetch(url)
            except Exception as e:
                print(f"ERROR {type(e).__name__}: {e}")
                continue
            print("FINAL", final, "LEN", len(body))
            hrefs = sorted(set(re.findall(r'href=["\\\']([^"\\\']+)["\\\']', body, re.I)))
            for h in hrefs[:30]:
                if any(x.lower() in h.lower() for x in ["sigid", "ringzer0", "58196", "writeup", "sagefault"]):
                    print("HREF", html.unescape(h))
            snippets(body, ["SigID", "sigid", "58196", "GNU Radio", "flag", "sagefault", "writeup"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
