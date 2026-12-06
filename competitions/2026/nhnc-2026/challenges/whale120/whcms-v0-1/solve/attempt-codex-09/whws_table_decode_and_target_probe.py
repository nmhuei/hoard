#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import struct
import subprocess
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "whws_table_decode_and_target_probe"
ELF = CHAL / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"

TABLE_VADDR = 0xD600
COMPARATOR = 0x34B0
HANDLER = 0x4150
PROCESS = 0x4F80
AUTH_TAIL = 0x5A90


def read_elf_bytes() -> bytes:
    return ELF.read_bytes()


def vaddr_to_offset(blob: bytes, vaddr: int) -> int:
    if blob[:4] != b"\x7fELF" or blob[4] != 2 or blob[5] != 1:
        raise ValueError("expected little-endian ELF64")
    e_phoff = struct.unpack_from("<Q", blob, 0x20)[0]
    e_phentsize = struct.unpack_from("<H", blob, 0x36)[0]
    e_phnum = struct.unpack_from("<H", blob, 0x38)[0]
    for i in range(e_phnum):
        off = e_phoff + i * e_phentsize
        p_type, _flags = struct.unpack_from("<II", blob, off)
        p_offset, p_vaddr, _p_paddr, p_filesz, _p_memsz = struct.unpack_from("<QQQQQ", blob, off + 0x08)
        if p_type == 1 and p_vaddr <= vaddr < p_vaddr + p_filesz:
            return p_offset + (vaddr - p_vaddr)
    # The binary is non-PIE-like in the extracted image, and prior r2 offsets
    # report this table at the same paddr/vaddr. Keep a fallback but record it.
    if 0 <= vaddr < len(blob):
        return vaddr
    raise ValueError(f"could not map vaddr {vaddr:#x}")


def decode_table(blob: bytes) -> list[dict]:
    pos = vaddr_to_offset(blob, TABLE_VADDR)
    rows = []
    cursor = pos
    while cursor + 3 < len(blob):
        ident = blob[cursor]
        if ident == 0:
            break
        length = blob[cursor + 1]
        key = blob[cursor + 2]
        enc = blob[cursor + 3 : cursor + 3 + length]
        if len(enc) != length:
            break
        dec = bytes(b ^ key for b in enc)
        rows.append(
            {
                "id": ident,
                "length": length,
                "xor_key": key,
                "vaddr": f"{TABLE_VADDR + (cursor - pos):#x}",
                "file_offset": f"{cursor:#x}",
                "decoded_bytes_hex": dec.hex(),
                "decoded": dec.decode("utf-8", "replace"),
                "printable": all(0x20 <= b < 0x7F for b in dec),
            }
        )
        cursor += 3 + length
        if len(rows) > 64:
            break
    return rows


def run_r2(cmds: list[str], timeout: int = 180) -> subprocess.CompletedProcess[str]:
    script = ";".join(cmds)
    return subprocess.run(
        ["r2", "-e", "bin.relocs.apply=true", "-A", "-q", "-c", script, str(ELF.relative_to(CHAL))],
        cwd=CHAL,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
    )


def clean(s: str) -> str:
    return re.sub(r"\x1b\[[0-9;:]*m", "", s)


def extract_call_contexts(disasm: str) -> list[dict]:
    lines = clean(disasm).splitlines()
    contexts = []
    for idx, line in enumerate(lines):
        if "fcn.000034b0" not in line and f"{COMPARATOR:#x}" not in line:
            continue
        window = lines[max(0, idx - 10) : min(len(lines), idx + 5)]
        text = "\n".join(window)
        id_guess = None
        # Common x86-64 forms emitted by r2 around this binary.
        pats = [
            r"mov\s+esi,\s*0x([0-9a-f]+)",
            r"mov\s+esi,\s*([0-9]+)",
            r"be\s+([0-9a-f]{8})",
        ]
        for pat in pats:
            for m in re.finditer(pat, text, re.I):
                raw = m.group(1)
                try:
                    if pat.startswith("be"):
                        id_guess = int.from_bytes(bytes.fromhex(raw), "little")
                    elif raw.lower().startswith("0x"):
                        id_guess = int(raw, 16)
                    elif any(c in "abcdefABCDEF" for c in raw):
                        id_guess = int(raw, 16)
                    else:
                        id_guess = int(raw, 10)
                except ValueError:
                    pass
        contexts.append({"line": line, "id_guess": id_guess, "window": text})
    return contexts


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    blob = read_elf_bytes()
    rows = decode_table(blob)
    by_id = {row["id"]: row for row in rows}

    dumps = {}
    call_contexts = []
    for name, addr in [("client_handler", HANDLER), ("process_path", PROCESS), ("auth_tail", AUTH_TAIL)]:
        cp = run_r2([f"s {addr:#x}", "pdf"])
        text = clean(cp.stdout)
        err = clean(cp.stderr)
        (OUT / f"{name}.pdf.txt").write_text(text + ("\nSTDERR:\n" + err if err else ""))
        dumps[name] = {"returncode": cp.returncode, "stdout_bytes": len(text), "stderr_bytes": len(err)}
        for ctx in extract_call_contexts(text):
            ctx["function"] = name
            ident = ctx.get("id_guess")
            if ident in by_id:
                ctx["decoded_for_id"] = by_id[ident]["decoded"]
            call_contexts.append(ctx)

    xrefs = run_r2([f"axt {COMPARATOR:#x}"])
    xref_text = clean(xrefs.stdout)
    (OUT / "comparator_xrefs.txt").write_text(xref_text + ("\nSTDERR:\n" + clean(xrefs.stderr) if xrefs.stderr else ""))

    used_ids = sorted({ctx["id_guess"] for ctx in call_contexts if isinstance(ctx.get("id_guess"), int)})
    used_strings = [
        {"id": ident, "decoded": by_id.get(ident, {}).get("decoded"), "present_in_table": ident in by_id}
        for ident in used_ids
    ]
    unused_strings = [row for row in rows if row["id"] not in used_ids]
    suspicious = [
        row
        for row in rows
        if row["id"] not in used_ids
        or row["decoded"].lower() not in {"auth", "message", "process", "whale", "admin", "member"}
    ]

    report = {
        "elf": str(ELF.relative_to(CHAL)),
        "table_vaddr": f"{TABLE_VADDR:#x}",
        "table_rows": rows,
        "used_ids_from_local_context": used_strings,
        "unused_table_rows": unused_strings,
        "suspicious_rows": suspicious,
        "call_contexts": call_contexts,
        "comparator_xrefs": xref_text.splitlines(),
        "dumps": dumps,
    }
    summary = {
        "decoded_rows": [{"id": r["id"], "decoded": r["decoded"]} for r in rows],
        "used_ids": used_strings,
        "unused_rows": [{"id": r["id"], "decoded": r["decoded"]} for r in unused_strings],
        "suspicious_rows": [{"id": r["id"], "decoded": r["decoded"]} for r in suspicious],
        "call_context_count": len(call_contexts),
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (OUT / "comparator_table.json").write_text(json.dumps(rows, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
