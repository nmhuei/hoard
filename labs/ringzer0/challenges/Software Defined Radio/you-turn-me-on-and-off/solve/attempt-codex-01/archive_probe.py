#!/usr/bin/env python3
import json
import os
import urllib.parse
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "work", "archive_probe")
MD5 = "2e76cce22d72041586086baa6ef09e66"
TARGETS = [
    f"https://ringzer0ctf.com/files/{MD5}.zip",
    f"https://ringzer0ctf.com/download/{MD5}.zip",
    f"https://ringzer0ctf.com/download/{MD5}",
    f"https://ringzer0ctf.com/challenges/332",
    "https://ringzer0ctf.com/challenges/332/download",
]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def main():
    os.makedirs(OUT, exist_ok=True)
    for target in TARGETS:
        cdx = (
            "https://web.archive.org/cdx?url="
            + urllib.parse.quote(target, safe="")
            + "&output=json&fl=timestamp,original,statuscode,mimetype,digest,length&filter=statuscode:200"
        )
        try:
            data = get(cdx)
            parsed = json.loads(data)
        except Exception as e:
            print("ERR", target, repr(e))
            continue
        print("TARGET", target, "ROWS", max(0, len(parsed) - 1))
        print(json.dumps(parsed[:8], indent=2))
        name = urllib.parse.quote(target, safe="")
        with open(os.path.join(OUT, name + ".json"), "w") as f:
            json.dump(parsed, f, indent=2)


if __name__ == "__main__":
    main()
