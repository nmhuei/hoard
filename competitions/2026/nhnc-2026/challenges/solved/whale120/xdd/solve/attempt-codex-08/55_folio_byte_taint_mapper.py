#!/usr/bin/env python3
from __future__ import annotations

import base64
import json
import struct
import subprocess
import zipfile
from pathlib import Path


ROOT = Path("solve/attempt-codex-08")
WORK = ROOT / "work"
DIST = Path("handout/dist.zip")
SO_IN_ZIP = "dist/app/ext/folio/prebuilt/folio.so"
EXT = WORK / "55_folio_api_php81.so"
CASE = ROOT / "55_taint_case.php"
JSON_OUT = ROOT / "55_folio_byte_taint_mapper.json"
TEXT_OUT = ROOT / "55_folio_byte_taint_mapper.out"


def patch_ext() -> None:
    WORK.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(DIST) as zf:
        data = bytearray(zf.read(SO_IN_ZIP))
    data = data.replace(b"API20230831,NTS", b"API20210902,NTS")
    old = struct.pack("<I", 20230831)
    new = struct.pack("<I", 20210902)
    pos = data.find(old)
    if pos != -1:
        data[pos:pos + 4] = new
    EXT.write_bytes(data)


def b64(data: bytes) -> str:
    return base64.b64encode(data).decode()


def run_case(label: str, name: bytes, memo: bytes, reserve: bytes) -> dict:
    cmd = [
        "timeout",
        "4s",
        "php",
        "-d",
        f"extension=/work/{EXT}",
        "/work/" + str(CASE),
        b64(name),
        b64(memo),
        b64(reserve),
    ]
    p = subprocess.run(cmd, cwd="/work", stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    rec = {
        "label": label,
        "returncode": p.returncode,
        "stderr": p.stderr.decode("latin1", "replace")[:1000],
        "stdout_head": p.stdout.decode("latin1", "replace")[:1000],
        "input_lens": {"name": len(name), "memo": len(memo), "reserve": len(reserve)},
    }
    if p.stdout.strip():
        try:
            rec["parsed"] = json.loads(p.stdout.decode("utf-8", "replace"))
        except Exception as exc:
            rec["parse_error"] = repr(exc)
    return rec


def token_stream(prefix: bytes, count: int, width: int = 4) -> bytes:
    toks = []
    for i in range(count):
        toks.append(prefix + f"{i:03d}".encode() + b"|")
    out = b"".join(toks)
    return out[:width * count]


def tokens_present(prefix: str, count: int, data: bytes) -> list[int]:
    hits = []
    for i in range(count):
        tok = (prefix + f"{i:03d}|").encode()
        if tok in data:
            hits.append(i)
    return hits


def decode_field(parsed: dict, field: str) -> bytes:
    node = parsed.get(field) or {}
    b = node.get("b64")
    if not b:
        return b""
    try:
        return base64.b64decode(b)
    except Exception:
        return b""


def analyze_case(rec: dict) -> dict:
    parsed = rec.get("parsed") or {}
    out = {"label": rec["label"], "returncode": rec["returncode"], "ok": parsed.get("ok", False)}
    for field in ["name", "memo", "reserve"]:
        data = decode_field(parsed, field)
        out[field + "_len"] = len(data)
        out[field + "_name_tokens"] = tokens_present("N", 110, data)
        out[field + "_memo_tokens"] = tokens_present("M", 180, data)
        out[field + "_reserve_tokens"] = tokens_present("R", 80, data)
        out[field + "_danger_markers"] = [m.decode() for m in [b"<script", b"NHNC{", b"nonce", b"PRIVATE"] if m in data]
    return out


def main() -> int:
    patch_ext()
    cases: list[tuple[str, bytes, bytes, bytes]] = []
    cases.append(("short-token-flow", token_stream(b"N", 40), token_stream(b"M", 50), token_stream(b"R", 40).ljust(255, b" ")))
    cases.append(("quote-name-token-flow", (b"'" * 64) + token_stream(b"N", 60), token_stream(b"M", 40), token_stream(b"R", 40).ljust(255, b" ")))
    cases.append(("max-name-token-flow", (token_stream(b"N", 110) + b"'" * 80)[:520], token_stream(b"M", 50), token_stream(b"R", 40).ljust(255, b" ")))
    cases.append(("max-memo-token-flow", b"plain-name", (token_stream(b"M", 180) + b"'" * 120)[:1200], token_stream(b"R", 40).ljust(255, b" ")))
    cases.append(("raw-carry-known-overread", b"''''" + struct.pack("<H", 0x1800), b"", (b"<codex55>" + token_stream(b"R", 60)).ljust(255, b" ")))
    cases.append(("same-bin-overread-tokens", (b"'" * 280)[:280], token_stream(b"M", 60)[:320], token_stream(b"R", 60).ljust(255, b" ")))
    cases.append(("reserve-heavy", token_stream(b"N", 24), token_stream(b"M", 24), (token_stream(b"R", 80) + b"Z" * 64)[:255]))
    results = [run_case(*case) for case in cases]
    analysis = [analyze_case(r) for r in results]
    summary = {
        "extension": str(EXT),
        "case_count": len(results),
        "crash_labels": [r["label"] for r in results if r["returncode"] != 0],
        "analysis": analysis,
        "results": results,
    }
    JSON_OUT.write_text(json.dumps(summary, indent=2, sort_keys=True))
    lines = ["# folio byte taint mapper", f"extension={EXT}", f"case_count={len(results)}"]
    for row in analysis:
        lines.append(
            f"{row['label']}: rc={row['returncode']} ok={row['ok']} "
            f"name_len={row['name_len']} memo_len={row['memo_len']} reserve_len={row['reserve_len']}"
        )
        lines.append(
            "  name_tokens_out="
            + json.dumps({k: row[k] for k in row if k.endswith("_name_tokens") and row[k]})
        )
        lines.append(
            "  memo_tokens_out="
            + json.dumps({k: row[k] for k in row if k.endswith("_memo_tokens") and row[k]})
        )
        lines.append(
            "  reserve_tokens_out="
            + json.dumps({k: row[k] for k in row if k.endswith("_reserve_tokens") and row[k]})
        )
    TEXT_OUT.write_text("\n".join(lines) + "\n")
    print(TEXT_OUT.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
