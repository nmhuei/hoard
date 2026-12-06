#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import shutil
import subprocess
from pathlib import Path


CHAL = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "whws_focus_canary_axt_dump"
INNER = CHAL / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"
SANDBOX = Path("/Users/jeromequeck/CTF/sandbox/box")

FOCUS = [
    "wf04_read",
    "wf10_json",
    "wf17_process_path",
    "wf18_media_child",
    "wf1b_ffmpeg",
    "wf1c_handshake",
    "wf1d_client_loop",
    "wf1f_server",
    "wf22_dump",
    "wf23_vm",
    "wf24_guard",
    "main_entry",
]


def rel(path: Path) -> str:
    return str(path.relative_to(CHAL))


def box(command: str, timeout: int = 180) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [str(SANDBOX), str(CHAL), "bash", "-lc", command],
        cwd=CHAL,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
    )


def box_json(command: str, timeout: int = 120):
    cp = box(command, timeout=timeout)
    if cp.returncode != 0:
        return {"error": cp.stderr, "stdout": cp.stdout}
    return json.loads(cp.stdout or "null")


def unwrap_strings(obj):
    if isinstance(obj, dict) and isinstance(obj.get("strings"), list):
        return obj["strings"]
    return obj


def strip_ansi(text: str) -> str:
    return re.sub(r"\x1b\[[0-9;:]*m", "", text)


def main() -> int:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    target = f"/work/{rel(INNER)}"

    strings = unwrap_strings(box_json(f"rabin2 -zj {target}", timeout=90))
    if not isinstance(strings, list):
        summary = {"error": "bad_strings_json", "type": type(strings).__name__}
        (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        print(json.dumps(summary, indent=2))
        return 1

    selected = []
    for row in strings:
        text = row.get("string") or ""
        vaddr = row.get("vaddr")
        if not isinstance(text, str) or not isinstance(vaddr, int):
            continue
        m = re.search(r"LOCAL_XREF_CANARY\s+([A-Za-z0-9_]+)", text)
        if not m or m.group(1) not in FOCUS:
            continue
        selected.append({"label": m.group(1), "vaddr": vaddr, "string": text})

    commands = ["e scr.color=false", "aaa"]
    for item in selected:
        commands.append(f"?e __AxtBegin {item['label']} {item['vaddr']:#x}")
        commands.append(f"axt @ {item['vaddr']:#x}")
        commands.append("?e __AxtEnd")
    cmd = " ".join(f"-c {json.dumps(c)}" for c in commands)
    cp = box(f"r2 -2 -q {cmd} {target}", timeout=240)
    xref_text = strip_ansi(cp.stdout)
    (OUT / "axt_raw.txt").write_text(xref_text + ("\nSTDERR:\n" + strip_ansi(cp.stderr) if cp.stderr else ""))

    by_key: dict[str, list[str]] = {}
    current = None
    for line in xref_text.splitlines():
        if line.startswith("__AxtBegin "):
            _, label, addr = line.split(maxsplit=2)
            current = f"{label}@{addr}"
            by_key[current] = []
        elif line.startswith("__AxtEnd"):
            current = None
        elif current:
            by_key[current].append(line)

    func_re = re.compile(r"^(?P<func>fcn\.[0-9a-fA-F]+|main|\(nofunc\))\s+(?P<at>0x[0-9a-fA-F]+)")
    rows = []
    function_addrs = set()
    for item in selected:
        key = f"{item['label']}@{item['vaddr']:#x}"
        refs = []
        for line in by_key.get(key, []):
            m = func_re.match(line)
            if not m:
                refs.append({"raw": line})
                continue
            func = m.group("func")
            at = int(m.group("at"), 16)
            func_addr = None
            if func.startswith("fcn."):
                func_addr = int(func.split(".")[1], 16)
                function_addrs.add(func_addr)
            refs.append({"raw": line, "func": func, "func_addr": func_addr, "at": at})
        rows.append({**item, "refs": refs})

    # These addresses are useful context even if only one focus label points at them.
    for extra in [0x2d40, 0x4150, 0x5e10]:
        function_addrs.add(extra)

    dump_cmds = ["e scr.color=false", "aaa"]
    for addr in sorted(function_addrs):
        dump_cmds.append(f"?e __FuncBegin {addr:#x}")
        dump_cmds.append(f"pdf @ {addr:#x}")
        dump_cmds.append(f"pdc @ {addr:#x}")
        dump_cmds.append("?e __FuncEnd")
    dump_cp = box(f"r2 -2 -q {' '.join(f'-c {json.dumps(c)}' for c in dump_cmds)} {target}", timeout=300)
    dump_text = strip_ansi(dump_cp.stdout)
    (OUT / "focus_functions.txt").write_text(dump_text + ("\nSTDERR:\n" + strip_ansi(dump_cp.stderr) if dump_cp.stderr else ""))

    compact = []
    for row in rows:
        funcs = sorted({
            (ref.get("func_addr"), ref.get("func"))
            for ref in row["refs"]
            if ref.get("func")
        }, key=lambda x: (x[0] is None, x[0] or 0, x[1] or ""))
        compact.append({
            "label": row["label"],
            "vaddr": row["vaddr"],
            "ref_count": len(row["refs"]),
            "functions": funcs,
        })

    summary = {
        "selected_string_count": len(selected),
        "labels": sorted(set(item["label"] for item in selected)),
        "unique_function_addrs": [f"{addr:#x}" for addr in sorted(function_addrs)],
        "focus": compact,
        "raw_xrefs": rel(OUT / "axt_raw.txt"),
        "function_dump": rel(OUT / "focus_functions.txt"),
    }
    (OUT / "report.json").write_text(json.dumps({"summary": summary, "rows": rows}, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
