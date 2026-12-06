#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import shutil
import subprocess
from pathlib import Path


CHAL = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "whws_canary_batch_map"
INNER = CHAL / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"
SANDBOX = Path("/Users/jeromequeck/CTF/sandbox/box")

FOCUS = {
    "wf04_read",
    "wf10_json",
    "wf17_process_path",
    "wf1b_ffmpeg",
    "wf18_media_child",
    "wf1c_handshake",
    "wf1d_client_loop",
    "wf1f_server",
    "wf22_dump",
    "wf23_vm",
    "wf24_guard",
}


def rel(path: Path) -> str:
    return str(path.relative_to(CHAL))


def box(command: str, timeout: int = 120) -> subprocess.CompletedProcess[str]:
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
    try:
        return json.loads(cp.stdout or "null")
    except json.JSONDecodeError:
        return {"json_error": cp.stdout[:2000], "stderr": cp.stderr}


def find_func(funcs: list[dict], addr: int) -> dict | None:
    for f in funcs:
        start = f.get("offset")
        size = f.get("size") or 0
        if isinstance(start, int) and start <= addr < start + size:
            return f
    return None


def unwrap_strings(obj):
    if isinstance(obj, list):
        return obj
    if isinstance(obj, dict) and isinstance(obj.get("strings"), list):
        return obj["strings"]
    return obj


def main() -> int:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    target = f"/work/{rel(INNER)}"

    strings = unwrap_strings(box_json(f"rabin2 -zzj {target}", timeout=90))
    axrefs = box_json(f"r2 -2 -A -q -c axlj {target}", timeout=120)
    funcs = box_json(f"r2 -2 -A -q -c aflj {target}", timeout=120)
    (OUT / "strings.json").write_text(json.dumps(strings, indent=2) + "\n")
    (OUT / "axrefs.json").write_text(json.dumps(axrefs, indent=2) + "\n")
    (OUT / "functions.json").write_text(json.dumps(funcs, indent=2) + "\n")

    if not isinstance(strings, list) or not isinstance(axrefs, list) or not isinstance(funcs, list):
        summary = {"error": "bad_tool_json", "strings_type": type(strings).__name__, "axrefs_type": type(axrefs).__name__, "funcs_type": type(funcs).__name__}
        (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        print(json.dumps(summary, indent=2))
        return 1

    labels = []
    for s in strings:
        text = s.get("string") or ""
        m = re.search(r"LOCAL_XREF_CANARY\s+([A-Za-z0-9_]+)", text)
        if not m:
            continue
        vaddr = s.get("vaddr")
        if not isinstance(vaddr, int):
            continue
        labels.append({"label": m.group(1), "vaddr": vaddr, "string": text})

    rows = []
    focus_func_addrs = set()
    for lab in labels:
        refs = []
        for xr in axrefs:
            to = xr.get("to")
            frm = xr.get("from")
            if not isinstance(to, int) or not isinstance(frm, int):
                continue
            # Radare sometimes points at the start of the string and sometimes at an interior byte.
            if lab["vaddr"] <= to < lab["vaddr"] + max(1, len(lab["string"])):
                f = find_func(funcs, frm)
                refs.append({
                    "from": frm,
                    "to": to,
                    "type": xr.get("type"),
                    "func_offset": f.get("offset") if f else None,
                    "func_name": f.get("name") if f else None,
                    "func_size": f.get("size") if f else None,
                })
                if lab["label"] in FOCUS and f and isinstance(f.get("offset"), int):
                    focus_func_addrs.add(f["offset"])
        rows.append({**lab, "refs": refs})

    commands = []
    for addr in sorted(focus_func_addrs):
        commands.extend([f"f seek_{addr:x}={addr}", f"pdf @ {addr}", f"pdc @ {addr}"])
    focus_text = ""
    if commands:
        cmd = " ".join(f"-c {json.dumps(c)}" for c in commands)
        cp = box(f"r2 -2 -A -q {cmd} {target}", timeout=180)
        focus_text = cp.stdout + ("\n[stderr]\n" + cp.stderr if cp.stderr else "")
        (OUT / "focus_dumps.txt").write_text(focus_text, errors="replace")

    compact = [
        {
            "label": r["label"],
            "vaddr": r["vaddr"],
            "ref_count": len(r["refs"]),
            "funcs": sorted({(ref.get("func_offset"), ref.get("func_name"), ref.get("func_size")) for ref in r["refs"]}, key=lambda x: (x[0] is None, x[0] or 0)),
        }
        for r in rows
    ]
    summary = {
        "label_count": len(labels),
        "labels_with_refs": sum(1 for r in compact if r["ref_count"]),
        "focus": {label: next((r for r in compact if r["label"] == label), None) for label in sorted(FOCUS)},
        "focus_dump_bytes": len(focus_text),
        "all_labels": compact,
    }
    (OUT / "report.json").write_text(json.dumps({"summary": summary, "rows": rows}, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
