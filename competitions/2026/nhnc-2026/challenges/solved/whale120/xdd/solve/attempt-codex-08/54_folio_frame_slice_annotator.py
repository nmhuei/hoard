#!/usr/bin/env python3
from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path("solve/attempt-codex-08")
ASM = ROOT / "53_folio_static_dataflow_extract.asm"
JSON_OUT = ROOT / "54_folio_frame_slice_annotator.json"
TEXT_OUT = ROOT / "54_folio_frame_slice_annotator.out"

FUNC_RE = re.compile(r"^([0-9a-f]+) <([^>]+)>:")
INSN_RE = re.compile(r"^\s*([0-9a-f]+):\s+[0-9a-f ]+\s+\t(.+)$")


def classify(insn: str) -> list[str]:
    tags: list[str] = []
    if "call" in insn and "_emalloc@plt" in insn:
        tags.append("alloc")
    if "call" in insn and "memcpy@plt" in insn:
        tags.append("memcpy")
    if "call" in insn and "add_assoc_str_ex@plt" in insn:
        tags.append("return-add-assoc")
    if "jmp" in insn and "add_assoc_str_ex@plt" in insn:
        tags.append("return-tail-add-assoc")
    if "call" in insn and "usleep@plt" in insn:
        tags.append("anti-debug-sleep")
    if any(op in insn for op in ["mov", "stos"]) and "[" in insn and "]" in insn:
        tags.append("memory-write" if re.search(r"\bmov\s+(BYTE|WORD|DWORD|QWORD) PTR \[", insn) else "memory-access")
    if "cmp" in insn and "0x3c" in insn:
        tags.append("proc-status-check")
    if "0x18" in insn and "[" in insn:
        tags.append("zend-string-val-or-header-offset")
    if "0x10" in insn and "[" in insn:
        tags.append("zend-string-len-offset")
    if "0x307" in insn:
        tags.append("zend-refcount/type-header")
    return tags


def main() -> int:
    lines = ASM.read_text().splitlines()
    in_func = False
    func = None
    rows = []
    for line in lines:
        fm = FUNC_RE.match(line)
        if fm:
            name = fm.group(2)
            in_func = name.startswith("zif_folio_frame")
            func = name if in_func else None
            continue
        if not in_func:
            continue
        im = INSN_RE.match(line)
        if not im:
            continue
        addr, insn = im.groups()
        rows.append({"addr": addr, "insn": insn, "tags": classify(insn)})
    allocs = [r for r in rows if "alloc" in r["tags"]]
    copies = [r for r in rows if "memcpy" in r["tags"]]
    returns = [r for r in rows if any(t.startswith("return") for t in r["tags"])]
    anti = [r for r in rows if "anti-debug-sleep" in r["tags"] or "proc-status-check" in r["tags"]]
    report = {
        "function": func,
        "instruction_count": len(rows),
        "allocs": allocs,
        "copies": copies,
        "returns": returns,
        "anti_debug": anti,
        "tagged_rows": [r for r in rows if r["tags"]],
    }
    JSON_OUT.write_text(json.dumps(report, indent=2, sort_keys=True))
    out = [
        "# zif_folio_frame slice annotator",
        f"function={func}",
        f"instruction_count={len(rows)}",
        f"alloc_count={len(allocs)} copy_count={len(copies)} return_count={len(returns)} anti_debug_count={len(anti)}",
        "allocs:",
    ]
    for r in allocs:
        out.append(f"  {r['addr']}: {r['insn']}")
    out.append("copies:")
    for r in copies:
        out.append(f"  {r['addr']}: {r['insn']}")
    out.append("returns:")
    for r in returns:
        out.append(f"  {r['addr']}: {r['insn']}")
    out.append("tagged instruction slice:")
    for r in report["tagged_rows"]:
        out.append(f"  {r['addr']}: {','.join(r['tags'])}: {r['insn']}")
    TEXT_OUT.write_text("\n".join(out) + "\n")
    print(TEXT_OUT.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
