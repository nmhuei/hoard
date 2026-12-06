#!/usr/bin/env python3
import json
import re
import subprocess
from pathlib import Path

CHAL = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "whws_branch_semantics_extract"
ELF = CHAL / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"
SANDBOX = Path("/Users/jeromequeck/CTF/sandbox/box")


def run_box(cmd, timeout=120):
    full = [str(SANDBOX), str(CHAL)] + cmd
    return subprocess.run(full, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout)


def r2(cmds, timeout=180):
    script = ";".join(cmds)
    rel = str(ELF.relative_to(CHAL))
    return run_box(["r2", "-e", "bin.relocs.apply=true", "-A", "-q", "-c", script, rel], timeout=timeout)


def strip_ansi(s):
    return re.sub(r"\x1b\[[0-9;:]*m", "", s)


def main():
    OUT.mkdir(exist_ok=True)
    targets = {
        "main": "0x28b0",
        "load_public_key_or_setup": "0x3280",
        "client_handler": "0x4150",
        "auth_verify_tail": "0x5a90",
        "process_path": "0x4f80",
        "handshake_parse": "0x3a40",
        "vm_guard_area": "0x5e10",
    }
    outputs = {}
    for name, addr in targets.items():
        cmd_sets = {
            "pdf": [f"s {addr}", "pdf"],
            "pdc": [f"s {addr}", "pdc"],
            "agfj": [f"s {addr}", "agfj"],
            "afbj": [f"s {addr}", "afbj"],
        }
        for kind, cmds in cmd_sets.items():
            cp = r2(cmds)
            text = strip_ansi(cp.stdout)
            err = strip_ansi(cp.stderr)
            out_path = OUT / f"{name}.{kind}.txt"
            out_path.write_text(text + ("\nSTDERR:\n" + err if err else ""))
            outputs[f"{name}.{kind}"] = {
                "returncode": cp.returncode,
                "stdout_bytes": len(text),
                "stderr_bytes": len(err),
                "path": str(out_path.relative_to(CHAL)),
            }
    # Pull a focused call/xref table for high-value imports and strings.
    high_value = [
        "sym.imp.system",
        "sym.imp.open",
        "sym.imp.fopen",
        "sym.imp.read",
        "sym.imp.write",
        "sym.imp.strstr",
        "sym.imp.strcmp",
        "sym.imp.strncmp",
        "str._type_:_auth___ok_:true",
        "str._type_:_process___ok_:true__folder_:__u___count_:_d",
        "str._app_uploads",
    ]
    xref_summary = {}
    for sym in high_value:
        cp = r2([f"axt {sym}"])
        text = strip_ansi(cp.stdout)
        xref_summary[sym] = text.splitlines()
    (OUT / "xrefs.json").write_text(json.dumps(xref_summary, indent=2) + "\n")
    # Crude branch facts from decompiled/disassembly text.
    client = (OUT / "client_handler.pdf.txt").read_text(errors="replace")
    facts = {
        "has_process_gate_not_allowed": "not_allowed" in client or "not allowed" in client,
        "has_auth_required": "auth required" in client,
        "has_auth_ok_true": "auth\\\",\\\"ok\\\":true" in client or '"auth","ok":true' in client,
        "system_call_count_client": client.count("sym.imp.system"),
        "strcmp_count_client": client.count("sym.imp.strcmp"),
        "strncmp_count_client": client.count("sym.imp.strncmp"),
        "strstr_count_client": client.count("sym.imp.strstr"),
        "interesting_offsets": {},
    }
    for needle in ["not_allowed", "auth_required", "auth_ok_true", "system", "ffmpeg", "whale", "unknown_type"]:
        m = re.search(needle.replace("_", ".*"), client, re.I)
        facts["interesting_offsets"][needle] = m.start() if m else -1
    (OUT / "summary.json").write_text(json.dumps({"outputs": outputs, "facts": facts}, indent=2) + "\n")
    print(json.dumps({"outputs": len(outputs), "facts": facts}, indent=2))


if __name__ == "__main__":
    main()
