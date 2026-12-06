#!/usr/bin/env python3
import os
import re
import subprocess
import urllib.request

DOCS = [492, 1061, 1163, 1135, 1136, 1137, 1142, 1150, 1152, 1155, 1171]
OUTDIR = "/work/solve/attempt-codex-01/writeup_docs"
os.makedirs(OUTDIR, exist_ok=True)

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-recon-codex/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.status, resp.geturl(), resp.headers, resp.read()

for doc in DOCS:
    url = f"https://ringzer0ctf.com/challenges/wu/104/?doc={doc}"
    try:
        status, final, headers, data = fetch(url)
    except Exception as exc:
        print(f"doc={doc} ERROR {type(exc).__name__}: {exc}")
        continue
    ctype = headers.get("content-type", "")
    cdisp = headers.get("content-disposition", "")
    print(f"doc={doc} status={status} final={final} type={ctype} disp={cdisp} bytes={len(data)} head={data[:16]!r}")
    if data.startswith(b"%PDF"):
        pdf = os.path.join(OUTDIR, f"ch104_doc_{doc}.pdf")
        txt = os.path.join(OUTDIR, f"ch104_doc_{doc}.txt")
        open(pdf, "wb").write(data)
        try:
            subprocess.run(["pdftotext", pdf, txt], check=True, timeout=20)
            text = open(txt, encoding="utf-8", errors="replace").read()
        except Exception as exc:
            text = f"pdftotext failed: {exc}"
        print(f"TEXT_START doc={doc}")
        print(text[:5000])
        print(f"TEXT_END doc={doc}")
        print("FLAGS", sorted(set(re.findall(r"FLAG-[A-Za-z0-9_{}@!#$%^&*().,+=:/?<>~`'\"|\\[\\]-]+", text))))
    else:
        plain = re.sub(rb"<[^>]+>", b" ", data[:2000])
        plain = re.sub(rb"\\s+", b" ", plain)
        print("HTML_SAMPLE", plain.decode("utf-8", "replace")[:1200])
