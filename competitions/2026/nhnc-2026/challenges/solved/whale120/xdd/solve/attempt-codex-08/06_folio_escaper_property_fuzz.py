#!/usr/bin/env python3
from __future__ import annotations

import base64
import json
import os
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent
IMAGE = os.environ.get("XDD_IMAGE", "xdd-codex08")

ACTIVE_TAG_RE = re.compile(rb"<\s*(?:script|img|svg|math|iframe|object|embed|link|meta|style|form|input|a|base)\b", re.I)
EVENT_RE = re.compile(rb"\bon[a-z]{3,}\s*=", re.I)
JS_URL_RE = re.compile(rb"javascript\s*:", re.I)


def b64(data: bytes) -> str:
    return base64.b64encode(data).decode()


def make_cases() -> list[dict]:
    specials = [
        b"<script>alert(1)</script>",
        b"</h1><img src=x onerror=alert(1)>",
        b"</section><meta http-equiv=refresh content='0;url=/drop.php?slot=fuzz'>",
        b"<svg><animate onbegin=alert(1) attributeName=x>",
        b"<a id=fuzz name=fuzz href=/drop.php?slot=fuzz>x</a>",
        b"&lt;script&gt;alert(1)&lt;/script&gt;",
        b"&#60;img src=x onerror=alert(1)&#62;",
        b"\xc0\xbcscript\xc0\xbealert(1)\xc0\xbc/script\xc0\xbe",
        b"\xed\xa0\x80<script>\xed\xb0\x80",
        b"\xf0\x80\x80\xbcimg src=x onerror=1\xf0\x80\x80\xbe",
        b"\x00<script>\x00",
        b"<scr\x00ipt>alert(1)</scr\x00ipt>",
        b"<\timg/src=x/onerror=alert(1)>",
    ]
    lengths = [0, 1, 2, 3, 4, 5, 7, 8, 15, 16, 31, 32, 63, 64, 79, 80, 111, 112, 119, 120, 127, 128, 255, 256, 511, 520]
    cases: list[dict] = []

    def add(label: str, name: bytes, memo: bytes, reserve: bytes = b"R" * 255) -> None:
        cases.append(
            {
                "id": f"c{len(cases):04d}",
                "label": label,
                "name_b64": b64(name[:520]),
                "memo_b64": b64(memo[:1200]),
                "reserve_b64": b64(reserve[:255].ljust(255, b" ")),
            }
        )

    for p in specials:
        add("special-name-" + str(len(p)), p, b"memo")
        add("special-memo-" + str(len(p)), b"name", p)
        add("quotepref-name-" + str(len(p)), b"''''" + p, b"memo")
        add("quotetail-name-" + str(len(p)), p + b"''''", b"memo")

    for n in lengths:
        for marker in [b"<img src=x onerror=1>", b"<script>alert(1)</script>", b"&lt;img src=x onerror=1&gt;"]:
            filler = b"A" * max(0, n - len(marker))
            add(f"boundary-name-prefix-{n}", marker + filler, b"memo")
            add(f"boundary-name-suffix-{n}", filler + marker, b"memo")
            add(f"boundary-memo-prefix-{n}", b"name", marker + (b"B" * max(0, min(1200, n) - len(marker))))
            add(f"boundary-memo-suffix-{n}", b"name", (b"B" * max(0, min(1200, n) - len(marker))) + marker)

    # Keep a few quote-heavy cases to stress the vulnerable expansion without trying nonce adjacency.
    for q in [1, 2, 3, 4, 8, 16, 32, 64, 128, 256, 520]:
        add(f"quote-stress-{q}", b"'" * q, b"memo")
        add(f"quote-stress-with-tag-{q}", (b"'" * min(q, 500)) + b"<img src=x onerror=1>", b"memo")

    return cases


