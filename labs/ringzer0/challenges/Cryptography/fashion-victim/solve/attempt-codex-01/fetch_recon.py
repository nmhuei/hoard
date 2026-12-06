#!/usr/bin/env python3
from pathlib import Path
from urllib.parse import urljoin, urlparse
import re
import urllib.request

BASE = "https://ringzer0ctf.com/challenges_page/tv_091091d3cfcf927ea012e773b60f9010.html"
OUT = Path(__file__).resolve().parent / "recon"
OUT.mkdir(exist_ok=True)

def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "codex-ctf-recon/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read()

page = fetch(BASE)
(OUT / "page.html").write_bytes(page)
text = page.decode("utf-8", "replace")

refs = set()
for pat in [
    r'''(?:src|href)\s*=\s*["']([^"']+)["']''',
    r'''url\(["']?([^"')]+)["']?\)''',
]:
    for m in re.finditer(pat, text, re.I):
        ref = m.group(1).strip()
        if ref and not ref.startswith(("data:", "javascript:", "#")):
            refs.add(urljoin(BASE, ref))

print(f"saved page: {OUT / 'page.html'} ({len(page)} bytes)")
for url in sorted(refs):
    parsed = urlparse(url)
    name = Path(parsed.path).name or "index"
    target = OUT / name
    try:
        data = fetch(url)
        target.write_bytes(data)
        print(f"asset {url} -> {target.name} ({len(data)} bytes)")
    except Exception as exc:
        print(f"asset {url} fetch failed: {exc}")
