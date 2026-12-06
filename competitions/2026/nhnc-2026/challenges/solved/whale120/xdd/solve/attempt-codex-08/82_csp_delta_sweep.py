#!/usr/bin/env python3
from __future__ import annotations

import collections
import importlib.util
import json
import re
import time
import urllib.parse
from pathlib import Path


ROOT = Path(__file__).resolve().parent
JSON_OUT = ROOT / "82_csp_delta_sweep.json"
TEXT_OUT = ROOT / "82_csp_delta_sweep.out"


def load(name: str, file: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / file)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {file}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


probe80 = load("probe80", "80_csp_header_lifecycle_probe.py")
probe81 = load("probe81", "81_csp_header_offset_summary.py")


def quote_cases() -> list[tuple[str, bytes]]:
    cases: list[tuple[str, bytes]] = []
    for q in range(0, 521, 4):
        cases.append((f"q{q:03d}", b"'" * q))
    for q in range(0, 519, 8):
        cases.append((f"q{q:03d}_len1800", b"'" * q + (0x1800).to_bytes(2, "little")))
    return cases


def in_reach(deltas: list[int], write_end: int) -> list[int]:
    return sorted({d for d in deltas if 0 <= d <= write_end})


def main() -> int:
    probe80.probe72.ensure_dist_and_image()
    compile_info = probe80.compile_preload()
    start_info = probe80.start_stack()
    results = []
    try:
        for idx, (label, name) in enumerate(quote_cases()):
            loc = probe80.create_note(name, b"", f"codex82-{idx}")
            offset = probe81.log_size()
            status, headers, body = probe80.req(loc + "&" + urllib.parse.urlencode({"carry": "C82"}), timeout=6)
            time.sleep(0.03)
            raw = probe81.log_from(offset)
            events = probe81.parse_events(raw)
            summary = probe81.summarize_events(events, name)
            csp = headers.get("Content-Security-Policy", "")
            write_end = summary["write_end_delta_est"]
            csp_ptr_reach = in_reach(summary["csp_ptr_deltas"], write_end)
            csp_block_reach = in_reach(summary["csp_block_deltas"], write_end)
            nonce_ptr_reach = in_reach(summary["nonce_ptr_deltas"], write_end)
            nonce_block_reach = in_reach(summary["nonce_block_deltas"], write_end)
            interesting = bool(csp_ptr_reach or csp_block_reach or nonce_ptr_reach or nonce_block_reach) or status != 200
            rec = {
                "label": label,
                "name_len": len(name),
                "escaped_len": probe81.escaped_len(name),
                "write_end": write_end,
                "status": status,
                "error": headers.get("X-Codex-Error"),
                "body_len": len(body),
                "normal_nonce": bool(re.search(r"script-src 'nonce-[0-9a-f]{32}'", csp)),
                "csp_ptr_min_pos": min([d for d in summary["csp_ptr_deltas"] if d >= 0], default=None),
                "csp_block_min_pos": min([d for d in summary["csp_block_deltas"] if d >= 0], default=None),
                "nonce_ptr_min_pos": min([d for d in summary["nonce_ptr_deltas"] if d >= 0], default=None),
                "nonce_block_min_pos": min([d for d in summary["nonce_block_deltas"] if d >= 0], default=None),
                "csp_ptr_reach": csp_ptr_reach,
                "csp_block_reach": csp_block_reach,
                "nonce_ptr_reach": nonce_ptr_reach,
                "nonce_block_reach": nonce_block_reach,
                "folio_allocs": summary["folio_allocs"],
                "event_kinds": summary["event_kinds"],
                "raw_line_count": summary["raw_line_count"],
                "interesting": interesting,
            }
            results.append(rec)
    finally:
        probe80.stop_stack()

    reachable = [r for r in results if r["csp_ptr_reach"] or r["csp_block_reach"] or r["nonce_ptr_reach"] or r["nonce_block_reach"]]
    failures = [r for r in results if r["status"] != 200]
    normal_nonce_false = [r for r in results if r["status"] == 200 and not r["normal_nonce"]]
    out = {
        "compile": compile_info,
        "start": start_info,
        "case_count": len(results),
        "status_counts": dict(collections.Counter(str(r["status"]) for r in results)),
        "reachable_count": len(reachable),
        "failure_count": len(failures),
        "normal_nonce_false_count": len(normal_nonce_false),
        "reachable": reachable,
        "failures": failures,
        "normal_nonce_false": normal_nonce_false,
        "results": results,
    }
    JSON_OUT.write_text(json.dumps(out, indent=2, sort_keys=True))

    best_nonce = sorted(
        [r for r in results if r["nonce_ptr_min_pos"] is not None],
        key=lambda r: r["nonce_ptr_min_pos"] - r["write_end"],
    )[:12]
    best_csp = sorted(
        [r for r in results if r["csp_ptr_min_pos"] is not None],
        key=lambda r: r["csp_ptr_min_pos"] - r["write_end"],
    )[:12]
    lines = [
        "# CSP/nonce delta sweep",
        f"case_count={out['case_count']} status_counts={out['status_counts']} reachable_count={len(reachable)} failure_count={len(failures)} normal_nonce_false_count={len(normal_nonce_false)}",
        "best_nonce_gap=" + json.dumps([
            {
                "label": r["label"],
                "write_end": r["write_end"],
                "nonce_ptr_min_pos": r["nonce_ptr_min_pos"],
                "gap": None if r["nonce_ptr_min_pos"] is None else r["nonce_ptr_min_pos"] - r["write_end"],
            }
            for r in best_nonce
        ]),
        "best_csp_gap=" + json.dumps([
            {
                "label": r["label"],
                "write_end": r["write_end"],
                "csp_ptr_min_pos": r["csp_ptr_min_pos"],
                "gap": None if r["csp_ptr_min_pos"] is None else r["csp_ptr_min_pos"] - r["write_end"],
            }
            for r in best_csp
        ]),
    ]
    if reachable:
        lines.append("reachable_cases=" + json.dumps(reachable[:20], sort_keys=True))
    if failures:
        lines.append("failures=" + json.dumps(failures[:20], sort_keys=True))
    TEXT_OUT.write_text("\n".join(lines) + "\n")
    print(TEXT_OUT.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
