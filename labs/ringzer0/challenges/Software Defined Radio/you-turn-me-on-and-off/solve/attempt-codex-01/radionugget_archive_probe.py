#!/usr/bin/env python3
import hashlib
import json
import os
import re
import urllib.parse
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "work", "radionugget_archive")
TARGETS = [
    "https://www.radionugget.com/en/blog/onandoff",
    "https://www.radionugget.com/images/blog/2024/onandoff/onandoff1.webp",
    "https://www.radionugget.com/images/blog/2024/onandoff/onandoff2.webp",
    "https://www.radionugget.com/images/blog/2024/onandoff/onandoff3.svg",
    "https://www.radionugget.com/images/blog/2024/onandoff/onandoff4.webp",
    "https://www.radionugget.com/images/blog/2024/onandoff/onandoff5.webp",
    "https://www.radionugget.com/images/blog/2024/onandoff/onandoff6.webp",
]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.geturl(), r.headers.get("content-type", ""), r.read()


def save(name, body):
    path = os.path.join(OUT, name)
    with open(path, "wb") as f:
        f.write(body)
    return path


def cdx(target):
    url = (
        "https://web.archive.org/cdx?url="
        + urllib.parse.quote(target, safe="")
        + "&output=json&fl=timestamp,original,statuscode,mimetype,digest,length&filter=statuscode:200"
    )
    _, _, body = fetch(url)
    return json.loads(body)


def replay(timestamp, target):
    return f"https://web.archive.org/web/{timestamp}id_/{target}"


def main():
    os.makedirs(OUT, exist_ok=True)
    for target in TARGETS:
        print("== TARGET", target)
        try:
            rows = cdx(target)
        except Exception as e:
            print("CDX_ERR", repr(e))
            continue
        print("ROWS", max(0, len(rows) - 1))
        print(json.dumps(rows[:12], indent=2))
        save(re.sub(r"[^A-Za-z0-9]+", "_", target)[:150] + ".cdx.json", json.dumps(rows, indent=2).encode())
        # Fetch up to first, last, and any unique digest snapshots.
        seen = set()
        picks = []
        for row in rows[1:]:
            key = row[4] if len(row) > 4 else row[0]
            if key not in seen:
                seen.add(key)
                picks.append(row)
        if len(picks) > 3:
            picks = [picks[0], picks[len(picks) // 2], picks[-1]]
        for row in picks[:4]:
            ts = row[0]
            try:
                final, ctype, body = fetch(replay(ts, target))
            except Exception as e:
                print("REPLAY_ERR", ts, repr(e))
                continue
            name = re.sub(r"[^A-Za-z0-9]+", "_", target)[:100] + f"_{ts}.body"
            path = save(name, body)
            print("REPLAY", ts, ctype, len(body), hashlib.md5(body).hexdigest(), path)
            text = body.decode("utf-8", "replace")
            for needle in ["FLAG-", "sdr-challenge1", "47fa32", "Pause", "onandoff6", "black"]:
                idx = text.lower().find(needle.lower())
                if idx >= 0:
                    print("HIT", needle, text[max(0, idx - 250):idx + 500])
                    break


if __name__ == "__main__":
    main()
