#!/usr/bin/env python3
import requests

ROOT = "http://challenges.ringzer0ctf.com:10327"
s = requests.Session()

for url in [
    ROOT + "/",
    ROOT + "/getimage.php?id=1&quality=75",
    ROOT + "/getimage.php?id=1&quality=75",
]:
    r = s.get(url, timeout=10)
    print("==", url)
    print("status", r.status_code, "url", r.url, "len", len(r.content))
    for k, v in r.headers.items():
        print(k + ":", v)
    print("cookies", s.cookies.get_dict())
