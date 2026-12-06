#!/usr/bin/env python3
from __future__ import annotations

import base64
import json
import os
import random
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent
IMAGE = "xdd-codex08"


def b64(data: bytes) -> str:
    return base64.b64encode(data).decode()


def unb64(text: str) -> bytes:
    return base64.b64decode(text)


def reserve_values() -> list[tuple[str, bytes]]:
    values: list[tuple[str, bytes]] = []
    def add(label: str, value: str | bytes) -> None:
        values.append((label, value.encode() if isinstance(value, str) else value))

    for value in ["", " ", "XDD", "xss", "html", "raw", "safe", "escape", "debug", "template", "memo", "name"]:
        add("word-" + (value or "empty").replace(" ", "space"), value)
    for value in [
        "mode=raw",
        "mode=html",
        "escape=0",
        "sanitize=false",
        "debug=true",
        "format=markdown",
        "render=template",
        "name.raw=1",
        "memo.raw=1",
        '{"mode":"raw"}',
        '{"escape":false}',
        "XDD into XSS",
        "<a id=reserveProbe href=/drop.php?slot=reserve>x</a>",
        "</h1><meta http-equiv=refresh content=0;url=/drop.php?slot=reserve>",
        "<svg><image href=/drop.php?slot=reserve></svg>",
        "<!-- reserve comment -->",
        "\x00raw",
        "raw\x00html",
    ]:
        add("magic-" + str(len(values)), value)
    for length in [1, 2, 3, 4, 7, 8, 15, 16, 31, 32, 63, 64, 127, 128, 254, 255]:
        add(f"A-{length}", b"A" * length)
        add(f"lt-{length}", (b"<" * min(length, 32)).ljust(length, b"B"))
        add(f"nul-{length}", (b"\x00" * min(length, 32)).ljust(length, b"C"))
    rng = random.Random(0xC0DE08)
    alphabet = b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789<>=/'\" \x00;&:{}[]()_-"
    for idx in range(80):
        length = rng.randrange(0, 256)
        add(f"rand-{idx:02d}-{length}", bytes(rng.choice(alphabet) for _ in range(length)))
    return values


def build_cases() -> list[dict]:
    cases = []
    name = b"Reserve <Name> ' \" &"
    memo = b"Reserve memo <b>bold</b> & XDD"
    for idx, (label, reserve) in enumerate(reserve_values()):
        cases.append(
            {
                "id": f"reserve-{idx:04d}",
                "label": label,
                "name_b64": b64(name),
                "memo_b64": b64(memo),
                "reserve_b64": b64(reserve[:255].ljust(255, b" ")),
            }
        )
    return cases


def run_worker_case(case: dict) -> dict:
    mount = str(ROOT)
    current_case = ROOT / "20_current_case.json"
    current_result = ROOT / "20_current_result.json"
    current_case.write_text(json.dumps([case], indent=2, sort_keys=True))
    if current_result.exists():
        current_result.unlink()
    cmd = [
        "docker",
        "run",
        "--rm",
        "--platform",
        "linux/amd64",
        "-v",
        f"{mount}:/work",
        IMAGE,
        "php",
        "/work/20_folio_call.php",
        "/work/20_current_case.json",
        "/work/20_current_result.json",
    ]
    env = os.environ.copy()
    env["DOCKER_HOST"] = env.get("DOCKER_HOST", f"unix://{Path.home()}/.colima/default/docker.sock")
    p = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30, env=env)
    with (ROOT / "20_worker.stdout").open("a") as fp:
        fp.write(f"===== {case['id']} {case['label']} rc={p.returncode} =====\n{p.stdout}\n")
    with (ROOT / "20_worker.stderr").open("a") as fp:
        fp.write(f"===== {case['id']} {case['label']} rc={p.returncode} =====\n{p.stderr}\n")
    if p.returncode != 0 or not current_result.exists():
        marker = re.search(r"__FOLIO_RESULT_BEGIN__\n(.*?)\n__FOLIO_RESULT_END__", p.stdout, re.S)
        if marker:
            rows = json.loads(marker.group(1))
            return rows[0] if rows else {
                "id": case["id"],
                "label": case["label"],
                "reserve_len": len(unb64(case["reserve_b64"])),
                "error": "empty_stdout_result",
            }
        if "__FOLIO_RESULT_END__" in p.stdout:
            body = p.stdout.split("__FOLIO_RESULT_END__", 1)[0].strip()
            if "__FOLIO_RESULT_BEGIN__" in body:
                body = body.split("__FOLIO_RESULT_BEGIN__", 1)[1].strip()
            rows = json.loads(body)
            return rows[0] if rows else {
                "id": case["id"],
                "label": case["label"],
                "reserve_len": len(unb64(case["reserve_b64"])),
                "error": "empty_stdout_result",
            }
        return {
            "id": case["id"],
            "label": case["label"],
            "reserve_len": len(unb64(case["reserve_b64"])),
            "error": f"worker_rc_{p.returncode}",
        }
    rows = json.loads(current_result.read_text())
    return rows[0] if rows else {
        "id": case["id"],
        "label": case["label"],
        "reserve_len": len(unb64(case["reserve_b64"])),
        "error": "empty_result",
    }


