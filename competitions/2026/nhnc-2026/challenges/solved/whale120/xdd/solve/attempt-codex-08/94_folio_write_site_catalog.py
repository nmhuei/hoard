#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
CHALLENGE = ROOT.parents[1]
SO = ROOT / "work" / "53_folio.so"
ASM_OUT = ROOT / "94_folio_write_site_catalog.asm"
JSON_OUT = ROOT / "94_folio_write_site_catalog.json"
TEXT_OUT = ROOT / "94_folio_write_site_catalog.out"
SANDBOX = Path("/Users/jeromequeck/CTF/sandbox/box")

HELPER_START = 0x1340
HELPER_END = 0x14AB
ZIF_START = 0x14B0
ZIF_END = 0x1757

FUNC_RE = re.compile(r"^([0-9a-f]+) <([^>]+)>:")
INSN_RE = re.compile(r"^\s*([0-9a-f]+):\s+([0-9a-f]{2}(?: [0-9a-f]{2})*)\s+\t(.+)$")
CALL_RE = re.compile(r"\b(call|jmp)\s+[0-9a-fx ]*<([^>]+)>")
WRITE_RE = re.compile(
    r"^(?:(?P<rep>rep movs)\s+(?P<repdest>[^,]+),|"
    r"(?P<mnemonic>mov|stos)\s+(?P<dest>(?:BYTE|WORD|DWORD|QWORD) PTR \[[^\]]+\]|es:\[[^\]]+\]),)"
)


def run(cmd: list[str], timeout: int = 60) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, cwd=str(CHALLENGE), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout)


def objdump() -> str:
    if not SO.exists():
        raise RuntimeError(f"missing {SO}")
    p = run([str(SANDBOX), str(CHALLENGE), "bash", "-lc", f"objdump -d -M intel {SO.relative_to(CHALLENGE)}"], timeout=60)
    if p.returncode != 0:
        raise RuntimeError(f"objdump failed\nstdout={p.stdout}\nstderr={p.stderr}")
    ASM_OUT.write_text(p.stdout)
    return p.stdout


def parse(asm: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    current = None
    for line in asm.splitlines():
        fm = FUNC_RE.match(line)
        if fm:
            current = fm.group(2)
            continue
        im = INSN_RE.match(line)
        if not im:
            continue
        addr = int(im.group(1), 16)
        insn = im.group(3)
        if HELPER_START <= addr <= HELPER_END:
            region = "escape_helper_1340"
        elif ZIF_START <= addr <= ZIF_END:
            region = "zif_folio_frame"
        else:
            continue
        rows.append({"addr": addr, "addr_hex": f"{addr:x}", "region": region, "function_label": current, "insn": insn})
    return rows


def classify_write(region: str, insn: str, recent: list[str]) -> str:
    if "[rsp" in insn:
        return "stack_scratch"
    if region == "escape_helper_1340":
        if "rbp+rbx" in insn or "[rax]" in insn or "es:[rdi]" in insn or "[rdx+rax" in insn:
            return "escape_helper_output_buffer"
        return "escape_helper_other"
    if "[rbx]" in insn or "[rbx+0x8]" in insn:
        return "return_value_zval"
    if "[rax]" in insn or "[rax+0x8]" in insn or "[rax+0x10]" in insn:
        return "new_zend_string_header"
    if "[r15+0x10]" in insn:
        return "memo_string_len_update"
    if "[r15+rax*1+0x18]" in insn:
        return "memo_string_terminator"
    if "[r13+rbp*1+0x18]" in insn:
        return "reserve_string_terminator"
    if "[r14+rax*1+0x18]" in insn:
        return "name_string_terminator"
    if "[rip+" in insn:
        return "global_or_static"
    return "unclassified_memory_write"


def collect(rows: list[dict[str, Any]]) -> dict[str, Any]:
    writes: list[dict[str, Any]] = []
    calls: list[dict[str, Any]] = []
    recent_by_region: dict[str, list[str]] = {"escape_helper_1340": [], "zif_folio_frame": []}
    for row in rows:
        region = row["region"]
        insn = row["insn"]
        cm = CALL_RE.search(insn)
        if cm:
            kind, target = cm.groups()
            calls.append(
                {
                    "region": region,
                    "addr": row["addr_hex"],
                    "kind": kind,
                    "target": target,
                    "context": recent_by_region[region][-8:] + [f"{row['addr_hex']}: {insn}"],
                }
            )
        wm = WRITE_RE.search(insn)
        if wm:
            writes.append(
                {
                    "region": region,
                    "addr": row["addr_hex"],
                    "insn": insn,
                    "dest": wm.group("dest"),
                    "class": classify_write(region, insn, recent_by_region[region]),
                    "context": recent_by_region[region][-6:] + [f"{row['addr_hex']}: {insn}"],
                }
            )
        recent_by_region[region].append(f"{row['addr_hex']}: {insn}")
        if len(recent_by_region[region]) > 12:
            recent_by_region[region].pop(0)

    by_class: dict[str, int] = {}
    for w in writes:
        by_class[w["class"]] = by_class.get(w["class"], 0) + 1
    by_call: dict[str, int] = {}
    for c in calls:
        key = f"{c['region']}->{c['target']}"
        by_call[key] = by_call.get(key, 0) + 1

    non_output = [
        w for w in writes
        if w["class"]
        not in {
            "stack_scratch",
            "escape_helper_output_buffer",
            "new_zend_string_header",
            "name_string_terminator",
            "memo_string_terminator",
            "reserve_string_terminator",
            "return_value_zval",
        }
    ]
    external_write_calls = [
        c for c in calls
        if any(tok in c["target"] for tok in ["memcpy", "memset", "movs", "_emalloc", "_zend_new_array_0", "add_assoc_str_ex"])
    ]
    return {
        "instruction_count": len(rows),
        "write_count": len(writes),
        "call_count": len(calls),
        "writes_by_class": by_class,
        "calls_by_target": by_call,
        "writes": writes,
        "calls": calls,
        "non_output_write_count": len(non_output),
        "non_output_writes": non_output,
        "external_write_calls": external_write_calls,
    }


def main() -> int:
    asm = objdump()
    rows = parse(asm)
    report = collect(rows)
    JSON_OUT.write_text(json.dumps(report, indent=2, sort_keys=True))

    lines = [
        "# folio write-site catalog",
        f"instruction_count={report['instruction_count']} write_count={report['write_count']} call_count={report['call_count']}",
        "writes_by_class=" + json.dumps(report["writes_by_class"], sort_keys=True),
        "calls_by_target=" + json.dumps(report["calls_by_target"], sort_keys=True),
        f"non_output_write_count={report['non_output_write_count']}",
        "external_write_calls:",
    ]
    for c in report["external_write_calls"]:
        lines.append(f"  {c['region']} {c['addr']} {c['kind']} {c['target']}")
    lines.append("memory_writes:")
    for w in report["writes"]:
        lines.append(f"  {w['region']} {w['addr']} {w['class']}: {w['insn']}")
    if report["non_output_writes"]:
        lines.append("non_output_writes:")
        for w in report["non_output_writes"]:
            lines.append(f"  {w['region']} {w['addr']} {w['class']}: {w['insn']}")
    TEXT_OUT.write_text("\n".join(lines) + "\n")
    print(TEXT_OUT.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
