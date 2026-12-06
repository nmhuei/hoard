#!/usr/bin/env python3
from __future__ import annotations

import json
from collections import deque
from pathlib import Path

import angr


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "angr_whws_static_sink_probe"
INNER = CHAL / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"

HIGH_IMPORTS = {
    "system",
    "execve",
    "popen",
    "open",
    "open64",
    "openat",
    "fopen",
    "fopen64",
    "read",
    "write",
    "send",
    "sendto",
    "socket",
    "bind",
    "listen",
    "accept",
    "connect",
    "fork",
    "clone",
    "getenv",
    "chmod",
    "unlink",
}


def call_target_name(proj: angr.Project, target: int | None) -> str | None:
    if target is None:
        return None
    sym = proj.loader.find_symbol(target)
    if sym is not None:
        return sym.name
    for name, addr in proj.loader.main_object.plt.items():
        if addr == target:
            return name
    return None


def bfs_predecessors(callgraph, start: int, limit_depth: int = 4, max_nodes: int = 80) -> list[dict]:
    rows = []
    q = deque([(start, 0)])
    seen = {start}
    while q and len(rows) < max_nodes:
        node, depth = q.popleft()
        rows.append({"addr": node, "depth": depth})
        if depth >= limit_depth:
            continue
        for pred in callgraph.predecessors(node):
            if pred in seen:
                continue
            seen.add(pred)
            q.append((pred, depth + 1))
    return rows


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    proj = angr.Project(str(INNER), auto_load_libs=False)
    cfg = proj.analyses.CFGFast(normalize=True, data_references=True, cross_references=True)
    funcs = cfg.kb.functions
    plt = dict(proj.loader.main_object.plt)
    imported = {name: addr for name, addr in plt.items() if name in HIGH_IMPORTS}
    high_calls: list[dict] = []
    for func in funcs.values():
        try:
            call_sites = list(func.get_call_sites())
        except Exception:
            continue
        for site in call_sites:
            try:
                target = func.get_call_target(site)
            except Exception:
                target = None
            name = call_target_name(proj, target)
            if name in HIGH_IMPORTS:
                high_calls.append(
                    {
                        "function_addr": func.addr,
                        "function_name": func.name,
                        "call_site": site,
                        "target": target,
                        "target_name": name,
                    }
                )
    by_import: dict[str, list[dict]] = {}
    for row in high_calls:
        by_import.setdefault(row["target_name"], []).append(row)

    sink_callers = sorted({row["function_addr"] for row in high_calls if row["target_name"] in {"system", "execve", "popen"}})
    predecessor_slices = {}
    for addr in sink_callers:
        predecessor_slices[hex(addr)] = bfs_predecessors(cfg.kb.callgraph, addr)

    # Independent string check at file/vaddr-equal offsets for high-signal terms.
    data = INNER.read_bytes()
    string_terms = [b"readflag", b"flag.txt", b"/flag", b"NHNC{", b"debug", b"process", b"auth required", b"not allowed"]
    string_hits = {}
    for term in string_terms:
        hits = []
        start = 0
        while True:
            idx = data.find(term, start)
            if idx < 0:
                break
            hits.append({"offset": idx, "context": data[max(0, idx - 80) : idx + len(term) + 80].decode("latin1", "replace")})
            start = idx + 1
        string_hits[term.decode()] = hits[:20]

    summary = {
        "arch": proj.arch.name,
        "entry": proj.entry,
        "function_count": len(funcs),
        "plt_high_imports": imported,
        "high_call_counts": {name: len(rows) for name, rows in sorted(by_import.items())},
        "system_like_callers": [hex(x) for x in sink_callers],
        "system_like_predecessor_slices": predecessor_slices,
        "string_hit_counts": {term: len(hits) for term, hits in string_hits.items()},
        "string_hits": string_hits,
        "high_calls": high_calls,
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({
        "function_count": summary["function_count"],
        "high_call_counts": summary["high_call_counts"],
        "system_like_callers": summary["system_like_callers"],
        "string_hit_counts": summary["string_hit_counts"],
        "system_like_predecessor_slices": summary["system_like_predecessor_slices"],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