def run_worker(cases: list[dict]) -> list[dict]:
    (ROOT / "20_worker.stdout").write_text("")
    (ROOT / "20_worker.stderr").write_text("")
    results = []
    for case in cases:
        results.append(run_worker_case(case))
    (ROOT / "20_results.json").write_text(json.dumps(results, indent=2, sort_keys=True))
    return results


def classify(cases: list[dict], results: list[dict]) -> dict:
    by_id = {case["id"]: case for case in cases}
    baseline = None
    for result in results:
        if result.get("label") == "word-empty":
            baseline = result
            break
    if baseline is None:
        raise RuntimeError("missing baseline")
    base_name = unb64(baseline["name_b64"]).decode("utf-8", "replace")
    base_memo = unb64(baseline["memo_b64"]).decode("utf-8", "replace")
    changed = []
    active = []
    reserve_reflections = []
    errors = []
    for result in results:
        case = by_id.get(result.get("id"), {})
        reserve = unb64(case.get("reserve_b64", "")) if case else b""
        if "error" in result:
            errors.append(result)
            continue
        name = unb64(result["name_b64"]).decode("utf-8", "replace")
        memo = unb64(result["memo_b64"]).decode("utf-8", "replace")
        combined = name + "\n" + memo
        if name != base_name or memo != base_memo:
            changed.append(
                {
                    "id": result["id"],
                    "label": result["label"],
                    "reserve_len": result["reserve_len"],
                    "name": name[:400],
                    "memo": memo[:600],
                }
            )
        if re.search(r"<\s*(script|img|svg|meta|iframe|object|embed|link|form|style)\b", combined, re.I):
            active.append(
                {
                    "id": result["id"],
                    "label": result["label"],
                    "name": name[:400],
                    "memo": memo[:600],
                }
            )
        reserve_text = reserve.decode("utf-8", "ignore")
        if reserve_text and len(reserve_text) >= 4 and reserve_text[:32] in combined:
            reserve_reflections.append(
                {
                    "id": result["id"],
                    "label": result["label"],
                    "reserve_prefix": reserve_text[:80],
                    "name": name[:300],
                    "memo": memo[:300],
                }
            )
    return {
        "total_cases": len(cases),
        "total_results": len(results),
        "baseline": {"name": base_name, "memo": base_memo},
        "changed_count": len(changed),
        "active_count": len(active),
        "reserve_reflection_count": len(reserve_reflections),
        "error_count": len(errors),
        "changed": changed[:80],
        "active": active[:80],
        "reserve_reflections": reserve_reflections[:80],
        "errors": errors[:80],
    }


def main() -> int:
    cases = build_cases()
    (ROOT / "20_cases.json").write_text(json.dumps(cases, indent=2, sort_keys=True))
    results = run_worker(cases)
    report = classify(cases, results)
    (ROOT / "20_reserve_semantic_fuzzer.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = [
        "# reserve semantic fuzzer",
        f"total_cases={report['total_cases']}",
        f"changed_count={report['changed_count']}",
        f"active_count={report['active_count']}",
        f"reserve_reflection_count={report['reserve_reflection_count']}",
        f"error_count={report['error_count']}",
    ]
    for row in report["changed"][:20]:
        lines.append(f"changed {row['id']} {row['label']} reserve_len={row['reserve_len']}")
    for row in report["active"][:20]:
        lines.append(f"active {row['id']} {row['label']}")
    (ROOT / "20_reserve_semantic_fuzzer.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
