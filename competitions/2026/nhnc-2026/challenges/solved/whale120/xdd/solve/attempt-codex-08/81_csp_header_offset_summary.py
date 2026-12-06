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
JSON_OUT = ROOT / "81_csp_header_offset_summary.json"
TEXT_OUT = ROOT / "81_csp_header_offset_summary.out"


def load_probe80():
    spec = importlib.util.spec_from_file_location("probe80", ROOT / "80_csp_header_lifecycle_probe.py")
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load probe80")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


probe80 = load_probe80()


LINE_RE = re.compile(
    r"seq=(?P<seq>\d+) pid=(?P<pid>\d+) kind=(?P<kind>\S+)"
    r"(?: idx=(?P<idx>\d+) size=(?P<size>\d+) ret=(?P<ret>\S+)|"
    r" ptr=(?P<ptr>\S+) len=(?P<len>\d+) folio=(?P<folio>\S+) block=(?P<block>\S+) caller_file=(?P<file>\S+) caller_sym=(?P<sym>\S+) hex=(?P<hex>[0-9a-f]*))"
)


def log_size() -> int:
    p = probe80.docker_exec(f"stat -c%s {probe80.REMOTE_LOG} 2>/dev/null || echo 0", timeout=10)
    try:
        return int((p.stdout.strip().splitlines() or ["0"])[-1])
    except ValueError:
        return 0


def log_from(offset: int) -> str:
    # tail is 1-indexed. If the file was rotated/truncated, fall back to the whole file.
    p = probe80.docker_exec(
        f"sz=$(stat -c%s {probe80.REMOTE_LOG} 2>/dev/null || echo 0); "
        f"if [ \"$sz\" -ge {offset} ]; then tail -c +{offset + 1} {probe80.REMOTE_LOG}; else cat {probe80.REMOTE_LOG}; fi",
        timeout=20,
    )
    return p.stdout


def decode_hex(hex_text: str) -> str:
    try:
        return bytes.fromhex(hex_text).decode("latin1", "replace")
    except Exception:
        return ""


def parse_block(block: str) -> dict | None:
    if block in ("none", "unmapped"):
        return None
    parts = block.split(":")
    if len(parts) != 4:
        return None
    try:
        return {
            "ptr": parts[0],
            "size": int(parts[1]),
            "block_delta": int(parts[2]),
            "ptr_delta": int(parts[3]),
        }
    except ValueError:
        return None


def parse_events(raw: str) -> list[dict]:
    events = []
    for line in raw.splitlines():
        m = LINE_RE.search(line)
        if not m:
            continue
        d = {k: v for k, v in m.groupdict().items() if v is not None}
        d["seq"] = int(d["seq"])
        d["pid"] = int(d["pid"])
        if "idx" in d:
            d["idx"] = int(d["idx"])
            d["size"] = int(d["size"])
        if "len" in d:
            d["len"] = int(d["len"])
            d["text"] = decode_hex(d.get("hex", ""))
            d["block_parsed"] = parse_block(d.get("block", ""))
        events.append(d)
    return events


def escaped_len(data: bytes) -> int:
    total = 0
    for b in data:
        if b == ord("&"):
            total += 5
        elif b in (ord("<"), ord(">")):
            total += 4
        elif b in (ord('"'), ord("'")):
            total += 6
        else:
            total += 1
    return total


