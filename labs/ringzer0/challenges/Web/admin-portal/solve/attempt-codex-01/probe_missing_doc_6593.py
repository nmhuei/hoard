#!/usr/bin/env python3
import re
import sys
import urllib.error
import urllib.request

BASE = "https://ringzer0ctf.com"
tests = [
    "/challenges/wu/104/?doc=6593",
    "/challenges/wu/104?doc=6593",
    "/challenges/wu/104/6593",
    "/challenges/wu/104/6593/RZTOC-l104.pdf",
    "/challenges/wu/122/?doc=6593",
    "/challenges/wu/22/?doc=6593",
]

opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor())
opener.addheaders = [
    ("User-Agent", "Mozilla/5.0 ctf-recon"),
    ("Referer", BASE + "/profile/646/garigouster"),
]

for path in tests:
    url = BASE + path
    print("==", url)
    req = urllib.request.Request(url)
    try:
        resp = opener.open(req, timeout=20)
        data = resp.read(300000)
        final = resp.geturl()
        ctype = resp.headers.get("content-type", "")
        disp = resp.headers.get("content-disposition", "")
        print("status", resp.status, "final", final, "ctype", ctype, "disp", disp, "len", len(data))
    except urllib.error.HTTPError as e:
        data = e.read(50000)
        print("http_error", e.code, "final", e.geturl(), "ctype", e.headers.get("content-type", ""), "len", len(data))
    except Exception as e:
        print("error", type(e).__name__, e)
        continue
    print("prefix", data[:32])
    text = data.decode("latin1", "ignore")
    for pat in [r"FLAG-[A-Za-z0-9_{}:;,.@#$%^&*+=/\-]+", r"RZTOC-l104", r"login", r"Admin Portal"]:
        m = re.search(pat, text, re.I)
        if m:
            s = max(0, m.start() - 160)
            e = min(len(text), m.end() + 240)
            print("match", pat, repr(text[s:e]))
