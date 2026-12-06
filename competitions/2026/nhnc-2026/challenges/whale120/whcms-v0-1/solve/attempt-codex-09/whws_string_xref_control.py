#!/usr/bin/env python3
from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path


CHAL = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "whws_string_xref_control"
INNER = CHAL / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"
SANDBOX = Path("/Users/jeromequeck/CTF/sandbox/box")

NEEDLES = [
    "auth required",
    "not allowed",
    "unknown type",
    "process ok:true",
    "ffmpeg -y -i",
    "LOCAL_XREF_CANARY wf04_read",
    "LOCAL_XREF_CANARY wf22_dump",
]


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
    return json.loads(cp.stdout or "null")


def unwrap_strings(obj):
    if isinstance(obj, dict) and isinstance(obj.get("strings"), list):
        return obj["strings"]
    return obj


def func_at(funcs: list[dict], addr: int) -> dict | None:
    for f in funcs:
        start = f.get("offset")
        size = f.get("size") or 0
        if isinstance(start, int) and start <= addr < start + size:
            return f
    return None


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
        summary = {
            "error": "bad_tool_json",
            "strings_type": type(strings).__name__,
            "axrefs_type": type(axrefs).__name__,
            "funcs_type": type(funcs).__name__,
        }
        (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        print(json.dumps(summary, indent=2))
        return 1

    rows = []
    for needle in NEEDLES:
        matches = []
        for s in strings:
            text = s.get("string") or ""
            vaddr = s.get("vaddr")
            if needle not in text or not isinstance(vaddr, int):
                continue
            refs = []
            span = max(1, len(text))
            for xr in axrefs:
                to = xr.get("to")
                frm = xr.get("from")
                if not isinstance(to, int) or not isinstance(frm, int):
                    continue
                if vaddr <= to < vaddr + span:
                    f = func_at(funcs, frm)
                    refs.append({
                        "from": frm,
                        "to": to,
                        "type": xr.get("type"),
                        "func_offset": f.get("offset") if f else None,
                        "func_name": f.get("name") if f else None,
                        "func_size": f.get("size") if f else None,
                    })
            matches.append({"string": text, "vaddr": vaddr, "refs": refs})
        rows.append({
            "needle": needle,
            "matches": len(matches),
            "total_refs": sum(len(m["refs"]) for m in matches),
            "functions": sorted({
                (ref["func_offset"], ref["func_name"], ref["func_size"])
                for m in matches
                for ref in m["refs"]
            }, key=lambda x: (x[0] is None, x[0] or 0)),
            "items": matches,
        })

    summary = {
        "rows": [
            {k: v for k, v in row.items() if k != "items"}
            for row in rows
        ]
    }
    (OUT / "report.json").write_text(json.dumps({"summary": summary, "rows": rows}, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
