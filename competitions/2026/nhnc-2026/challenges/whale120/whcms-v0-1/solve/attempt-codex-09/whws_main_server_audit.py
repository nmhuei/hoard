#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "whws_main_server_audit"
INNER = CHAL / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"


INTERESTING_IMPORTS = [
    "socket",
    "bind",
    "listen",
    "accept",
    "accept4",
    "connect",
    "fork",
    "clone",
    "waitpid",
    "setsid",
    "setuid",
    "setgid",
    "geteuid",
    "getenv",
    "putenv",
    "setenv",
    "unsetenv",
    "unlink",
    "chmod",
    "chown",
    "mkdir",
    "open",
    "openat",
    "fopen",
    "access",
    "stat",
    "lstat",
    "readlink",
    "realpath",
    "sendfile",
    "dup2",
    "pipe",
    "popen",
    "system",
    "execve",
    "fexecve",
    "memfd_create",
]

STRING_NEEDLES = [
    "flag",
    "readflag",
    "/flag",
    "read",
    "file",
    "debug",
    "shell",
    "exec",
    "cmd",
    "WS_SOCKET_PATH",
    "PUBLIC_KEY_PATH",
    "UPLOAD",
    "upload",
    "/app",
    "/tmp",
    "/run",
    "whcms",
]

HIGH_RISK_IMPORTS = {
    "system",
    "execve",
    "fexecve",
    "popen",
    "open",
    "openat",
    "fopen",
    "sendfile",
    "readlink",
    "realpath",
    "access",
    "chmod",
    "chown",
    "memfd_create",
}


def run(cmd: list[str], timeout: int = 90) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
    )


def run_r2(cmd: str, timeout: int = 120) -> str:
    cp = run(
        [
            "r2",
            "-2",
            "-q",
            "-e",
            "scr.color=false",
            "-e",
            "asm.bytes=false",
            "-A",
            "-c",
            cmd,
            str(INNER),
        ],
        timeout=timeout,
    )
    if cp.returncode != 0:
        raise RuntimeError(f"r2 failed for {cmd!r}: {cp.stderr[-2000:]}")
    return cp.stdout


def load_r2_json(cmd: str):
    raw = run_r2(cmd)
    if not raw.strip():
        return None
    try:
        return json.loads(raw)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"bad JSON for {cmd!r}: {raw[:1200]}") from exc


def import_name(row: dict) -> str:
    return str(row.get("name") or row.get("plt") or row.get("realname") or "")


def func_name(row: dict) -> str:
    return str(row.get("name") or row.get("label") or f"sub_{fn_start(row):x}")


def fn_start(row: dict) -> int:
    return int(row.get("offset", row.get("addr", 0)) or 0)


def fn_end(row: dict) -> int:
    start = fn_start(row)
    size = int(row.get("size", 0) or 0)
    maxaddr = row.get("maxaddr")
    if isinstance(maxaddr, int) and maxaddr > start:
        return maxaddr + 1
    return start + max(size, 1)


def addr_int(value) -> int | None:
    if isinstance(value, int):
        return value
    if isinstance(value, str):
        try:
            return int(value, 0)
        except ValueError:
            return None
    return None


def parse_xref_addrs(rows) -> list[int]:
    out: list[int] = []
    if not isinstance(rows, list):
        return out
    for row in rows:
        if not isinstance(row, dict):
            continue
        for key in ("from", "addr", "at"):
            val = addr_int(row.get(key))
            if val is not None:
                out.append(val)
                break
    return sorted(set(out))


def parse_text_xref_addrs(text: str) -> list[int]:
    addrs: list[int] = []
    for line in text.splitlines():
        # Examples from this binary:
        # CALL 0x29f8 main+0x148
        # DATA 0x5eaa fcn.00005e10+0x9a
        for match in re.finditer(r"0x[0-9a-fA-F]+", line):
            addrs.append(int(match.group(0), 16))
            break
    return sorted(set(addrs))


def find_container(functions: list[dict], addr: int) -> dict | None:
    best = None
    for fn in functions:
        start = fn_start(fn)
        end = fn_end(fn)
        if start <= addr < end:
            if best is None or int(best.get("size", 1 << 60)) > int(fn.get("size", 1 << 60)):
                best = fn
    return best


