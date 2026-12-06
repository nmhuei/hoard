#!/usr/bin/env python3
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

URL = "https://www.itgovernance.co.uk/blog/63-of-data-breaches-involve-weak-default-or-stolen-passwords"
BASE = Path(__file__).resolve().parent


def get(url):
    req = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urlopen(req, timeout=25).read()


def main():
    cdx = (
        "https://web.archive.org/cdx?url="
        + quote(URL, safe="")
        + "&output=json&fl=timestamp,original,statuscode,mimetype,digest&filter=statuscode:200&collapse=digest"
    )
    rows = json.loads(get(cdx).decode())
    print(f"captures={max(0, len(rows)-1)}")
    for row in rows[1:8]:
        print("capture", row)
    if len(rows) <= 1:
        return 2
    # Prefer earliest 2016-era capture because the challenge statement links the original article.
    ts = rows[1][0]
    archived = f"https://web.archive.org/web/{ts}id_/{URL}"
    data = get(archived)
    out = BASE / f"article.wayback.{ts}.html"
    out.write_bytes(data)
    text = data.decode("utf-8", "replace")
    plain = re.sub(r"<script\\b.*?</script>", " ", text, flags=re.I | re.S)
    plain = re.sub(r"<style\\b.*?</style>", " ", plain, flags=re.I | re.S)
    plain = re.sub(r"<[^>]+>", " ", plain)
    plain = re.sub(r"\\s+", " ", plain)
    print(f"saved={out} bytes={len(data)}")
    for pat in [
        r"(?i).{0,100}(?:password|default|stolen|weak|credentials|APT|hacking).{0,180}",
        r"(?i)\\b(?:flag|rz|ringzer0|ctf)[-_\\{:\\[]?[A-Za-z0-9_{}\\-:]{4,80}",
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}",
    ]:
        print("\\nPATTERN", pat)
        seen = set()
        for m in re.finditer(pat, plain):
            s = m.group(0).strip()
            if s not in seen:
                seen.add(s)
                print(s[:300])
            if len(seen) >= 40:
                break
    return 0


if __name__ == "__main__":
    sys.exit(main())
