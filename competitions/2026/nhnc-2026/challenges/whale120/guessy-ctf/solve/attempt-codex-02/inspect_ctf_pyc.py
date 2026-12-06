#!/usr/bin/env python3
"""
Inspect the committed ctf-competition pyc without executing it.

Run inside sandbox/box. The script extracts printable strings and, if the
container Python can load the 3.12 marshal format, recursively disassembles code
objects and records constants/names.
"""

from __future__ import annotations

import dis
import json
import marshal
import re
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PYC = ROOT / "pyc_probe" / "ctf.cpython-312.pyc"
OUT = ROOT / "pyc_probe"
OUT.mkdir(exist_ok=True)


def printable_strings(data: bytes, min_len: int = 4) -> list[str]:
    out: list[str] = []
    cur = bytearray()
    for b in data:
        if 32 <= b <= 126 or b in (9,):
            cur.append(b)
        else:
            if len(cur) >= min_len:
                out.append(cur.decode("latin1"))
            cur.clear()
    if len(cur) >= min_len:
        out.append(cur.decode("latin1"))
    return out


def walk_code(code: types.CodeType, prefix: str = "") -> list[tuple[str, types.CodeType]]:
    rows = [(prefix or code.co_name, code)]
    for i, const in enumerate(code.co_consts):
        if isinstance(const, types.CodeType):
            rows.extend(walk_code(const, f"{prefix or code.co_name}.const{i}:{const.co_name}"))
    return rows


def main() -> int:
    data = PYC.read_bytes()
    strings = printable_strings(data)
    (OUT / "ctf_pyc_strings.txt").write_text("\n".join(strings) + "\n", encoding="utf-8")

    high_signal = [
        s
        for s in strings
        if re.search(r"NHNC|Guess|guess|flag|secret|birth|pass|ctf|discord|token|role|special", s, re.I)
    ]
    (OUT / "ctf_pyc_high_signal_strings.txt").write_text(
        "\n".join(high_signal) + "\n", encoding="utf-8"
    )

    report: dict[str, object] = {
        "pyc": str(PYC.relative_to(ROOT)),
        "size": len(data),
        "magic_hex": data[:4].hex(),
        "flags_or_timestamp_hex": data[4:16].hex(),
        "string_count": len(strings),
        "high_signal_strings": high_signal,
        "marshal_loaded": False,
        "marshal_error": None,
        "code_objects": [],
    }

    try:
        code = marshal.loads(data[16:])
        report["marshal_loaded"] = True
        dis_lines: list[str] = []
        for name, obj in walk_code(code):
            constants = [
                c
                for c in obj.co_consts
                if isinstance(c, (str, int, float, bytes, type(None), bool))
            ]
            report["code_objects"].append(
                {
                    "name": name,
                    "filename": obj.co_filename,
                    "firstlineno": obj.co_firstlineno,
                    "names": obj.co_names,
                    "varnames": obj.co_varnames,
                    "constants": [repr(c) for c in constants],
                }
            )
            dis_lines.append(f"\n### {name} {obj.co_filename}:{obj.co_firstlineno}\n")
            dis_lines.append(dis.Bytecode(obj).dis())
        (OUT / "ctf_pyc_disassembly.txt").write_text("\n".join(dis_lines), encoding="utf-8")
    except Exception as exc:  # noqa: BLE001 - record mismatch/failure
        report["marshal_error"] = repr(exc)

    (OUT / "ctf_pyc_report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
