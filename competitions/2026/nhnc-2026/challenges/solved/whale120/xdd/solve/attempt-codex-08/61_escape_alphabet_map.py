#!/usr/bin/env python3
from __future__ import annotations

import base64
import json
import subprocess
from pathlib import Path


ROOT = Path("/work/solve/attempt-codex-08") if Path("/work").exists() else Path(__file__).resolve().parent
CHAL_ROOT = Path("/work") if Path("/work").exists() else ROOT.parents[2]
EXT = ROOT / "work" / "55_folio_api_php81.so"
CASE = ROOT / "55_taint_case.php"
JSON_OUT = ROOT / "61_escape_alphabet_map.json"
TEXT_OUT = ROOT / "61_escape_alphabet_map.out"


def b64(data: bytes) -> str:
    return base64.b64encode(data).decode()


def run_name(data: bytes) -> dict:
    cmd = [
        "php",
        "-d",
        f"extension={EXT}",
        str(CASE),
        b64(data),
        b64(b""),
        b64(b"R".ljust(255, b" ")),
    ]
    p = subprocess.run(cmd, cwd=str(CHAL_ROOT), stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=4)
    rec = {"returncode": p.returncode, "stderr": p.stderr.decode("latin1", "replace")[:300]}
    if p.returncode != 0:
        return rec
    try:
        parsed = json.loads(p.stdout.decode("utf-8", "replace"))
        node = parsed["name"]
        out = base64.b64decode(node["b64"])
        rec.update({"len": len(out), "hex": out.hex(), "text": out.decode("latin1", "replace")})
    except Exception as exc:
        rec["parse_error"] = repr(exc)
        rec["stdout_head"] = p.stdout.decode("latin1", "replace")[:300]
    return rec


def main() -> int:
    rows = []
    for b in range(256):
        rec = run_name(bytes([b]))
        rec["byte"] = b
        rows.append(rec)
    expanding = [r for r in rows if r.get("len", 0) != 1]
    max_len = max((r.get("len", 0) for r in rows), default=0)
    max_rows = [r for r in rows if r.get("len") == max_len]
    summary = {
        "byte_count": len(rows),
        "crashes": [r for r in rows if r["returncode"] != 0],
        "expanding": expanding,
        "max_len": max_len,
        "max_rows": max_rows,
        "rows": rows,
    }
    JSON_OUT.write_text(json.dumps(summary, indent=2, sort_keys=True))
    lines = [
        "# escape alphabet map",
        f"byte_count={len(rows)} crash_count={len(summary['crashes'])}",
        f"max_len={max_len}",
        "expanding="
        + json.dumps(
            [
                {"byte": r["byte"], "char": chr(r["byte"]) if 32 <= r["byte"] <= 126 else ".", "len": r.get("len"), "text": r.get("text")}
                for r in expanding
            ],
            sort_keys=True,
        ),
    ]
    TEXT_OUT.write_text("\n".join(lines) + "\n")
    print(TEXT_OUT.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