def run_one(case: dict) -> tuple[int, str, str, list[dict]]:
    cases_path = ROOT / f"06_case_{case['id']}.json"
    results_path = ROOT / f"06_result_{case['id']}.json"
    cases_path.write_text(json.dumps([case], indent=2))
    if results_path.exists():
        results_path.unlink()
    cmd = [
        "docker",
        "run",
        "--rm",
        "--platform",
        "linux/amd64",
        "-v",
        f"{ROOT}:/work",
        IMAGE,
        "php",
        "/work/06_folio_escaper_worker.php",
        f"/work/{cases_path.name}",
        f"/work/{results_path.name}",
    ]
    try:
        p = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=12)
        rows = json.loads(results_path.read_text()) if results_path.exists() else []
        return p.returncode, p.stdout, p.stderr, rows
    except subprocess.TimeoutExpired as e:
        return 124, e.stdout or "", e.stderr or "timeout", []
    finally:
        cases_path.unlink(missing_ok=True)
        results_path.unlink(missing_ok=True)


def decode_field(row: dict, key: str) -> bytes:
    try:
        return base64.b64decode(row.get(key, ""), validate=False)
    except Exception:
        return b""


def main() -> int:
    cases = make_cases()
    (ROOT / "06_cases.json").write_text(json.dumps(cases, indent=2))
    results = []
    crashes = []
    stdout_parts = []
    stderr_parts = []
    for idx, case in enumerate(cases):
        rc, stdout, stderr, rows = run_one(case)
        if stdout:
            stdout_parts.append(f"{case['id']} stdout: {stdout[-300:]}")
        if stderr:
            stderr_parts.append(f"{case['id']} stderr: {stderr[-500:]}")
        if rc != 0 or not rows:
            crashes.append({"id": case["id"], "label": case["label"], "returncode": rc, "stderr_tail": stderr[-500:]})
        results.extend(rows)
        if idx and idx % 50 == 0:
            print(f"progress cases={idx}/{len(cases)} crashes={len(crashes)}", flush=True)
    (ROOT / "06_results.json").write_text(json.dumps(results, indent=2, sort_keys=True))
    hits = []
    for row in results:
        name = decode_field(row, "name_b64")
        memo = decode_field(row, "memo_b64")
        for field, value in [("name", name), ("memo", memo)]:
            active = bool(ACTIVE_TAG_RE.search(value))
            event = bool(EVENT_RE.search(value))
            jsurl = bool(JS_URL_RE.search(value))
            raw_lt = b"<" in value
            if active or event or jsurl or raw_lt:
                hits.append(
                    {
                        "id": row.get("id"),
                        "label": row.get("label"),
                        "field": field,
                        "active_tag": active,
                        "event_attr": event,
                        "javascript_url": jsurl,
                        "raw_lt": raw_lt,
                        "value_prefix_repr": repr(value[:220]),
                    }
                )
    report = {
        "image": IMAGE,
        "case_count": len(cases),
        "worker_returncode": 0,
        "worker_stdout": "\n".join(stdout_parts[-20:]),
        "worker_stderr": "\n".join(stderr_parts[-20:]),
        "result_count": len(results),
        "crash_count": len(crashes),
        "crashes": crashes[:200],
        "hit_count": len(hits),
        "hits": hits[:200],
        "conclusion": "No non-crashing output contained raw active markup in this property fuzz set." if not hits else "Some outputs contained raw markup; inspect hits.",
    }
    (ROOT / "06_folio_escaper_property_fuzz.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = [
        "# folio escaper property fuzz",
        f"image={IMAGE}",
        f"cases={len(cases)}",
        "worker_mode=one-docker-run-per-case",
        f"results={len(results)}",
        f"crashes={len(crashes)}",
        f"hit_count={len(hits)}",
        report["conclusion"],
    ]
    for hit in hits[:30]:
        lines.append(
            f"hit {hit['id']} {hit['label']} field={hit['field']} active={hit['active_tag']} "
            f"event={hit['event_attr']} raw_lt={hit['raw_lt']} prefix={hit['value_prefix_repr']}"
        )
    (ROOT / "06_folio_escaper_property_fuzz.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
