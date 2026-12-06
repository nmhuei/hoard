#!/usr/bin/env python3
import json
import os
import urllib.parse
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "archive_writeup_probe")
TARGETS = [
    "https://ringzer0ctf.com/challenges/wu/334/?doc=12727",
    "https://ringzer0ctf.com/profile/21514/theindian",
    "https://ringzer0ctf.com/files/SDR-334-Don%20t%20Flip%20Out%20Thomas.pdf",
    "https://ringzer0ctf.com/files/writeups/SDR-334-Don%20t%20Flip%20Out%20Thomas.pdf",
]
INDEXES = [
    "CC-MAIN-2026-08",
    "CC-MAIN-2025-51",
    "CC-MAIN-2025-38",
    "CC-MAIN-2025-30",
]


def fetch(url, timeout=25):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-archive-writeup-probe/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.geturl(), r.headers.get_content_type(), r.read()


def save(name, data):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name)
    with open(path, "wb") as f:
        f.write(data)
    return path


def main():
    os.makedirs(OUT, exist_ok=True)
    for target in TARGETS:
        cdx = "https://web.archive.org/cdx" + "?" + urllib.parse.urlencode({
            "url": target,
            "output": "json",
            "fl": "timestamp,original,statuscode,mimetype,digest",
            "filter": "statuscode:200",
            "collapse": "digest",
        })
        try:
            status, final, ctype, data = fetch(cdx)
        except Exception as exc:
            print(f"WAYBACK_ERR {target}: {exc}")
        else:
            path = save("wayback_" + str(abs(hash(target))) + ".json", data)
            print(f"WAYBACK {target} -> {status} {ctype} {len(data)} {path}")
            print(data.decode("utf-8", "replace")[:1000])
        for idx in INDEXES:
            cc = f"https://index.commoncrawl.org/{idx}-index?" + urllib.parse.urlencode({
                "url": target,
                "output": "json",
            })
            try:
                status, final, ctype, data = fetch(cc, timeout=18)
            except Exception as exc:
                print(f"CC_ERR {idx} {target}: {exc}")
                continue
            path = save(f"cc_{idx}_{abs(hash(target))}.jsonl", data)
            lines = [ln for ln in data.decode("utf-8", "replace").splitlines() if ln.strip()]
            print(f"CC {idx} {target} -> {status} {ctype} lines={len(lines)} {path}")
            for ln in lines[:5]:
                try:
                    obj = json.loads(ln)
                except Exception:
                    print(ln[:500])
                    continue
                print("CC_HIT", obj.get("url"), obj.get("status"), obj.get("mime"), obj.get("filename"), obj.get("offset"), obj.get("length"))


if __name__ == "__main__":
    main()
