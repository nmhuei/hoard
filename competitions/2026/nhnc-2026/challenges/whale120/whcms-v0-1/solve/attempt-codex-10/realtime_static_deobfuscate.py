#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import urllib.parse
import zipfile
from pathlib import Path


CHAL = Path(__file__).resolve().parents[2]
OUT = CHAL / "solve/attempt-codex-10/realtime_static_deobfuscate"


def js_unescape(s: str) -> str:
    return bytes(s, "utf-8").decode("unicode_escape")


def extract_array(src: str) -> list[str]:
    m = re.search(r"function\s+a0_0x224a\(\)\{const\s+_0x[0-9a-f]+=\[(.*?)\];a0_0x224a=", src, re.S)
    if not m:
        raise RuntimeError("string array not found")
    body = m.group(1)
    vals = []
    for q, val in re.findall(r"(['\"])((?:\\.|(?!\1).)*?)\1", body):
        vals.append(js_unescape(val))
    if len(vals) < 50:
        raise RuntimeError(f"too few array values: {len(vals)}")
    return vals


def atob_uri_decode(blob: str) -> str:
    alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789+/="
    out = []
    bc = 0
    bs = 0
    idx = 0
    ch = blob[idx] if idx < len(blob) else ""
    idx += 1
    while ch:
        code = alphabet.find(ch)
        if code != -1:
            if bc % 4:
                bs = bs * 64 + code
            else:
                bs = code
            if bc % 4:
                out.append(chr(255 & (bs >> ((-2 * bc) & 6))))
            bc += 1
        ch = blob[idx] if idx < len(blob) else ""
        idx += 1
    percent = "".join(f"%{ord(c):02x}" for c in out)
    return urllib.parse.unquote(percent, encoding="utf-8", errors="strict")


def rc4_decode(blob: str, key: str) -> str:
    data = atob_uri_decode(blob)
    s = list(range(256))
    j = 0
    for i in range(256):
        j = (j + s[i] + ord(key[i % len(key)])) % 256
        s[i], s[j] = s[j], s[i]
    i = j = 0
    out = []
    for ch in data:
        i = (i + 1) % 256
        j = (j + s[i]) % 256
        s[i], s[j] = s[j], s[i]
        out.append(chr(ord(ch) ^ s[(s[i] + s[j]) % 256]))
    return "".join(out)


def js_parse_int(s: str) -> int:
    m = re.match(r"^[\s]*([+-]?\d+)", s)
    if not m:
        raise ValueError(f"parseInt NaN for {s!r}")
    return int(m.group(1), 10)


ROT_CALLS = [
    (0x11A, "[NPM", 1, 1),
    (0x10B, "IFnh", 1, 2),
    (0x0C0, "Q)ub", -1, 3),
    (0x0FA, "*]vM", -1, 4),
    (0x14E, "@yo!", -1, 5),
    (0x18D, "@yo!", -1, 6),
    (0x0E9, "HPg5", 1, 7),
    (0x0B8, "kbFl", 1, 8),
    (0x138, "c*Uk", -1, 9),
    (0x182, "FRnG", -1, 10),
]


def decoder(arr: list[str], index: int, key: str) -> str:
    return rc4_decode(arr[index - 0x71], key)


def rotation_score(arr: list[str]) -> int:
    vals = []
    for index, key, sign, divisor in ROT_CALLS:
        vals.append(sign * js_parse_int(decoder(arr, index, key)) / divisor)
    # Original expression has two multiplicative groups:
    # c1 + c2 + c3*c4 + c5*c6 + c7*c8 + c9 + c10
    c = vals
    return round(c[0] + c[1] + c[2] * c[3] + c[4] * c[5] + c[6] * c[7] + c[8] + c[9])


def rotate_to_target(arr: list[str], target: int = 0xC7D65) -> tuple[list[str], int, list[dict]]:
    work = arr[:]
    trace = []
    best = []
    for n in range(len(work) * 3):
        try:
            score = rotation_score(work)
            item = {"rotation": n, "score": score, "diff": abs(score - target), "first": work[0]}
            trace.append(item)
            best.append(item)
            if score == target:
                return work, n, trace[-20:]
        except Exception as exc:
            trace.append({"rotation": n, "error": repr(exc), "first": work[0]})
        work.append(work.pop(0))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "rotation_failure_trace.json").write_text(json.dumps({
        "target": target,
        "array_len": len(arr),
        "last_trace": trace[-100:],
        "best": sorted(best, key=lambda x: x["diff"])[:30],
    }, indent=2) + "\n")
    raise RuntimeError("rotation target not reached")


def observed_keys(src: str) -> list[str]:
    keys = set()
    for q, val in re.findall(r"(['\"])((?:\\.|(?!\1).)*?)\1", src):
        v = js_unescape(val)
        # The RC4 keys in this asset are short punctuation-heavy literals passed
        # to wrappers/decoder. Keep the net wide, then brute all table entries.
        if 1 <= len(v) <= 5 and any(not c.isalnum() for c in v):
            keys.add(v)
    return sorted(keys)


def printable_score(s: str) -> float:
    if not s:
        return 0.0
    good = sum((32 <= ord(c) <= 126) or c in "\r\n\t" for c in s)
    return good / len(s)


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(CHAL / "handout/dist.zip") as zf:
        src = zf.read("dist/public/assets/realtime.js").decode()
    (OUT / "realtime.js").write_text(src)
    initial = extract_array(src)
    rotated, rotation, rotation_trace = rotate_to_target(initial)
    keys = observed_keys(src)
    candidates = []
    for key in keys:
        for offset, blob in enumerate(rotated):
            index = offset + 0x71
            try:
                val = decoder(rotated, index, key)
            except Exception:
                continue
            score = printable_score(val)
            if score >= 0.85 and any(ch.isalpha() for ch in val):
                candidates.append({"index": index, "offset": offset, "key": key, "value": val, "score": score})
    # De-duplicate by plaintext while preserving useful key/index provenance.
    seen = set()
    unique = []
    for row in sorted(candidates, key=lambda r: (r["value"], r["key"], r["index"])):
        token = row["value"]
        if token in seen:
            continue
        seen.add(token)
        unique.append(row)
    terms = ["flag", "NHNC", "read", "admin", "process", "debug", "token", "secret", "ws", "socket", "eval", "Function", "constructor", "fetch", "http", "file", "upload", "cmd", "shell", "data-", "querySelector", "WebSocket"]
    suspicious = [
        row for row in unique
        if any(term.lower() in row["value"].lower() for term in terms)
    ]
    report = {
        "array_len": len(initial),
        "rotation": rotation,
        "rotation_trace": rotation_trace,
        "keys": keys,
        "candidate_count": len(candidates),
        "unique_count": len(unique),
        "suspicious": suspicious,
        "unique": unique,
    }
    summary = {
        "array_len": len(initial),
        "rotation": rotation,
        "key_count": len(keys),
        "candidate_count": len(candidates),
        "unique_count": len(unique),
        "suspicious_values": [r["value"] for r in suspicious],
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (OUT / "decoded_unique.txt").write_text("\n".join(r["value"] for r in unique) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
