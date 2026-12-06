#!/usr/bin/env python3
"""Try a small set of static routes for the leaked writeup PDF filename."""
from __future__ import annotations

import hashlib
import pathlib
import subprocess
import urllib.parse


OUT = pathlib.Path("solve/attempt-codex-01/pdf_filename_routes")
OUT.mkdir(exist_ok=True)

fname = "Steganography-355-Reading Through the Cloud.pdf"
encoded = urllib.parse.quote(fname)
variants = [
    fname,
    encoded,
    fname.replace(" ", "%20"),
    fname.replace(" ", "_"),
    fname.replace(" ", "-"),
]
bases = [
    "https://ringzer0ctf.com/writeups/",
    "https://ringzer0ctf.com/uploads/writeups/",
    "https://ringzer0ctf.com/files/writeups/",
    "https://ringzer0ctf.com/challenges/wu/",
    "https://ringzer0ctf.com/pdf/",
]

idx = 0
for base in bases:
    for var in variants:
        idx += 1
        url = base + var
        dest = OUT / f"{idx:02d}.body"
        proc = subprocess.run(
            ["curl", "-L", "--max-time", "10", "-A", "ctf-readonly-recon/1.0", "-sS", "-D", str(OUT / f"{idx:02d}.headers"), "-o", str(dest), url],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        data = dest.read_bytes() if dest.exists() else b""
        magic = data[:8]
        title = "-"
        if data.startswith(b"<!"):
            text = data[:2000].decode(errors="replace")
            if "<title>" in text:
                title = text.split("<title>", 1)[1].split("</title>", 1)[0].strip()
        print(f"{idx:02d} rc={proc.returncode} bytes={len(data)} sha256={hashlib.sha256(data).hexdigest() if data else '-'} magic={magic!r} title={title} url={url}")
