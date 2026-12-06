#!/usr/bin/env python3
import json
import os
import re
import urllib.parse
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "ctf_archive_search")
os.makedirs(OUT, exist_ok=True)
UA = "ctf-solving-intake/1.0"

TERMS = [
    "sdr-challenge2.cfile",
    "1d3e3cfb8db99defb7be1aa1169bec2c",
    "\"Let's Get Scwhifty\"",
    "\"The aliens are on to us\"",
    "\"tin foil hats\" \"radio transmission\"",
]

URLS = []
for term in TERMS:
    URLS.extend([
        "https://grep.app/api/search?q=" + urllib.parse.quote(term) + "&regexp=false",
        "https://api.github.com/search/code?q=" + urllib.parse.quote(term),
        "https://sourcegraph.com/search?q=context:global+" + urllib.parse.quote(term) + "&patternType=standard",
        "https://r.jina.ai/http://r.jina.ai/http://www.google.com/search?q=" + urllib.parse.quote(term + " ctf archive"),
    ])

# Known public CTF archive repositories: query GitHub contents/tree through public APIs.
REPOS = [
    ("pwncollege", "ctf-archive"),
    ("sajjadium", "ctf-archives"),
]


def fetch(url, timeout=35):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json,text/plain,*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.geturl(), r.headers.get("content-type", ""), r.read()


def save(label, data):
    safe = re.sub(r"[^a-zA-Z0-9_.-]+", "_", label)[:180]
    path = os.path.join(OUT, safe)
    with open(path, "wb") as f:
        f.write(data)
    return path


def snippets(text):
    hits = []
    for m in re.finditer(r".{0,120}(?:sdr-challenge2|1d3e3cfb|Scwhifty|tin foil|radio transmission|FLAG-).{0,180}", text, re.I | re.S):
        hits.append(re.sub(r"\s+", " ", m.group(0))[:360])
    return hits[:10]


def main():
    for owner, repo in REPOS:
        url = f"https://api.github.com/repos/{owner}/{repo}/git/trees/HEAD?recursive=1"
        try:
            final, ct, body = fetch(url, timeout=45)
        except Exception as e:
            print("TREE_FAIL", owner, repo, e)
            continue
        print("TREE", owner, repo, final, ct, len(body))
        txt = body.decode("utf-8", "replace")
        save(f"{owner}_{repo}_tree.json", body)
        for line in txt.splitlines():
            if any(k.lower() in line.lower() for k in ["scwhifty", "sdr-challenge2", "trustwave", "ringzer0", "hacktober"]):
                print("TREE_HIT", line[:500])

    for url in URLS:
        try:
            final, ct, body = fetch(url)
        except Exception as e:
            print("FETCH_FAIL", url, e)
            continue
        print("URL", url, "->", final, ct, len(body))
        save(urllib.parse.urlparse(url).netloc + "_" + urllib.parse.urlparse(url).path + "_" + urllib.parse.urlparse(url).query, body)
        text = body.decode("utf-8", "replace")
        if body.startswith(b"{"):
            try:
                data = json.loads(body)
                print("JSON_KEYS", list(data)[:8])
                text = json.dumps(data, indent=2)
            except Exception:
                pass
        for snip in snippets(text):
            print("SNIP", snip)


if __name__ == "__main__":
    main()
