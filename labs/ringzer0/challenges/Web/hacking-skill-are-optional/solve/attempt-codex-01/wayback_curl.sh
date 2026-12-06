#!/bin/sh
set -eu
base="$(dirname "$0")"
url='https://www.itgovernance.co.uk/blog/63-of-data-breaches-involve-weak-default-or-stolen-passwords'
encoded='https%3A%2F%2Fwww.itgovernance.co.uk%2Fblog%2F63-of-data-breaches-involve-weak-default-or-stolen-passwords'
cdx="https://web.archive.org/cdx?url=$encoded&output=json&fl=timestamp,original,statuscode,mimetype,digest&filter=statuscode:200&collapse=digest"
curl --max-time 70 -sS -A 'Mozilla/5.0' "$cdx" -o "$base/wayback_cdx.json"
python3 - "$base/wayback_cdx.json" "$url" "$base" <<'PY'
import json, sys, urllib.request, re
cdx_path, url, base = sys.argv[1:]
rows = json.load(open(cdx_path))
print("captures", max(0, len(rows)-1))
for row in rows[1:10]:
    print("row", row)
if len(rows) > 1:
    ts = rows[1][0]
    archived = f"https://web.archive.org/web/{ts}id_/{url}"
    req = urllib.request.Request(archived, headers={"User-Agent":"Mozilla/5.0"})
    data = urllib.request.urlopen(req, timeout=45).read()
    out = f"{base}/article.wayback.{ts}.html"
    open(out, "wb").write(data)
    text = data.decode("utf-8", "replace")
    plain = re.sub(r"<[^>]+>", " ", text)
    plain = re.sub(r"\s+", " ", plain)
    print("saved", out, len(data))
    for word in ["password", "default", "stolen", "weak", "credentials", "APT", "hacking"]:
        i = plain.lower().find(word.lower())
        if i >= 0:
            print("SNIP", word, plain[max(0, i-180):i+360])
PY
