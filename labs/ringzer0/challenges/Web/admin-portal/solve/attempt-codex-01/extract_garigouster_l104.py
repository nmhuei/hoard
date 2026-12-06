#!/usr/bin/env python3
import os
import re
import subprocess
import urllib.request
import zipfile

RAW = "https://raw.githubusercontent.com/garigouster/CTF/35e5ff072dabf4b4bad1735d9be3645a6bb0135d/RingZer0%20Team/Web/RZTOC-l104.zip"
OUTDIR = "/work/solve/attempt-codex-01/garigouster_l104"
ZIPPATH = os.path.join(OUTDIR, "RZTOC-l104.zip")
os.makedirs(OUTDIR, exist_ok=True)

req = urllib.request.Request(RAW, headers={"User-Agent": "ctf-recon-codex/1.0"})
data = urllib.request.urlopen(req, timeout=30).read()
open(ZIPPATH, "wb").write(data)
print(f"ZIP bytes={len(data)} path={ZIPPATH} head={data[:8]!r}")

with zipfile.ZipFile(ZIPPATH) as zf:
    print("ZIP_NAMES", zf.namelist())
    zf.extractall(OUTDIR)

for root, _, files in os.walk(OUTDIR):
    for name in files:
        path = os.path.join(root, name)
        rel = os.path.relpath(path, OUTDIR)
        print(f"FILE {rel} bytes={os.path.getsize(path)}")
        lower = name.lower()
        text = ""
        if lower.endswith((".txt", ".md", ".html", ".htm", ".php", ".js", ".py", ".csv")):
            text = open(path, "r", encoding="utf-8", errors="replace").read()
        elif lower.endswith(".pdf"):
            txt = path + ".txt"
            try:
                subprocess.run(["pdftotext", path, txt], check=True, timeout=20)
                text = open(txt, "r", encoding="utf-8", errors="replace").read()
            except Exception as exc:
                text = f"PDF_TEXT_ERROR {type(exc).__name__}: {exc}"
        elif lower.endswith((".docx", ".odt")):
            try:
                out = subprocess.check_output(["python3", "-c", "import zipfile,sys,re; z=zipfile.ZipFile(sys.argv[1]); print('\\n'.join(re.sub('<[^>]+>',' ', z.read(n).decode('utf-8','ignore')) for n in z.namelist() if n.endswith('.xml'))) ", path], timeout=20)
                text = out.decode("utf-8", "replace")
            except Exception as exc:
                text = f"DOC_TEXT_ERROR {type(exc).__name__}: {exc}"
        if text:
            print(f"TEXT_START {rel}")
            print(text[:8000])
            print(f"TEXT_END {rel}")
            flags = sorted(set(re.findall(r"FLAG-[A-Za-z0-9_{}@!#$%^&*().,+=:/?<>~`'\"|\\[\\]-]+", text)))
            print("FLAGS", flags)
