#!/usr/bin/env python3
import email.utils
import http.client
import re
from datetime import datetime, timezone
from urllib.parse import urlencode, urlparse

BASE = "http://challenges.ringzer0ctf.com:10085/"

# Public RingZer0 profile solve timestamps plus plausible early challenge-era times.
RAW_TIMES = [
    "2014-08-20 13:27:29",
    "2014-08-19 14:22:55",
    "2014-04-09 16:30:14",
    "2017-10-23 19:15:12",
    "2020-12-05 13:46:58",
    "2021-04-29 21:16:00",
    "2022-01-24 09:44:22",
    "2025-03-20 15:04:01",
    "Thu, 02 Jul 2026 21:38:30 +0000",
]


def post_date(date_text):
    p = urlparse(BASE)
    body = urlencode({"xml": f"<date>{date_text}</date>"})
    c = http.client.HTTPConnection(p.hostname, p.port, timeout=8)
    c.request("POST", "/api.php?xml", body=body, headers={"Content-Type": "application/x-www-form-urlencoded"})
    r = c.getresponse()
    data = r.read().decode("utf-8", "replace")
    c.close()
    return data


def variants(raw):
    out = [raw]
    try:
        dt = datetime.strptime(raw, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
        out.append(email.utils.format_datetime(dt))
        out.append(email.utils.format_datetime(dt).replace("+0000", " 0000"))
        out.append(dt.strftime("%a, %d %b %Y %H:%M:%S +0000"))
    except ValueError:
        pass
    return list(dict.fromkeys(out))


def main():
    seen = set()
    for raw in RAW_TIMES:
        for d in variants(raw):
            if d in seen:
                continue
            seen.add(d)
            resp = post_date(d)
            flag = re.findall(r"FLAG-[A-Za-z0-9_{}\\-]+", resp)
            changed = resp != d and resp != d.replace("+", " ")
            print(f"date={d!r} len={len(resp)} changed={changed} flags={flag} resp={resp[:200]!r}")


if __name__ == "__main__":
    main()