def summarize_events(events: list[dict], name: bytes) -> dict:
    folio = [e for e in events if e["kind"] == "folio_emalloc"]
    by_pid = collections.defaultdict(list)
    for e in events:
        by_pid[e["pid"]].append(e)
    folio_pids = sorted({e["pid"] for e in folio})
    csp_events = [
        e for e in events
        if e.get("text", "").startswith("Content-Security-Policy:")
        or "Content-Security-Policy:" in e.get("text", "")
    ]
    nonce_events = [
        e for e in events
        if "nonce-" in e.get("text", "") and "Content-Security-Policy:" not in e.get("text", "")
    ]
    csp_blocks = [e["block_parsed"] for e in csp_events if e.get("block_parsed")]
    nonce_blocks = [e["block_parsed"] for e in nonce_events if e.get("block_parsed")]
    return {
        "raw_line_count": len(events),
        "pids": sorted(by_pid),
        "folio_pids": folio_pids,
        "folio_allocs": [(e["pid"], e["idx"], e["size"], e["ret"]) for e in folio],
        "event_kinds": dict(collections.Counter(e["kind"] for e in events)),
        "write_end_delta_est": escaped_len(name) + 25,
        "csp_event_count": len(csp_events),
        "nonce_event_count": len(nonce_events),
        "csp_block_deltas": sorted({b["block_delta"] for b in csp_blocks}),
        "csp_ptr_deltas": sorted({b["ptr_delta"] for b in csp_blocks}),
        "nonce_block_deltas": sorted({b["block_delta"] for b in nonce_blocks}),
        "nonce_ptr_deltas": sorted({b["ptr_delta"] for b in nonce_blocks}),
        "csp_samples": [
            {
                "kind": e["kind"],
                "pid": e["pid"],
                "block": e.get("block"),
                "file": e.get("file"),
                "text": e.get("text", "")[:140],
            }
            for e in csp_events[:5]
        ],
        "nonce_samples": [
            {
                "kind": e["kind"],
                "pid": e["pid"],
                "block": e.get("block"),
                "file": e.get("file"),
                "text": e.get("text", "")[:100],
            }
            for e in nonce_events[:5]
        ],
    }


def main() -> int:
    probe80.probe72.ensure_dist_and_image()
    compile_info = probe80.compile_preload()
    start_info = probe80.start_stack()
    results = []
    try:
        for idx, (label, name, carry) in enumerate(probe80.cases()):
            loc = probe80.create_note(name, b"", f"codex81-{idx}")
            offset = log_size()
            status, headers, body = probe80.req(loc + "&" + urllib.parse.urlencode({"carry": carry}), timeout=6)
            time.sleep(0.15)
            raw = log_from(offset)
            log_path = probe80.WORK / f"81_offset_{label}.log"
            log_path.write_text(raw)
            events = parse_events(raw)
            summary = summarize_events(events, name)
            csp = headers.get("Content-Security-Policy", "")
            results.append(
                {
                    "label": label,
                    "name_len": len(name),
                    "status": status,
                    "error": headers.get("X-Codex-Error"),
                    "body_len": len(body),
                    "normal_nonce": bool(re.search(r"script-src 'nonce-[0-9a-f]{32}'", csp)),
                    "log_path": str(log_path.relative_to(ROOT)),
                    "summary": summary,
                }
            )
    finally:
        probe80.stop_stack()

    out = {
        "compile": compile_info,
        "start": start_info,
        "case_count": len(results),
        "status_counts": dict(collections.Counter(str(r["status"]) for r in results)),
        "results": results,
    }
    JSON_OUT.write_text(json.dumps(out, indent=2, sort_keys=True))
    lines = [
        "# CSP header offset summary",
        f"case_count={out['case_count']} status_counts={out['status_counts']} so_size={compile_info['so_size']}",
    ]
    for r in results:
        s = r["summary"]
        lines.append(
            f"{r['label']}: status={r['status']} err={r['error']} normal_nonce={r['normal_nonce']} "
            f"write_end={s['write_end_delta_est']} folio={s['folio_allocs']} "
            f"csp_blocks={s['csp_block_deltas']} csp_ptrs={s['csp_ptr_deltas']} "
            f"nonce_blocks={s['nonce_block_deltas']} nonce_ptrs={s['nonce_ptr_deltas']} "
            f"kinds={s['event_kinds']} log={r['log_path']}"
        )
    TEXT_OUT.write_text("\n".join(lines) + "\n")
    print(TEXT_OUT.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
