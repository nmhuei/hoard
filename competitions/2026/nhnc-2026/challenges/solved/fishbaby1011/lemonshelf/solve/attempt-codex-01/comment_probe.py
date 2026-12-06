#!/usr/bin/env python3
import requests

BASE = "http://chal2.teagod.tech:3000"
USER = "cx6cd5df0dc54a"
PW = "Pw!4a0bc3cf10cf272f"
BID = "14"

s = requests.Session()
print(s.post(BASE + "/login", data={"username": USER, "password": PW}, timeout=10).url)
for body in [
    {"content": "owner-json-comment-probe"},
    "content=owner-form-comment-probe",
]:
    if isinstance(body, dict):
        r = s.post(BASE + f"/api/books/{BID}/comments", json=body, timeout=10)
    else:
        r = s.post(BASE + f"/api/books/{BID}/comments", data=body, headers={"Content-Type": "application/x-www-form-urlencoded"}, timeout=10)
    print(r.status_code, r.headers.get("content-type"), r.text[:500])
print(s.get(BASE + f"/books/{BID}", timeout=10).text[-2000:])
