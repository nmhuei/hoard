#!/usr/bin/env python3
import json
import re
from pathlib import Path


ATT = Path("/work/solve/attempt-codex-06") if Path("/work").exists() else Path(__file__).resolve().parent
HELPERS = ATT / "static" / "helpers"
OUT = HELPERS / "helper_summary.json"
OUT_MD = HELPERS / "helper_summary.md"


KEYWORDS = [
    "call sym.imp.",
    "cmp ",
    "mov byte",
    "rep movs",
    "str.",
    "return",
    "ret",
]


def load(path):
    return path.read_text(errors="replace") if path.exists() else ""


def salient(text):
    rows = []
    for line in text.splitlines():
        clean = re.sub(r"\x1b\[[0-9;]*m", "", line)
        if any(k in clean for k in KEYWORDS):
            rows.append(clean)
    return rows


def main():
    result = {}
    for path in sorted(HELPERS.glob("0x*.txt")):
        text = load(path)
        result[path.stem] = {
            "path": str(path),
            "line_count": len(text.splitlines()),
            "salient": salient(text),
        }
    OUT.write_text(json.dumps(result, indent=2) + "\n")

    md = ["# whws helper summary", ""]
    names = {
        "0x2ff0": "hex nybble decoder",
        "0x30d0": "base64 character decoder",
        "0x34b0": "obfuscated literal compare by id",
        "0x3600": "string safety/nonempty check",
        "0x3710": "JSON field extractor, bounded",
        "0x3b80": "read_exact wrapper",
        "0x3c80": "token payload key/value extractor",
        "0x3e00": "suffix compare",
        "0x3ee0": "string compare wrapper",
        "0x3ff0": "websocket send text frame",
    }
    for key, rec in result.items():
        md.append(f"## {key} - {names.get(key, '')}")
        for line in rec["salient"][:160]:
            md.append(f"    {line}")
        md.append("")
    OUT_MD.write_text("\n".join(md))
    print(json.dumps({"helpers": sorted(result), "out": str(OUT)}, indent=2))


if __name__ == "__main__":
    main()
