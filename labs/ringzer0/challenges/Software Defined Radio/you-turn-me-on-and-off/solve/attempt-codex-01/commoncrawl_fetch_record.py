#!/usr/bin/env python3
import gzip
import io
import json
import os
import re
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "work", "commoncrawl_probe")
RECORD = {
    "url": "https://www.radionugget.com/en/blog/onandoff",
    "timestamp": "20260218004345",
    "status": "200",
    "mime": "text/html",
    "digest": "YGXTH3G5F4XOXZ4NYBZR7OW7ENTLYB7K",
    "length": "9482",
    "offset": "759322819",
    "filename": "crawl-data/CC-MAIN-2026-08/segments/1770395863965.96/warc/CC-MAIN-20260217225554-20260218015554-00080.warc.gz",
}


def main():
    os.makedirs(OUT, exist_ok=True)
    start = int(RECORD["offset"])
    length = int(RECORD["length"])
    end = start + length - 1
    url = "https://data.commoncrawl.org/" + RECORD["filename"]
    req = urllib.request.Request(url, headers={"Range": f"bytes={start}-{end}", "User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        blob = r.read()
    open(os.path.join(OUT, "radionugget_cc_record.gz"), "wb").write(blob)
    try:
        raw = gzip.decompress(blob)
    except Exception:
        raw = blob
    open(os.path.join(OUT, "radionugget_cc_record.raw"), "wb").write(raw)
    text = raw.decode("utf-8", "replace")
    print("RAW_LEN", len(raw))
    # HTTP payload begins after the first double CRLF following WARC headers and another after HTTP headers.
    parts = text.split("\r\n\r\n", 2)
    payload = parts[-1] if len(parts) >= 3 else text
    open(os.path.join(OUT, "radionugget_cc_payload.html"), "w", encoding="utf-8").write(payload)
    print(payload[:1000])
    for needle in ["FLAG-", "sdr-challenge1", "47fa32", "Pause", "onandoff", "black", "images/blog"]:
        for m in re.finditer(re.escape(needle), payload, re.I):
            print("HIT", needle, payload[max(0, m.start() - 500):m.start() + 1200])
            break
    hrefs = sorted(set(re.findall(r'(?:src|href)=["\']([^"\']+)["\']', payload)))
    for h in hrefs:
        if "onandoff" in h or "blog" in h or "_next" in h:
            print("REF", h)


if __name__ == "__main__":
    main()
