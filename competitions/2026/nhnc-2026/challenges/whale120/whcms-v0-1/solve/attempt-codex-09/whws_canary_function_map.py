#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path


CHAL = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "whws_canary_function_map"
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


def r2_json(command: str):
    target = f"/work/{rel(INNER)}"
    cp = box(f"r2 -2 -A -q -c {json.dumps(command)} {target}", timeout=90)
    if cp.returncode != 0:
        return {"error": cp.stderr, "stdout": cp.stdout}
    try:
        return json.loads(cp.stdout or "null")
    except json.JSONDecodeError:
        return {"json_error": cp.stdout[:1000], "stderr": cp.stderr}


def r2_text(commands: list[str], timeout: int = 120) -> str:
    target = f"/work/{rel(INNER)}"
    args = " ".join(f"-c {json.dumps(c)}" for c in commands)
    cp = box(f"r2 -2 -A -q {args} {target}", timeout=timeout)
    return cp.stdout + ("\n[stderr]\n" + cp.stderr if cp.stderr else "")


def main() -> int:
    if OUT.exists():
        for p in sorted(OUT.rglob("*"), reverse=True):
            if p.is_file():
                p.unlink()
            elif p.is_dir():
                p.rmdir()
    OUT.mkdir(parents=True, exist_ok=True)

    strings = r2_json("izzj")
    (OUT / "strings.json").write_text(json.dumps(strings, indent=2) + "\n")
    labels = []
    for s in strings if isinstance(strings, list) else []:
        text = s.get("string") or ""
        m = re.search(r"LOCAL_XREF_CANARY\s+([A-Za-z0-9_]+)", text)
        if m:
            labels.append({"label": m.group(1), "vaddr": s.get("vaddr"), "paddr": s.get("paddr"), "string": text})

    label_rows = []
    for row in labels:
        vaddr = row["vaddr"]
        if vaddr is None:
            continue
        xrefs = r2_json(f"axtj @ {vaddr}")
        row["xrefs"] = xrefs
        froms = []
        if isinstance(xrefs, list):
            for xr in xrefs:
                if isinstance(xr, dict) and xr.get("from") is not None:
                    froms.append(xr["from"])
        funcs = []
        for frm in sorted(set(froms)):
            info = r2_json(f"afij @ {frm}")
            funcs.append({"from": frm, "afij": info})
        row["functions"] = funcs
        label_rows.append(row)

    focus_dumps = {}
    for row in label_rows:
        label = row["label"]
        if label not in FOCUS:
            continue
        addrs = []
        for f in row.get("functions", []):
            info = f.get("afij")
            if isinstance(info, list) and info:
                addrs.append(info[0].get("offset", f["from"]))
            else:
                addrs.append(f["from"])
        dumps = []
        for addr in sorted(set(a for a in addrs if a is not None)):
            txt = r2_text([f"s {addr}", "af", "pdf", "pdc"], timeout=120)
            dumps.append({"addr": addr, "dump_file": f"{label}_{addr:x}.txt"})
            (OUT / f"{label}_{addr:x}.txt").write_text(txt, errors="replace")
        focus_dumps[label] = dumps

    compact = []
    for row in label_rows:
        funcs = []
        for f in row.get("functions", []):
            info = f.get("afij")
            if isinstance(info, list) and info:
                first = info[0]
                funcs.append({"offset": first.get("offset"), "name": first.get("name"), "size": first.get("size")})
            else:
                funcs.append({"from": f.get("from")})
        compact.append({"label": row["label"], "vaddr": row["vaddr"], "xref_count": len(row.get("xrefs", []) if isinstance(row.get("xrefs"), list) else []), "functions": funcs})

    summary = {
        "label_count": len(labels),
        "xref_label_count": sum(1 for r in compact if r["xref_count"]),
        "focus": {label: next((r for r in compact if r["label"] == label), None) for label in sorted(FOCUS)},
        "focus_dumps": focus_dumps,
        "all_labels": compact,
    }
    (OUT / "report.json").write_text(json.dumps({"summary": summary, "labels": label_rows}, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
