#!/usr/bin/env python3
import re
import requests

BASE = "http://chal2.teagod.tech:3000"
USER = "cx6cd5df0dc54a"
PW = "Pw!4a0bc3cf10cf272f"
BID = "14"

s = requests.Session()
r = s.post(BASE + "/login", data={"username": USER, "password": PW}, timeout=10)
r.raise_for_status()
r = s.get(BASE + f"/books/{BID}", timeout=10)
r.raise_for_status()
m = re.search(r"NHNC\{[^}]+\}", r.text)
if not m:
    raise SystemExit("flag not found in live admin comment")
print(m.group(0))
