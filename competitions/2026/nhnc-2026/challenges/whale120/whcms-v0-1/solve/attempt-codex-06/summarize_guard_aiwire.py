#!/usr/bin/env python3
import json
import re
from pathlib import Path


ATT = Path("/work/solve/attempt-codex-06") if Path("/work").exists() else Path(__file__).resolve().parent
BIN = ATT / "whws_inner.elf"
OUTDIR = ATT / "guard_aiwire"
OUT = OUTDIR / "summary.json"
OUT_MD = OUTDIR / "summary.md"


def read(path):
    return path.read_text(errors="replace") if path.exists() else ""


def ascii_runs(blob, min_len=4):
    runs = []
    cur = bytearray()
    start = 0
    for i, b in enumerate(blob):
        if 32 <= b <= 126 or b in (9, 10, 13):
            if not cur:
                start = i
            cur.append(b)
        else:
            if len(cur) >= min_len:
                runs.append({"off": start, "text": cur.decode("latin-1", "replace")})
            cur = bytearray()
    if len(cur) >= min_len:
        runs.append({"off": start, "text": cur.decode("latin-1", "replace")})
    return runs


def parse_sections():
    txt = read(OUTDIR / "sections.txt")
    rows = []
    for line in txt.splitlines():
        m = re.match(r"\s*\[\s*\d+\]\s+(\S+)\s+\S+\s+([0-9a-fA-F]+)\s+([0-9a-fA-F]+)\s+([0-9a-fA-F]+)", line)
        if not m:
            continue
        name, vaddr, off, size = m.groups()
        if name.startswith(".whcms"):
            rows.append({"name": name, "vaddr": int(vaddr, 16), "off": int(off, 16), "size": int(size, 16)})
    return rows


def section_bytes(sec):
    return BIN.read_bytes()[sec["off"] : sec["off"] + sec["size"]]


def disasm_hits():
    hits = {}
    for path in sorted(OUTDIR.glob("disasm_*.txt")):
        text = read(path)
        salient = []
        for line in text.splitlines():
            if any(k in line for k in ["0x00012020", "call", "cmp", "mov", "xor", "ret", "section..whcms", "str."]):
                salient.append(line)
        hits[path.name] = salient[:220]
    return hits


def main():
    secs = parse_sections()
    sec_reports = []
    for sec in secs:
        blob = section_bytes(sec)
        runs = ascii_runs(blob)
        sec_reports.append({**sec, "ascii_runs": runs[:50], "ascii_count": len(runs), "entropyish_unique_bytes": len(set(blob))})
    result = {
        "sections": sec_reports,
        "xrefs": read(OUTDIR / "r2_xrefs.txt").splitlines(),
        "disasm": disasm_hits(),
    }
    OUT.write_text(json.dumps(result, indent=2) + "\n")

    md = ["# Guard/AI-wire audit", ""]
    md.append("## Sections")
    for sec in sec_reports:
        md.append(f"- `{sec['name']}` vaddr=0x{sec['vaddr']:x} off=0x{sec['off']:x} size=0x{sec['size']:x} unique={sec['entropyish_unique_bytes']} ascii_runs={sec['ascii_count']}")
        for run in sec["ascii_runs"][:8]:
            txt = run["text"].replace("\n", "\\n")
            md.append(f"  - +0x{run['off']:x}: `{txt[:140]}`")
    md.append("")
    md.append("## Xrefs")
    for line in result["xrefs"][:200]:
        md.append(f"    {line}")
    md.append("")
    md.append("## Disasm salient")
    for name, lines in result["disasm"].items():
        md.append(f"### {name}")
        for line in lines[:120]:
            md.append(f"    {line}")
    OUT_MD.write_text("\n".join(md) + "\n")
    print(json.dumps({"sections": len(sec_reports), "out": str(OUT), "md": str(OUT_MD)}, indent=2))


if __name__ == "__main__":
    main()
