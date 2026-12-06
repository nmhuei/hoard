#!/usr/bin/env python3
import json
import os
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

BASE = "https://nhnc.ic3dt3a.org"
TOKEN = os.environ.get("CTFD_TOKEN", "")
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"


def get(path):
    req = Request(BASE + path, headers={"Authorization": f"Token {TOKEN}", "User-Agent": UA})
    try:
        with urlopen(req, timeout=12) as resp:
            return resp.status, dict(resp.headers), resp.read(500_000)
    except HTTPError as e:
        return e.code, dict(e.headers), e.read(200_000)
    except URLError as e:
        return "ERR", {}, str(e).encode()


def main():
    status, headers, body = get("/api/v1/challenges")
    print(f"LIST status={status} ctype={headers.get('Content-Type','')} len={len(body)}")
    text = body.decode("utf-8", "replace")
    if status != 200:
        print(text[:2000])
        return
    data = json.loads(text)
    rows = data.get("data", [])
    for row in rows:
        if "login" in row.get("name", "").lower() or row.get("category") == "LemonTea":
            print(json.dumps(row, ensure_ascii=False))
            cid = row.get("id")
            dstatus, dheaders, dbody = get(f"/api/v1/challenges/{cid}")
            print(f"DETAIL id={cid} status={dstatus} ctype={dheaders.get('Content-Type','')} len={len(dbody)}")
            print(dbody.decode("utf-8", "replace")[:5000])


if __name__ == "__main__":
    main()
