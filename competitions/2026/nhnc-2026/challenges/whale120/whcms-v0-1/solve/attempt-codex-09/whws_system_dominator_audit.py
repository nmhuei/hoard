#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path
import subprocess


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "whws_system_dominator_audit"
INNER = CHAL / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"


NEEDLES = [
    "system",
    "ffmpeg",
    "process",
    "admin",
    "whale",
    "member",
    "not allowed",
    "auth required",
    "unknown type",
    "strcmp",
    "fcn.00003710",
]


def run_r2(cmd: str) -> str:
    cp = subprocess.run(
        ["r2", "-2", "-q", "-e", "scr.color=false", "-A", "-c", cmd, str(INNER)],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=90,
    )
    if cp.returncode != 0:
        raise RuntimeError(f"r2 failed {cmd}: {cp.stderr[-1000:]}")
    return cp.stdout


def load_json(cmd: str):
    raw = run_r2(cmd)
    try:
        return json.loads(raw)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"bad json for {cmd}: {raw[:1000]}") from exc


def block_text(block: dict) -> str:
    parts = []
    for op in block.get("ops", []):
        parts.append(str(op.get("disasm") or op.get("opcode") or ""))
        parts.append(str(op.get("opstr") or ""))
    return "\n".join(parts)


def block_successors(block: dict, block_offsets: set[int]) -> list[int]:
    out = []
    for key in ("jump", "fail"):
        val = block.get(key)
        if isinstance(val, int) and val in block_offsets:
            out.append(val)
    # Some r2 graph blocks have no jump/fail for fallthrough; approximate it from
    # the next block only when the last op is not an explicit terminal branch.
    return sorted(set(out))


def compute_dominators(entry: int, graph: dict[int, list[int]]) -> dict[int, set[int]]:
    nodes = set(graph)
    for succs in graph.values():
        nodes.update(succs)
    preds = {n: set() for n in nodes}
    for src, succs in graph.items():
        for dst in succs:
            preds.setdefault(dst, set()).add(src)
    dom = {n: set(nodes) for n in nodes}
    dom[entry] = {entry}
    changed = True
    while changed:
        changed = False
        for n in nodes:
            if n == entry:
                continue
            if preds.get(n):
                new = {n} | set.intersection(*(dom[p] for p in preds[n]))
            else:
                new = {n}
            if new != dom[n]:
                dom[n] = new
                changed = True
    return dom


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    graph_json = load_json("agfj @ 0x4150")
    pdf_json = load_json("pdfj @ 0x4150")
    strings_json = load_json("izzj")
    xrefs_system = run_r2("axt @ sym.imp.system")
    (OUT / "agfj_0x4150.json").write_text(json.dumps(graph_json, indent=2) + "\n")
    (OUT / "pdfj_0x4150.json").write_text(json.dumps(pdf_json, indent=2) + "\n")
    (OUT / "strings.json").write_text(json.dumps(strings_json, indent=2) + "\n")
    (OUT / "axt_system.txt").write_text(xrefs_system)

    graph0 = graph_json[0] if isinstance(graph_json, list) and graph_json else {}
    blocks = graph0.get("blocks", [])
    by_off = {int(b.get("offset", b.get("addr"))): b for b in blocks if "offset" in b or "addr" in b}
    block_offsets = set(by_off)
    graph = {off: block_successors(block, block_offsets) for off, block in by_off.items()}
    entry = int(graph0.get("offset", 0x4150))

    system_blocks = []
    annotated = []
    for off, block in by_off.items():
        txt = block_text(block)
        labels = [n for n in NEEDLES if n.lower() in txt.lower()]
        if labels:
            annotated.append({"offset": off, "labels": labels, "text": txt[-1200:]})
        if "system" in txt:
            system_blocks.append(off)

    dom = compute_dominators(entry, graph) if by_off else {}
    target_dominators = {}
    for target in system_blocks:
        rows = []
        for off in sorted(dom.get(target, [])):
            txt = block_text(by_off[off])
            labels = [n for n in NEEDLES if n.lower() in txt.lower()]
            rows.append({"offset": off, "labels": labels, "text": txt[-1000:]})
        target_dominators[str(target)] = rows

    interesting_strings = []
    strings_rows = strings_json.get("strings", strings_json) if isinstance(strings_json, dict) else strings_json
    for s in strings_rows:
        val = str(s.get("string", s.get("name", ""))) if isinstance(s, dict) else str(s)
        if any(n.lower() in val.lower() for n in NEEDLES + ["flag", "readflag", "/flag"]):
            interesting_strings.append(s)

    summary = {
        "block_count": len(blocks),
        "entry": entry,
        "system_blocks": system_blocks,
        "annotated_blocks": annotated,
        "target_dominators": target_dominators,
        "system_xrefs": xrefs_system.strip().splitlines(),
        "interesting_strings": interesting_strings[:200],
        "has_flag_string": any("flag" in json.dumps(s).lower() for s in interesting_strings),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
