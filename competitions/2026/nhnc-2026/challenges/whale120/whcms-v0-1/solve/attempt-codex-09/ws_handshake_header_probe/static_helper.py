#!/usr/bin/env python3
from __future__ import annotations
import json
import re
import subprocess
from pathlib import Path

ROOT = Path("/work")
OUT = ROOT / "solve" / "attempt-codex-09" / "ws_handshake_header_probe"
INNER = ROOT / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"

def run(cmd, timeout=90):
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout)

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rabin = run(["rabin2", "-zzj", str(INNER)], timeout=90)
    (OUT / "rabin2_zzj.stdout").write_text(rabin.stdout)
    (OUT / "rabin2_zzj.stderr").write_text(rabin.stderr)
    try:
        raw = json.loads(rabin.stdout)
        strings = raw.get("strings", raw if isinstance(raw, list) else [])
    except Exception as exc:
        strings = []
        raw = {"parse_error": repr(exc)}
    terms = re.compile(r"(websocket|sec-|upgrade|connection|http|host|origin|protocol|version|key|cookie|authorization|x-|get |\\r\\n|ready|auth|required|process|message)", re.I)
    hits = []
    for row in strings:
        s = str(row.get("string", row.get("name", "")))
        if terms.search(s):
            hits.append({"vaddr": row.get("vaddr") or row.get("paddr"), "paddr": row.get("paddr"), "size": row.get("size"), "string": s})
    xrefs = []
    for hit in hits[:80]:
        addr = hit.get("vaddr")
        if addr is None:
            continue
        r2 = run(["r2", "-q", "-A", "-c", f"axt @ {addr}", "-c", "q", str(INNER)], timeout=45)
        xrefs.append({"string": hit["string"], "addr": addr, "stdout": r2.stdout, "stderr": r2.stderr})
    focus = run([
        "r2", "-q", "-A",
        "-c", "pdf @ 0x4150",
        "-c", "q",
        str(INNER),
    ], timeout=90)
    (OUT / "fcn_4150.pdf.txt").write_text(focus.stdout)
    (OUT / "fcn_4150.pdf.stderr").write_text(focus.stderr)
    report = {
        "rabin_rc": rabin.returncode,
        "strings_total": len(strings),
        "header_like_hits": hits,
        "xrefs": xrefs,
        "focus_terms": {
            term: focus.stdout.lower().count(term)
            for term in ["sec-websocket", "upgrade", "connection", "authorization", "cookie", "protocol", "origin", "readflag", "flag.txt", "process", "message", "auth required"]
        },
    }
    (OUT / "static_report.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"strings_total": len(strings), "hit_count": len(hits), "focus_terms": report["focus_terms"]}, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
