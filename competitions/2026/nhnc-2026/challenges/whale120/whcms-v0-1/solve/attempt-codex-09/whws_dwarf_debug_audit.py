#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path


CHAL = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "whws_dwarf_debug_audit"
ELF = CHAL / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"
SANDBOX = Path("/Users/jeromequeck/CTF/sandbox/box")

KEYWORDS = [
    "flag",
    "read",
    "auth",
    "token",
    "process",
    "upload",
    "shell",
    "vm",
    "debug",
    "guard",
    "command",
    "exec",
    "system",
    "secret",
    "sign",
    "websocket",
    "ws",
    "frame",
    "handshake",
]


def run_box(cmd: list[str], timeout: int = 120) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [str(SANDBOX), str(CHAL)] + cmd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
    )


def clean(s: str) -> str:
    return re.sub(r"\x1b\[[0-9;:]*m", "", s)


def parse_subprograms(info: str) -> list[dict]:
    functions = []
    current = None
    for raw in info.splitlines():
        line = raw.rstrip()
        if "DW_TAG_subprogram" in line:
            if current:
                functions.append(current)
            current = {"raw": [line]}
            continue
        if current is None:
            continue
        if re.match(r"\s*<\d+><[0-9a-f]+>:", line) and "DW_TAG_" in line:
            functions.append(current)
            current = None
            continue
        current["raw"].append(line)
        m = re.search(r"DW_AT_name\s*:\s*(?:\([^)]+\):\s*)?(.+)$", line)
        if m and "name" not in current:
            current["name"] = m.group(1).strip()
        m = re.search(r"DW_AT_linkage_name\s*:\s*(?:\([^)]+\):\s*)?(.+)$", line)
        if m:
            current["linkage_name"] = m.group(1).strip()
        m = re.search(r"DW_AT_low_pc\s*:\s*(0x[0-9a-f]+)", line, re.I)
        if m:
            current["low_pc"] = int(m.group(1), 16)
        m = re.search(r"DW_AT_high_pc\s*:\s*(0x[0-9a-f]+|\d+)", line, re.I)
        if m:
            val = m.group(1)
            current["high_pc_raw"] = val
            current["high_pc"] = int(val, 16) if val.startswith("0x") else int(val)
        m = re.search(r"DW_AT_decl_file\s*:\s*(.+)$", line)
        if m:
            current["decl_file"] = m.group(1).strip()
        m = re.search(r"DW_AT_decl_line\s*:\s*(\d+)", line)
        if m:
            current["decl_line"] = int(m.group(1))
    if current:
        functions.append(current)
    for f in functions:
        f.pop("raw", None)
        if "low_pc" in f:
            f["low_pc_hex"] = f"{f['low_pc']:#x}"
    return functions


def parse_debug_strings(text: str) -> list[str]:
    out = []
    for line in text.splitlines():
        m = re.search(r"\]\s+(.+)$", line)
        if m:
            out.append(m.group(1).strip())
    return out


def keyword_hits(items: list[str]) -> list[dict]:
    hits = []
    for item in items:
        low = item.lower()
        matched = [k for k in KEYWORDS if k in low]
        if matched:
            hits.append({"value": item, "matched": matched})
    return hits


def parse_nm(text: str) -> list[dict]:
    rows = []
    for line in text.splitlines():
        m = re.match(r"([0-9a-fA-F]+)\s+([A-Za-z])\s+(.+)$", line.strip())
        if not m:
            continue
        rows.append({"addr": int(m.group(1), 16), "addr_hex": f"0x{int(m.group(1), 16):x}", "type": m.group(2), "name": m.group(3)})
    return rows


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    rel = str(ELF.relative_to(CHAL))
    commands = {
        "readelf_info": ["readelf", "--debug-dump=info", rel],
        "readelf_line": ["readelf", "--debug-dump=line", rel],
        "readelf_str": ["readelf", "--debug-dump=str", rel],
        "nm": ["nm", "-an", rel],
        "objdump_t": ["objdump", "-t", rel],
    }
    outputs = {}
    for name, cmd in commands.items():
        cp = run_box(cmd, timeout=180)
        stdout = clean(cp.stdout)
        stderr = clean(cp.stderr)
        (OUT / f"{name}.txt").write_text(stdout + ("\nSTDERR:\n" + stderr if stderr else ""))
        outputs[name] = {"returncode": cp.returncode, "stdout_bytes": len(stdout), "stderr": stderr[:500]}

    info = (OUT / "readelf_info.txt").read_text(errors="replace")
    debug_str = (OUT / "readelf_str.txt").read_text(errors="replace")
    line_text = (OUT / "readelf_line.txt").read_text(errors="replace")
    nm_text = (OUT / "nm.txt").read_text(errors="replace")

    functions = parse_subprograms(info)
    nm_rows = parse_nm(nm_text)
    debug_strings = parse_debug_strings(debug_str)
    function_hits = keyword_hits([f.get("name", "") for f in functions if f.get("name")])
    nm_hits = keyword_hits([r["name"] for r in nm_rows])
    str_hits = keyword_hits(debug_strings)
    line_hits = keyword_hits([line.strip() for line in line_text.splitlines() if line.strip()])

    # Address-oriented view around functions prior attempts identified.
    interesting_addrs = [0x28B0, 0x3280, 0x34B0, 0x3710, 0x3A40, 0x4150, 0x4F80, 0x5A90, 0x5E10]
    nearby = []
    for addr in interesting_addrs:
        containing = []
        for f in functions:
            lo = f.get("low_pc")
            hi = f.get("high_pc")
            if lo is None:
                continue
            # DWARF high_pc may be an offset in this binary.
            end = hi if hi and hi > lo else lo + (hi or 0)
            if lo <= addr < end or abs(lo - addr) < 0x80:
                containing.append(f)
        nearby.append({"addr": f"{addr:#x}", "functions": containing[:10]})

    report = {
        "elf": rel,
        "outputs": outputs,
        "functions": functions,
        "nm_symbols": nm_rows,
        "debug_string_hits": str_hits,
        "function_name_hits": function_hits,
        "nm_name_hits": nm_hits,
        "line_hits": line_hits[:500],
        "nearby_prior_addresses": nearby,
    }
    summary = {
        "function_count": len(functions),
        "nm_symbol_count": len(nm_rows),
        "debug_string_hit_count": len(str_hits),
        "function_name_hits": function_hits[:120],
        "nm_name_hits": nm_hits[:120],
        "high_value_debug_strings": [
            h
            for h in str_hits
            if any(k in h["matched"] for k in ["flag", "read", "exec", "system", "debug", "shell", "command", "secret"])
        ][:120],
        "nearby_prior_addresses": nearby,
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
