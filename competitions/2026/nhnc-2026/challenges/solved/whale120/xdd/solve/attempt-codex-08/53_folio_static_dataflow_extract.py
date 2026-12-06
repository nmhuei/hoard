#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import shutil
import subprocess
import zipfile
from pathlib import Path


ROOT = Path("solve/attempt-codex-08")
WORK = ROOT / "work"
DIST = Path("handout/dist.zip")
SO_IN_ZIP = "dist/app/ext/folio/prebuilt/folio.so"
SO = WORK / "53_folio.so"
ASM = ROOT / "53_folio_static_dataflow_extract.asm"
JSON_OUT = ROOT / "53_folio_static_dataflow_extract.json"
TEXT_OUT = ROOT / "53_folio_static_dataflow_extract.out"


CALL_RE = re.compile(r"\bcall\w*\s+[0-9a-fx ]*<([^>]+)>")
FUNC_RE = re.compile(r"^([0-9a-f]+) <([^>]+)>:")
INSN_RE = re.compile(r"^\s*([0-9a-f]+):\s+([0-9a-f]{2}(?: [0-9a-f]{2})*)\s+\t(.+)$")
INTERESTING = (
    "emalloc",
    "_emalloc",
    "safe_emalloc",
    "memcpy",
    "memmove",
    "zend_hash",
    "add_assoc",
    "zend_string",
    "estrndup",
    "strlen",
    "usleep",
    "TracerPid",
)


def run(cmd: list[str], timeout: int = 30) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout)


def extract_so() -> None:
    WORK.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(DIST) as zf:
        data = zf.read(SO_IN_ZIP)
    SO.write_bytes(data)


def tool(name: str) -> str | None:
    return shutil.which(name)


def collect_symbols() -> dict[str, object]:
    out: dict[str, object] = {"tools": {}, "dynamic_symbols": [], "imports": []}
    for name in ["file", "readelf", "objdump", "llvm-objdump", "nm", "strings"]:
        out["tools"][name] = tool(name)
    if tool("file"):
        p = run(["file", str(SO)])
        out["file"] = p.stdout.strip()
    if tool("readelf"):
        p = run(["readelf", "-Ws", str(SO)])
        syms = []
        imports = []
        for line in p.stdout.splitlines():
            if " FUNC " in line or " OBJECT " in line:
                syms.append(line.strip())
            if " UND " in line:
                imports.append(line.strip())
        out["dynamic_symbols"] = syms
        out["imports"] = imports
    elif tool("nm"):
        p = run(["nm", "-D", str(SO)])
        out["dynamic_symbols"] = p.stdout.splitlines()
        out["imports"] = [line for line in p.stdout.splitlines() if " U " in line]
    if tool("strings"):
        p = run(["strings", "-a", str(SO)])
        out["interesting_strings"] = [s for s in p.stdout.splitlines() if any(tok.lower() in s.lower() for tok in INTERESTING)]
    return out


def disassemble() -> str:
    if tool("objdump"):
        p = run(["objdump", "-d", "-M", "intel", str(SO)], timeout=60)
    elif tool("llvm-objdump"):
        p = run(["llvm-objdump", "-d", "--x86-asm-syntax=intel", str(SO)], timeout=60)
    else:
        raise RuntimeError("no objdump available in sandbox")
    ASM.write_text(p.stdout)
    return p.stdout


def parse_asm(asm: str) -> dict[str, object]:
    functions: dict[str, dict[str, object]] = {}
    current = None
    recent: list[str] = []
    all_calls = []
    interesting_windows = []
    suspicious_writes = []
    for line in asm.splitlines():
        fm = FUNC_RE.match(line)
        if fm:
            current = fm.group(2)
            functions.setdefault(current, {"addr": fm.group(1), "calls": [], "interesting": []})
            recent = []
            continue
        im = INSN_RE.match(line)
        if not im:
            continue
        addr, _bytes, insn = im.groups()
        row = {"function": current, "addr": addr, "insn": insn}
        if current and ("mov" in insn or "stos" in insn) and any(ptr in insn for ptr in ["[r", "[e", "[rip"]):
            if any(reg in insn for reg in ["rdi", "rsi", "rdx", "rcx", "rax"]):
                suspicious_writes.append(row)
        cm = CALL_RE.search(insn)
        if cm:
            target = cm.group(1)
            call = {"function": current, "addr": addr, "target": target, "context": recent[-8:] + [line.strip()]}
            all_calls.append(call)
            if current:
                functions.setdefault(current, {"addr": None, "calls": [], "interesting": []})["calls"].append(call)
            if any(tok in target for tok in INTERESTING):
                interesting_windows.append(call)
                if current:
                    functions[current]["interesting"].append(call)
        if any(tok in insn for tok in ["memcpy", "emalloc", "zend_hash", "add_assoc", "zend_string"]):
            interesting_windows.append({"function": current, "addr": addr, "target": "inline", "context": recent[-8:] + [line.strip()]})
        recent.append(line.strip())
        if len(recent) > 16:
            recent.pop(0)
    return {
        "function_count": len(functions),
        "functions": functions,
        "all_calls": all_calls,
        "interesting_calls": interesting_windows,
        "suspicious_write_count": len(suspicious_writes),
        "suspicious_writes_sample": suspicious_writes[:80],
    }


def summarize(symbols: dict[str, object], parsed: dict[str, object]) -> str:
    imports = symbols.get("imports") or []
    interesting_imports = [line for line in imports if any(tok in line for tok in INTERESTING)]
    interesting_calls = parsed["interesting_calls"]
    funcs = parsed["functions"]
    export_names = []
    for line in symbols.get("dynamic_symbols") or []:
        if "folio" in line or "zif_" in line or "get_module" in line:
            export_names.append(line)
    lines = [
        "# folio static dataflow extract",
        str(symbols.get("file", "")),
        "tools=" + json.dumps(symbols.get("tools", {}), sort_keys=True),
        f"exports_of_interest={len(export_names)}",
    ]
    lines.extend("export: " + line for line in export_names[:40])
    lines.append(f"interesting_imports={len(interesting_imports)}")
    lines.extend("import: " + line for line in interesting_imports[:60])
    lines.append(f"function_count={parsed['function_count']}")
    lines.append(f"interesting_calls={len(interesting_calls)}")
    for call in interesting_calls[:80]:
        lines.append(f"call {call.get('function')}+0x{call.get('addr')} -> {call.get('target')}")
        for ctx in call.get("context", [])[-5:]:
            lines.append("  " + ctx)
    lines.append(f"suspicious_write_count={parsed['suspicious_write_count']}")
    zif = funcs.get("zif_folio_frame")
    if zif:
        lines.append(f"zif_folio_frame_addr={zif.get('addr')} calls={len(zif.get('calls', []))} interesting={len(zif.get('interesting', []))}")
    else:
        lines.append("zif_folio_frame_addr=not-symbolized")
    return "\n".join(lines) + "\n"


def main() -> int:
    extract_so()
    symbols = collect_symbols()
    asm = disassemble()
    parsed = parse_asm(asm)
    report = {"symbols": symbols, "parsed": parsed}
    JSON_OUT.write_text(json.dumps(report, indent=2, sort_keys=True))
    TEXT_OUT.write_text(summarize(symbols, parsed))
    print(TEXT_OUT.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
