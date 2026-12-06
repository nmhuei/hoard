#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path
import re
import struct


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
SECTION_DIR = CHAL / "solve" / "attempt-codex-01" / "whws_static" / "out" / "sections"
OUT = ATTEMPT / "outer_debug_section_probe"
FILES = {
    "debug_str": SECTION_DIR / "76_debug_str.bin",
    "debug_line": SECTION_DIR / "77_debug_line.bin",
    "debug_abbrev": SECTION_DIR / "78_debug_abbrev.bin",
    "debug_info": SECTION_DIR / "79_debug_info.bin",
}


def c_strings(data: bytes, min_len: int = 4) -> list[dict]:
    rows = []
    for m in re.finditer(rb"[\x20-\x7e]{%d,}" % min_len, data):
        s = m.group(0).decode("ascii", "replace")
        rows.append({"off": m.start(), "len": len(m.group(0)), "s": s})
    return rows


def read_uleb(data: bytes, off: int) -> tuple[int, int]:
    result = 0
    shift = 0
    start = off
    while off < len(data):
        b = data[off]
        off += 1
        result |= (b & 0x7F) << shift
        if not (b & 0x80):
            return result, off
        shift += 7
        if shift > 63:
            break
    return -1, start


def parse_debug_line(data: bytes) -> dict:
    out: dict = {"len": len(data), "headers": []}
    off = 0
    for _ in range(8):
        if off + 10 > len(data):
            break
        unit_len = struct.unpack_from("<I", data, off)[0]
        if unit_len == 0 or unit_len > len(data) - off - 4:
            out["headers"].append({"off": off, "unit_len": unit_len, "error": "invalid_unit_length"})
            break
        version = struct.unpack_from("<H", data, off + 4)[0]
        header_len = struct.unpack_from("<I", data, off + 6)[0]
        header_start = off + 10
        program_start = header_start + header_len
        rec = {"off": off, "unit_len": unit_len, "version": version, "header_len": header_len}
        if program_start <= off + 4 + unit_len and header_start + 10 <= len(data):
            p = header_start
            rec["min_inst_len"] = data[p]
            rec["default_is_stmt"] = data[p + 1]
            rec["line_base"] = struct.unpack_from("b", data, p + 2)[0]
            rec["line_range"] = data[p + 3]
            rec["opcode_base"] = data[p + 4]
            p += 5 + max(0, rec["opcode_base"] - 1)
            dirs = []
            while p < program_start and data[p] != 0:
                q = data.find(b"\x00", p, program_start)
                if q < 0:
                    break
                dirs.append(data[p:q].decode("utf-8", "replace"))
                p = q + 1
            p += 1
            files = []
            while p < program_start and data[p] != 0:
                q = data.find(b"\x00", p, program_start)
                if q < 0:
                    break
                name = data[p:q].decode("utf-8", "replace")
                p = q + 1
                dir_idx, p = read_uleb(data, p)
                mtime, p = read_uleb(data, p)
                size, p = read_uleb(data, p)
                files.append({"name": name, "dir": dir_idx, "mtime": mtime, "size": size})
            rec["dirs"] = dirs[:50]
            rec["files"] = files[:80]
        out["headers"].append(rec)
        off += 4 + unit_len
    return out


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    report = {}
    for name, path in FILES.items():
        data = path.read_bytes()
        strings = c_strings(data)
        report[name] = {
            "path": str(path.relative_to(CHAL)),
            "size": len(data),
            "sha_prefix": data[:32].hex(),
            "strings": strings[:300],
            "interesting_strings": [
                row for row in strings
                if re.search(r"whcms|whws|flag|read|login|auth|process|admin|secret|/|\\.c$|\\.h$|\\.js$", row["s"], re.I)
            ][:200],
        }
    report["debug_line_parse"] = parse_debug_line(FILES["debug_line"].read_bytes())
    all_interesting = []
    for sec, rec in report.items():
        if isinstance(rec, dict):
            for row in rec.get("interesting_strings", []):
                all_interesting.append({"section": sec, **row})
    summary = {
        "section_dir": str(SECTION_DIR.relative_to(CHAL)),
        "sizes": {name: rec["size"] for name, rec in report.items() if isinstance(rec, dict) and "size" in rec},
        "interesting_count": len(all_interesting),
        "interesting_sample": all_interesting[:120],
        "debug_line_headers": report["debug_line_parse"]["headers"],
        "flag_hits": [row for row in all_interesting if "flag" in row["s"].lower()],
        "source_like": [row for row in all_interesting if re.search(r"\\.(c|h|js)$|/", row["s"])][:80],
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