def call_targets_from_pdf(pdf: dict, functions_by_offset: dict[int, dict]) -> list[int]:
    targets: list[int] = []
    for op in pdf.get("ops", []) if isinstance(pdf, dict) else []:
        optype = str(op.get("type") or "")
        disasm = str(op.get("disasm") or op.get("opcode") or "")
        if "call" not in optype and not disasm.strip().startswith("call "):
            continue
        jump = addr_int(op.get("jump"))
        if jump is None:
            match = re.search(r"\b(?:fcn|sym)\.([0-9a-fA-F]{8,16})\b", disasm)
            if match:
                jump = int(match.group(1), 16)
        if jump is None:
            continue
        if jump in functions_by_offset:
            targets.append(jump)
            continue
        container = find_container(list(functions_by_offset.values()), jump)
        if container is not None:
                targets.append(fn_start(container))
    return sorted(set(targets))


def safe_symbol_path(sym: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", sym)


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)

    if not INNER.exists():
        raise FileNotFoundError(INNER)

    # Keep non-r2 metadata too; these catch wrapper/linkage surprises.
    metadata = {}
    for name, cmd in {
        "file": ["file", str(INNER)],
        "readelf_headers": ["readelf", "-h", str(INNER)],
        "readelf_sections": ["readelf", "-S", str(INNER)],
        "readelf_dynsym": ["readelf", "-Ws", str(INNER)],
    }.items():
        cp = run(cmd, timeout=60)
        text = cp.stdout + (("\nSTDERR:\n" + cp.stderr) if cp.stderr else "")
        (OUT / f"{name}.txt").write_text(text)
        metadata[name] = {"returncode": cp.returncode, "bytes": len(text)}

    functions = load_r2_json("aflj") or []
    imports = load_r2_json("iij") or []
    strings_obj = load_r2_json("izzj") or []
    (OUT / "functions.json").write_text(json.dumps(functions, indent=2) + "\n")
    (OUT / "imports.json").write_text(json.dumps(imports, indent=2) + "\n")
    (OUT / "strings.json").write_text(json.dumps(strings_obj, indent=2) + "\n")

    functions_by_offset = {
        fn_start(fn): fn
        for fn in functions
        if isinstance(fn, dict) and ("offset" in fn or "addr" in fn)
    }
    main_fn = None
    for fn in functions:
        if isinstance(fn, dict) and func_name(fn) == "main":
            main_fn = fn
            break
    if main_fn is None:
        # Prior reverse notes identify this as main; keep it as a fallback if
        # radare2's function naming changes.
        main_fn = find_container(functions, 0x28B0) or {"offset": 0x28B0, "name": "main_fallback"}
    main_addr = fn_start(main_fn) or 0x28B0

    main_pdf = load_r2_json(f"pdfj @ {main_addr}") or {}
    main_txt = run_r2(f"pdf @ {main_addr}")
    (OUT / "main.pdfj.json").write_text(json.dumps(main_pdf, indent=2) + "\n")
    (OUT / "main.pdf.txt").write_text(main_txt)

    import_symbols = {}
    for row in imports:
        if not isinstance(row, dict):
            continue
        name = import_name(row)
        short = name.split(".")[-1]
        if short.startswith("imp."):
            short = short[4:]
        for needle in INTERESTING_IMPORTS:
            if short == needle or name.endswith("." + needle) or name == needle:
                import_symbols[needle] = name

    # Xref every high-value import and map it back to the containing native function.
    xrefs_by_import: dict[str, dict] = {}
    xref_context_dir = OUT / "xref_contexts"
    xref_context_dir.mkdir(exist_ok=True)
    for imp in INTERESTING_IMPORTS:
        candidates = []
        if imp in import_symbols:
            candidates.append(import_symbols[imp])
        candidates.append(f"sym.imp.{imp}")
        raw_text = ""
        chosen = None
        for sym in candidates:
            try:
                raw = run_r2(f"axt @ {sym}")
                if not raw.strip():
                    continue
                raw_text = raw
                chosen = sym
                break
            except Exception:
                continue
        addrs = parse_text_xref_addrs(raw_text)
        refs = []
        for addr in addrs:
            container = find_container(functions, addr)
            refs.append(
                {
                    "addr": addr,
                    "function": func_name(container) if container else None,
                    "function_offset": fn_start(container) if container else None,
                }
            )
            try:
                ctx = run_r2(f"pd 36 @ {max(addr - 0x48, 0)}", timeout=90)
                (xref_context_dir / f"{imp}_{addr:x}.txt").write_text(ctx)
            except Exception as exc:
                (xref_context_dir / f"{imp}_{addr:x}.error.txt").write_text(str(exc))
        xrefs_by_import[imp] = {
            "symbol": chosen,
            "raw": raw_text.strip()[:4000],
            "refs": refs,
        }

    # Static call reachability from main. This is intentionally conservative:
    # direct local calls only, capped so anti-analysis paths cannot balloon.
    reachable: dict[int, dict] = {}
    queue: list[tuple[int, int]] = [(main_addr, 0)]
    seen: set[int] = set()
    while queue and len(seen) < 120:
        addr, depth = queue.pop(0)
        if addr in seen or depth > 5:
            continue
        seen.add(addr)
        fn = functions_by_offset.get(addr) or find_container(functions, addr) or {"addr": addr, "name": f"sub_{addr:x}"}
        try:
            pdf = load_r2_json(f"pdfj @ {addr}") or {}
        except Exception as exc:
            reachable[addr] = {
                "name": func_name(fn),
                "depth": depth,
                "error": str(exc),
                "calls": [],
            }
            continue
        calls = call_targets_from_pdf(pdf, functions_by_offset)
        text = "\n".join(str(op.get("disasm") or op.get("opcode") or "") for op in pdf.get("ops", []))
        local_import_hits = sorted(
            imp
            for imp, item in xrefs_by_import.items()
            for ref in item["refs"]
            if ref.get("function_offset") == fn_start(fn)
        )
        reachable[addr] = {
            "name": func_name(fn),
            "depth": depth,
            "size": int(fn.get("size", 0) or 0),
            "calls": calls,
            "import_hits": local_import_hits,
            "string_hits": [needle for needle in STRING_NEEDLES if needle.lower() in text.lower()],
        }
        for callee in calls:
            if callee not in seen and callee < 0x8000:
                queue.append((callee, depth + 1))

    # Persist readable disassembly for only the reachable functions with interesting imports.
    reach_dir = OUT / "reachable_interesting"
    reach_dir.mkdir(exist_ok=True)
    for addr, info in sorted(reachable.items()):
        if info.get("import_hits") or info.get("string_hits") or addr == main_addr:
            try:
                (reach_dir / f"{addr:x}_{safe_symbol_path(info['name'])}.txt").write_text(run_r2(f"pdf @ {addr}", timeout=90))
            except Exception as exc:
                (reach_dir / f"{addr:x}_{safe_symbol_path(info['name'])}.error.txt").write_text(str(exc))

    strings_rows = strings_obj.get("strings", strings_obj) if isinstance(strings_obj, dict) else strings_obj
    interesting_strings = []
    for row in strings_rows if isinstance(strings_rows, list) else []:
        val = str(row.get("string", row.get("name", ""))) if isinstance(row, dict) else str(row)
        if any(needle.lower() in val.lower() for needle in STRING_NEEDLES):
            interesting_strings.append(row)

    high_risk_outside_client = []
    for imp in sorted(HIGH_RISK_IMPORTS):
        for ref in xrefs_by_import.get(imp, {}).get("refs", []):
            foff = ref.get("function_offset")
            if foff is None:
                continue
            if int(foff) != 0x4150:
                high_risk_outside_client.append({"import": imp, **ref})

    reachable_high_risk = []
    for addr, info in sorted(reachable.items()):
        hits = sorted(set(info.get("import_hits", [])) & HIGH_RISK_IMPORTS)
        if hits:
            reachable_high_risk.append(
                {
                    "function_offset": addr,
                    "function": info.get("name"),
                    "depth": info.get("depth"),
                    "hits": hits,
                }
            )

    report = {
        "metadata": metadata,
        "inner": str(INNER.relative_to(CHAL)),
        "main_addr": main_addr,
        "import_symbols": import_symbols,
        "xrefs_by_import": xrefs_by_import,
        "reachable": reachable,
        "interesting_strings": interesting_strings[:300],
        "high_risk_outside_client": high_risk_outside_client,
        "reachable_high_risk": reachable_high_risk,
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")

    summary = {
        "main_addr": hex(main_addr),
        "reachable_count": len(reachable),
        "interesting_imports_with_refs": {
            imp: item["refs"] for imp, item in xrefs_by_import.items() if item["refs"]
        },
        "high_risk_outside_client": high_risk_outside_client,
        "reachable_high_risk": reachable_high_risk,
        "interesting_strings": [
            row.get("string", row.get("name", "")) if isinstance(row, dict) else str(row)
            for row in interesting_strings[:80]
        ],
        "has_flag_or_readflag_string": any(
            "flag" in (row.get("string", row.get("name", "")) if isinstance(row, dict) else str(row)).lower()
            for row in interesting_strings
        ),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
