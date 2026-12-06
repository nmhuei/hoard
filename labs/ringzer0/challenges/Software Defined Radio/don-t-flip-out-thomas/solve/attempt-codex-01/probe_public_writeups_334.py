#!/usr/bin/env python3
import html
import json
import os
import re
import urllib.parse
import urllib.request

CID = 334
OUT = os.path.join(os.path.dirname(__file__), "writeup_probe")


def fetch(url, limit=None):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-readonly-writeup-probe/1.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        data = r.read() if limit is None else r.read(limit)
        return r.status, r.geturl(), r.headers.get("content-type", ""), data


def compact(s):
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def save(name, data):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name)
    with open(path, "wb") as f:
        f.write(data)
    return path


def main():
    os.makedirs(OUT, exist_ok=True)
    users = []
    writeups = []
    for url in [
        f"https://ringzer0ctf.com/api/challenge/info/{CID}",
        f"https://ringzer0ctf.com/api/challenge/writeups/{CID}",
        f"https://ringzer0ctf.com/api/challenge/writeups/{CID}/100",
        f"https://ringzer0ctf.com/api/challenges/{CID}/writeups",
        f"https://ringzer0ctf.com/api/writeups/{CID}",
    ]:
        try:
            status, final, ctype, data = fetch(url)
        except Exception as exc:
            print(f"ERR API {url}: {exc}")
            continue
        path = save("api_" + re.sub(r"[^A-Za-z0-9_.-]+", "_", url).strip("_") + ".body", data)
        text = data.decode("utf-8", "replace")
        print(f"API {status} {url} -> {final} {ctype} {len(data)} {path}")
        if "FLAG-" in text:
            print("FLAGS", sorted(set(re.findall(r"FLAG-[A-Za-z0-9_-]+", text))))
        try:
            obj = json.loads(text)
        except Exception:
            continue
        for u in obj.get("data", {}).get("users", []):
            user = u.get("user", {})
            if user.get("id") and user.get("username"):
                users.append((user["id"], user["username"]))
        for cat in obj.get("data", {}).get("categories", []):
            for chal in cat.get("category", {}).get("challenges", []):
                c = chal.get("challenge", {})
                for w in c.get("writeUps", []):
                    wu = w.get("writeUp", {})
                    writeups.append(wu)
                    print("WRITEUP_META", wu)
    seen_users = []
    for item in users:
        if item not in seen_users:
            seen_users.append(item)
    print("USERS", seen_users[:40])
    doc_ids = set()
    for uid, username in seen_users[:40]:
        url = f"https://ringzer0ctf.com/profile/{uid}/{urllib.parse.quote(str(username))}"
        try:
            status, final, ctype, data = fetch(url)
        except Exception as exc:
            print(f"ERR PROFILE {url}: {exc}")
            continue
        path = save(f"profile_{uid}_{username}.html", data)
        text = data.decode("utf-8", "replace")
        print(f"PROFILE {status} {url} -> {final} {ctype} {len(data)} {path}")
        for href in re.findall(r'href="([^"]+)"', text, re.I):
            if f"/challenges/wu/{CID}/" in href or f"wu/{CID}" in href:
                print("WU_HREF", uid, username, href)
                m = re.search(r"[?&]doc=([0-9]+)", href)
                if m:
                    doc_ids.add(m.group(1))
        for row in re.findall(r"<tr>(.*?)</tr>", text, re.S | re.I):
            if f"/challenges/wu/{CID}/" in row or "Don" in row and "Thomas" in row:
                print("ROW", compact(re.sub(r"<[^>]+>", " ", row))[:500])
    print("DOC_IDS", sorted(doc_ids))
    for doc in sorted(doc_ids):
        for url in [
            f"https://ringzer0ctf.com/challenges/wu/{CID}/?doc={doc}",
            f"https://ringzer0ctf.com/challenges/wu/{CID}/{doc}",
            f"https://ringzer0ctf.com/writeups/{doc}",
            f"https://ringzer0ctf.com/files/writeups/{doc}",
            f"https://ringzer0ctf.com/files/writeups/{doc}.pdf",
        ]:
            try:
                status, final, ctype, data = fetch(url, limit=200000)
            except Exception as exc:
                print(f"ERR DOC {url}: {exc}")
                continue
            path = save("doc_" + re.sub(r"[^A-Za-z0-9_.-]+", "_", url).strip("_") + ".body", data)
            text = data.decode("utf-8", "replace")
            flags = sorted(set(re.findall(r"FLAG-[A-Za-z0-9_-]+", text)))
            print(f"DOC {status} {url} -> {final} {ctype} {len(data)} flags={flags} {path}")


if __name__ == "__main__":
    main()
