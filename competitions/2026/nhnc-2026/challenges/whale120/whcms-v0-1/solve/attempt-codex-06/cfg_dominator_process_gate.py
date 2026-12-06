#!/usr/bin/env python3
import json
import subprocess
from pathlib import Path


ATT = Path(__file__).resolve().parent
OUT = ATT / "cfg_dominator_process_gate"
OUT.mkdir(exist_ok=True)
ELF = ATT / "whws_inner.elf"

cmd = ["r2", "-q", "-A", "-c", "s 0x4150; agfj", str(ELF)]
got = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
(OUT / "r2.stderr").write_text(got.stderr)
(OUT / "agfj.json").write_text(got.stdout)

raw = got.stdout[got.stdout.find("[") :]
funcs = json.loads(raw)
fn = funcs[0]
blocks = fn["blocks"]
nodes = {b["addr"]: b for b in blocks}

def block_for(addr):
    for b in blocks:
        if b["addr"] <= addr < b["addr"] + b["size"]:
            return b["addr"]
    return None

edges = {b["addr"]: set() for b in blocks}
for b in blocks:
    for key in ("jump", "fail"):
        if key in b and b[key] in nodes:
            edges[b["addr"]].add(b[key])
    # Some radare2 blocks with internal switch/jump metadata keep destinations only in ops.
    for op in b.get("ops", []):
        for key in ("jump", "fail"):
            dst = op.get(key)
            if isinstance(dst, int) and dst in nodes:
                edges[b["addr"]].add(dst)

entry = fn["addr"]
reachable = set()
stack = [entry]
while stack:
    n = stack.pop()
    if n in reachable:
        continue
    reachable.add(n)
    stack.extend(edges.get(n, ()))

preds = {n: set() for n in nodes}
for src, dsts in edges.items():
    for dst in dsts:
        preds.setdefault(dst, set()).add(src)

dom = {n: set(reachable) for n in reachable}
dom[entry] = {entry}
changed = True
while changed:
    changed = False
    for n in sorted(reachable):
        if n == entry:
            continue
        ps = [p for p in preds.get(n, ()) if p in reachable]
        if not ps:
            new = {n}
        else:
            new = set.intersection(*(dom[p] for p in ps)) | {n}
        if new != dom[n]:
            dom[n] = new
            changed = True

targets = {
    "process_flag_cmp": 0x49A9,
    "process_role_cmp_setup": 0x49B4,
    "process_user_cmp_setup": 0x49CE,
    "not_allowed_send": 0x4B13,
    "process_false_send": 0x5265,
    "process_whale_string": 0x52B0,
    "process_ok_format": 0x55C2,
    "auth_success_flag_write": 0x5B19,
}
target_blocks = {name: block_for(addr) for name, addr in targets.items()}

process_ok_block = target_blocks["process_ok_format"]
dominators = sorted(dom.get(process_ok_block, set()))
dominator_names = {
    name: (blk in dom.get(process_ok_block, set()) if blk is not None else False)
    for name, blk in target_blocks.items()
}

def block_ops(addr, limit=8):
    b = nodes.get(addr)
    if not b:
        return []
    return [
        {
            "addr": hex(op["addr"]),
            "type": op.get("type"),
            "disasm": op.get("disasm"),
        }
        for op in b.get("ops", [])[:limit]
    ]

report = {
    "function": {"addr": hex(fn["addr"]), "size": fn["size"], "blocks": len(blocks), "reachable_blocks": len(reachable)},
    "target_blocks": {k: (hex(v) if v is not None else None) for k, v in target_blocks.items()},
    "process_ok_block": hex(process_ok_block) if process_ok_block is not None else None,
    "dominator_target_membership": dominator_names,
    "process_ok_dominator_count": len(dominators),
    "process_ok_dominators_tail": [hex(x) for x in dominators[-20:]],
    "target_block_ops": {k: block_ops(v) for k, v in target_blocks.items() if v is not None},
}
(OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")

lines = [
    "# CFG Dominator Process Gate",
    "",
    f"- function_blocks: `{len(blocks)}` reachable: `{len(reachable)}`",
    f"- process_ok_block: `{report['process_ok_block']}`",
    f"- target_blocks: `{report['target_blocks']}`",
    "",
    "## Target Dominates Process OK",
]
for name, val in dominator_names.items():
    lines.append(f"- `{name}`: `{val}`")
lines += ["", "## Process OK Dominator Tail"]
for x in report["process_ok_dominators_tail"]:
    lines.append(f"- `{x}`")
lines += ["", "## Target Block First Ops"]
for name, ops in report["target_block_ops"].items():
    lines.append(f"- `{name}`")
    for op in ops[:4]:
        lines.append(f"  - `{op['addr']} {op['disasm']}`")
(OUT / "summary.md").write_text("\n".join(lines) + "\n")
print((OUT / "summary.md").read_text())
