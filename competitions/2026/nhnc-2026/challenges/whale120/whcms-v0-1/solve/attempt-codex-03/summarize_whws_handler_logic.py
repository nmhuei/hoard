#!/usr/bin/env python3
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
STATIC = ROOT / "whws_inner_static"
HANDLER = STATIC / "handler_dump.txt"
STRINGS = STATIC / "strings-tx.txt"
OUT = STATIC / "handler_logic_summary.json"
OUT_MD = STATIC / "handler_logic_summary.md"


def load(path: Path) -> str:
    return path.read_text(errors="replace")


def lines_around(text: str, needle: str, radius: int = 10):
    lines = text.splitlines()
    hits = []
    for i, line in enumerate(lines):
        if needle in line:
            lo = max(0, i - radius)
            hi = min(len(lines), i + radius + 1)
            hits.append(
                {
                    "line": i + 1,
                    "needle": needle,
                    "context": lines[lo:hi],
                }
            )
    return hits


def addr_lines(text: str, lo: int, hi: int):
    out = []
    pat = re.compile(r"0x([0-9a-fA-F]{8})")
    for line in text.splitlines():
        m = pat.search(line)
        if not m:
            continue
        addr = int(m.group(1), 16)
        if lo <= addr <= hi:
            out.append(line)
    return out


def string_hits(strings_text: str, terms):
    rows = []
    for line in strings_text.splitlines():
        lower = line.lower()
        if any(term.lower() in lower for term in terms):
            rows.append(line)
    return rows


def contains_any_write_primitive(process_text: str):
    suspicious = [
        "fwrite",
        "sym.imp.write",
        "open64",
        "O_WRONLY",
        "O_CREAT",
        "O_WRONLY",
        "creat",
        "rename",
        "unlink",
        "symlink",
        "link(",
    ]
    return {term: (term in process_text) for term in suspicious}


def main():
    handler = load(HANDLER)
    strings = load(STRINGS)

    snippets = {
        "dispatch_type_field": lines_around(handler, 'str.type', 8),
        "auth_ok": lines_around(handler, '"{"type":"auth","ok":true}"', 8),
        "auth_false": lines_around(handler, '"{"type":"auth","ok":false}"', 8),
        "auth_required": lines_around(handler, '"{"type":"error","message":"auth required"}"', 8),
        "not_allowed": lines_around(handler, '"{"type":"error","message":"not allowed"}"', 8),
        "process_field_name": lines_around(handler, '"name"', 12),
        "process_path_format": lines_around(handler, '"%s/%s/%s-%s/%u"', 14),
        "process_false": lines_around(handler, '"{"type":"process","ok":false}"', 12),
        "whale_gate": lines_around(handler, '"whale"', 14),
        "chdir_setenv": lines_around(handler, "sym.imp.chdir", 14),
        "walk_lstat": lines_around(handler, "sym.imp.lstat", 14),
        "walk_directory": lines_around(handler, "sym.imp.opendir", 16),
        "suffix_jpg": lines_around(handler, '".jpg"', 10),
        "suffix_png": lines_around(handler, '".png"', 10),
        "ffmpeg_system": lines_around(handler, "ffmpeg -y -loglevel error", 18),
        "process_success": lines_around(handler, '"{"type":"process","ok":true', 14),
    }

    # The process branch lives approximately in these ranges from r2 output:
    # JSON "name" extraction/path creation/auth gate 0x4f7b-0x52ff,
    # filesystem walk and ffmpeg 0x5300-0x55d0.
    process_region_lines = addr_lines(handler, 0x4F7B, 0x55D0)
    process_region = "\n".join(process_region_lines)

    protocol_terms = [
        '"type"',
        '"auth"',
        '"message"',
        '"process"',
        '"upload"',
        '"file"',
        '"filename"',
        '"data"',
        '"content"',
        "ffmpeg",
        "/app/uploads",
        ".png",
        ".jpg",
        "whale",
        "admin",
    ]
    protocol_strings = string_hits(strings, protocol_terms)

    operation_counts = {
        "mkdir_in_process_region": process_region.count("sym.imp.mkdir"),
        "lstat_in_process_region": process_region.count("sym.imp.lstat"),
        "opendir_in_process_region": process_region.count("sym.imp.opendir"),
        "readdir_in_process_region": process_region.count("sym.imp.readdir"),
        "closedir_in_process_region": process_region.count("sym.imp.closedir"),
        "system_in_process_region": process_region.count("sym.imp.system"),
        "fopen_in_process_region": process_region.count("sym.imp.fopen"),
        "fwrite_in_process_region": process_region.count("sym.imp.fwrite"),
        "write_in_process_region": process_region.count("sym.imp.write"),
        "read_in_process_region": process_region.count("sym.imp.read"),
    }
    write_primitives = contains_any_write_primitive(process_region)

    derived = {
        "websocket_message_types_seen": [
            "auth",
            "message",
            "process",
            "unknown type",
        ],
        "process_requires_authenticated_connection": bool(snippets["not_allowed"]),
        "process_json_field": "name",
        "process_constructs_path_format": "/app/uploads/<username>/<role-or-user?>-<name>/<random>",
        "process_has_whale_username_gate": bool(snippets["whale_gate"]),
        "process_chdirs_before_scanning": bool(snippets["chdir_setenv"]),
        "process_scans_existing_entries": all(
            operation_counts[k] > 0
            for k in [
                "lstat_in_process_region",
                "opendir_in_process_region",
                "readdir_in_process_region",
            ]
        ),
        "process_runs_unquoted_ffmpeg": operation_counts["system_in_process_region"] > 0
        and bool(snippets["ffmpeg_system"]),
        "process_region_has_content_write_path": any(write_primitives.values()),
        "process_region_open_read_is_randomness_only": "str._dev_urandom" in process_region
        and operation_counts["fwrite_in_process_region"] == 0
        and operation_counts["write_in_process_region"] == 0,
        "upload_protocol_literals_seen": [
            row for row in protocol_strings if any(term in row.lower() for term in ["upload", "filename", "data", "content"])
        ],
    }

    report = {
        "inputs": {
            "handler_dump": str(HANDLER),
            "strings_tx": str(STRINGS),
        },
        "operation_counts": operation_counts,
        "write_primitive_search": write_primitives,
        "derived": derived,
        "protocol_strings": protocol_strings,
        "snippets": snippets,
    }
    OUT.write_text(json.dumps(report, indent=2))

    md = []
    md.append("# whws handler logic summary")
    md.append("")
    md.append("## Derived")
    for key, value in derived.items():
        md.append(f"- `{key}`: `{value}`")
    md.append("")
    md.append("## Operation counts in process region")
    for key, value in operation_counts.items():
        md.append(f"- `{key}`: `{value}`")
    md.append("")
    md.append("## Write primitive search in process region")
    for key, value in write_primitives.items():
        md.append(f"- `{key}`: `{value}`")
    md.append("")
    md.append("## Protocol strings")
    for row in protocol_strings:
        md.append(f"- `{row}`")
    OUT_MD.write_text("\n".join(md) + "\n")

    print(json.dumps({"out": str(OUT), "out_md": str(OUT_MD), "derived": derived, "operation_counts": operation_counts}, indent=2))


if __name__ == "__main__":
    main()
