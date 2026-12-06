#!/usr/bin/env python3
import hashlib
import urllib.error
import urllib.request

CID = "232"
MD5 = "082af102c35fbf47600a8cccd0cdc6e1"
BASE = "https://ringzer0ctf.com"

PATHS = [
    f"/challenges/{CID}/download",
    f"/challenges/{CID}/file",
    f"/challenges/{CID}/files",
    f"/challenges/{CID}/download/{MD5}.zip",
    f"/challenges/download/{CID}",
    f"/download/{CID}",
    f"/download/{MD5}.zip",
    f"/downloads/{MD5}.zip",
    f"/files/{MD5}.zip",
    f"/d/{MD5}.zip",
    f"/d/{CID}",
    f"/d/{CID}.zip",
    f"/challenges/{CID}/{MD5}.zip",
    f"/challenges/232/082af102c35fbf47600a8cccd0cdc6e1.zip",
]


def fetch(path):
    url = BASE + path
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-intake-readonly/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            body = resp.read(4096)
            return resp.status, resp.geturl(), resp.headers.get("content-type", ""), body
    except urllib.error.HTTPError as e:
        return e.code, e.geturl(), e.headers.get("content-type", ""), e.read(4096)
    except Exception as e:
        return "ERR", url, type(e).__name__, str(e).encode()


def main():
    for path in PATHS:
        status, final, ctype, body = fetch(path)
        sig = hashlib.md5(body).hexdigest()
        zipish = body.startswith(b"PK\x03\x04")
        loginish = b"Website Login" in body or final.endswith("/login")
        print(f"{path} status={status} final={final} ctype={ctype} len={len(body)} md5_4k={sig} zip={zipish} login={loginish}")


if __name__ == "__main__":
    main()
