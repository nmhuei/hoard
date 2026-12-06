#!/usr/bin/env python3
from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SRC = ROOT.parent / "attempt-codex-01" / "build" / "php-src"
OUT = ROOT / "callback_target_scan.out"

FUNC_PTR = re.compile(r"\(\s*\*\s*(\w+)\s*\)\s*\(")
STRUCT = re.compile(r"(?:typedef\s+)?struct\s+(_?\w+)?\s*\{(?P<body>.*?)\}\s*(?P<name>\w+)?\s*;", re.S)


def rel(p: Path) -> str:
    try:
        return str(p.relative_to(SRC))
    except ValueError:
        return str(p)


def extract_structs() -> list[dict]:
    hits = []
    for path in SRC.rglob("*"):
        if path.suffix not in {".h", ".c"}:
            continue
        text = path.read_text(errors="replace")
        for m in STRUCT.finditer(text):
            body = m.group("body")
            ptrs = FUNC_PTR.findall(body)
            if not ptrs:
                continue
            name = m.group("name") or m.group(1) or "(anonymous)"
            fields = []
            for line in body.splitlines():
                if FUNC_PTR.search(line):
                    fields.append(line.strip())
            hits.append({"file": rel(path), "name": name, "fields": fields})
    return hits


def score(hit: dict) -> tuple[int, str]:
    f = hit["file"]
    n = hit["name"].lower()
    joined = " ".join(hit["fields"]).lower()
    s = 0
    why = []
    if "main/php_stream" in f or "ext/standard" in f:
        s += 4
        why.append("stream/md5_file path")
    if "filter" in n or "stream" in n or "bucket" in n:
        s += 3
        why.append("stream object")
    if any(x in joined for x in ["void *", "char *", "zend_string", "bucket", "buf"]):
        s += 2
        why.append("data-like argument")
    if any(x in joined for x in ["dtor", "close", "free", "write", "flush", "filter"]):
        s += 1
        why.append("called during request cleanup/filtering")
    if any(x in f for x in ["Zend/zend_alloc", "Zend/zend_hash", "Zend/zend_object"]):
        s -= 1
    return s, ", ".join(why)


def find_calls(symbol: str) -> list[str]:
    needle = symbol + "("
    out = []
    for path in SRC.rglob("*"):
        if path.suffix not in {".h", ".c"}:
            continue
        text = path.read_text(errors="replace")
        if needle not in text and ("->" + symbol) not in text:
            continue
        for i, line in enumerate(text.splitlines(), 1):
            if needle in line or ("->" + symbol) in line:
                out.append(f"{rel(path)}:{i}:{line.strip()}")
                if len(out) >= 40:
                    return out
    return out


def main() -> None:
    if not SRC.exists():
        raise SystemExit(f"missing source tree: {SRC}")
    hits = extract_structs()
    ranked = sorted(((score(h), h) for h in hits), key=lambda x: x[0][0], reverse=True)
    lines = [f"source={SRC}", f"function_pointer_structs={len(hits)}", ""]
    lines.append("== top callback/vtable-like targets ==")
    for (s, why), h in ranked[:60]:
        lines.append(f"[score={s}] {h['name']} @ {h['file']} :: {why}")
        for field in h["fields"]:
            lines.append(f"  {field}")
    lines.append("")
    lines.append("== stream call-site samples ==")
    for sym in ["close", "write", "flush", "filter", "dtor"]:
        lines.append(f"-- {sym} --")
        lines.extend("  " + x for x in find_calls(sym)[:20])
    OUT.write_text("\n".join(lines) + "\n")
    print(OUT)


if __name__ == "__main__":
    main()
