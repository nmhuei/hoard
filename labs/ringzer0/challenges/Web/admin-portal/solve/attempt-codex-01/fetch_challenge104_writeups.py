#!/usr/bin/env python3
import json
import os
import re
import subprocess
import urllib.request

API = "https://ringzer0ctf.com/api/user/writeups/{uid}/100"
WUS = "https://ringzer0ctf.com/challenges/wu/104/?doc={doc}"
OUTDIR = "/work/solve/attempt-codex-01/writeup_docs"
os.makedirs(OUTDIR, exist_ok=True)

def fetch(url, limit=None):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-recon-codex/1.0"})
    with urllib.request.urlopen(req, timeout=25) as resp:
        data = resp.read() if limit is None else resp.read(limit)
        return resp.status, resp.geturl(), resp.headers, data

def collect_ids():
    status, final, headers, data = fetch("https://ringzer0ctf.com/api/challenge/writeups/104")
    users = json.loads(data.decode())["data"]["users"]
    ids = []
    for u in users[:25]:
        uid = u["user"]["id"]
        try:
            _, _, _, body = fetch(API.format(uid=uid))
        except Exception as exc:
            print(f"user {uid} api error {exc}")
            continue
        j = json.loads(body.decode())
        for cat in j.get("data", {}).get("categories", []):
            for chal in cat.get("category", {}).get("challenges", []):
                c = chal.get("challenge", {})
                if c.get("id") == 104:
                    for wu in c.get("writeUp", []):
                        ids.append((uid, wu.get("id"), wu.get("approved"), wu.get("receivedTime")))
    # preserve order, unique doc ids
    seen = set()
    uniq = []
    for row in ids:
        if row[1] not in seen:
            seen.add(row[1])
            uniq.append(row)
    return uniq

ids = collect_ids()
print("DOC_CANDIDATES", ids)

for uid, doc, approved, received in ids:
    url = WUS.format(doc=doc)
    try:
        status, final, headers, data = fetch(url)
    except Exception as exc:
        print(f"doc={doc} ERROR {type(exc).__name__}: {exc}")
        continue
    ctype = headers.get("content-type", "")
    cdisp = headers.get("content-disposition", "")
    head = data[:20]
    print(f"doc={doc} uid={uid} approved={approved} status={status} final={final} ctype={ctype} cdisp={cdisp} bytes={len(data)} head={head!r}")
    if data.startswith(b"%PDF") or "pdf" in ctype.lower() or ".pdf" in cdisp.lower():
        pdf_path = os.path.join(OUTDIR, f"ch104_doc_{doc}.pdf")
        txt_path = os.path.join(OUTDIR, f"ch104_doc_{doc}.txt")
        with open(pdf_path, "wb") as f:
            f.write(data)
        try:
            subprocess.run(["pdftotext", pdf_path, txt_path], check=True, timeout=20)
            text = open(txt_path, "r", encoding="utf-8", errors="replace").read()
        except Exception as exc:
            text = f"PDF_TEXT_ERROR {type(exc).__name__}: {exc}"
        print(f"TEXT doc={doc}")
        print(text[:3000])
        flags = sorted(set(re.findall(r"FLAG-[A-Za-z0-9_{}@!#$%^&*().,+=:/?<>~`'\"|\\[\\]-]+", text)))
        print("FLAGS", flags)
