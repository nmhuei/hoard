#!/usr/bin/env python3
import argparse
import base64
import json
import re
import urllib.parse
from pathlib import Path


INTERESTING_RE = re.compile(
    r"(?i)(auth|token|admin|whale|member|process|message|sign|role|user|socket|ws|websocket|"
    r"upload|dashboard|sid|cookie|secret|key|error|open|close|send|type|status|connect|/)"
)


def rel(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


def js_unescape(s: str) -> str:
    return bytes(s, "utf-8").decode("unicode_escape")


def extract_string_literals(src: str) -> list[str]:
    return [js_unescape(m.group(1)) for m in re.finditer(r"'((?:\\.|[^'\\])*)'", src)]


def extract_obfuscator_array(src: str) -> list[str]:
    m = re.search(
        r"function\s+a0_0x224a\s*\(\)\s*\{.*?const\s+[_$A-Za-z0-9]+\s*=\s*\[(.*?)\]\s*;"
        r"\s*a0_0x224a\s*=\s*function",
        src,
        re.S,
    )
    if not m:
        raise RuntimeError("could not locate a0_0x224a string array")
    return extract_string_literals(m.group(1))


def js_atob_uri_decode(enc: str) -> str | None:
    alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789+/="
    if any(c not in alphabet for c in enc):
        return None
    try:
        out = bytearray()
        bc = 0
        bs = 0
        for ch in enc:
            idx = alphabet.find(ch)
            if idx < 0:
                continue
            if bc % 4:
                bs = bs * 64 + idx
            else:
                bs = idx
            bc += 1
            if (bc - 1) % 4:
                out.append(0xFF & (bs >> ((-2 * bc) & 6)))
        raw = bytes(out)
    except Exception:
        return None
    pct = "".join(f"%{b:02x}" for b in raw)
    try:
        return urllib.parse.unquote(pct, encoding="utf-8", errors="replace")
    except Exception:
        return raw.decode("latin1", "replace")


def rc4_crypt(text: str, key: str) -> str:
    s = list(range(256))
    j = 0
    if not key:
        return ""
    for i in range(256):
        j = (j + s[i] + ord(key[i % len(key)])) % 256
        s[i], s[j] = s[j], s[i]
    i = 0
    j = 0
    out = []
    for ch in text:
        i = (i + 1) % 256
        j = (j + s[i]) % 256
        s[i], s[j] = s[j], s[i]
        out.append(chr(ord(ch) ^ s[(s[i] + s[j]) % 256]))
    return "".join(out)


def printable_ratio(s: str) -> float:
    if not s:
        return 0.0
    good = sum(1 for c in s if c in "\r\n\t" or 32 <= ord(c) <= 126)
    return good / len(s)


def score_plain(s: str) -> int:
    if not s:
        return -999
    score = 0
    ratio = printable_ratio(s)
    score += int(ratio * 20)
    if re.search(r"[A-Za-z]", s):
        score += 5
    if INTERESTING_RE.search(s):
        score += 20
    if re.fullmatch(r"[A-Za-z0-9_./:#?=&%+ -]{1,100}", s):
        score += 10
    if len(s) <= 2:
        score -= 5
    if len(s) > 160:
        score -= 8
    if "\ufffd" in s:
        score -= 10
    return score


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--attempt", required=True)
    args = ap.parse_args()
    root = Path(args.root).resolve()
    attempt = (root / args.attempt).resolve()
    js_path = attempt / "visual_lsb_work" / "extract" / "dist" / "public" / "assets" / "realtime.js"
    if not js_path.exists():
        js_path = root / "solve" / "attempt-codex-01" / "visual_lsb_work" / "extract" / "dist" / "public" / "assets" / "realtime.js"
    outdir = attempt / "realtime_deobf"
    outdir.mkdir(parents=True, exist_ok=True)

    src = js_path.read_text("utf-8", "replace")
    enc_strings = extract_obfuscator_array(src)
    all_lits = extract_string_literals(src)
    enc_set = set(enc_strings)
    key_candidates = []
    for lit in all_lits:
        if lit in enc_set:
            continue
        if 1 <= len(lit) <= 12 and any(not c.isalnum() for c in lit) or 3 <= len(lit) <= 8:
            key_candidates.append(lit)
    key_candidates = sorted(set(key_candidates))

    raw_decoded = []
    by_plain = {}
    for idx, enc in enumerate(enc_strings):
        uri_text = js_atob_uri_decode(enc)
        if uri_text is None:
            continue
        for key in key_candidates:
            plain = rc4_crypt(uri_text, key)
            ratio = printable_ratio(plain)
            if ratio < 0.88:
                continue
            sc = score_plain(plain)
            if sc < 24:
                continue
            item = {
                "array_index": idx,
                "call_number_hex": hex(idx + 0x71),
                "key": key,
                "score": sc,
                "plain": plain,
            }
            raw_decoded.append(item)
            old = by_plain.get(plain)
            if old is None or sc > old["score"]:
                by_plain[plain] = item

    unique = sorted(by_plain.values(), key=lambda x: (-x["score"], x["plain"]))
    interesting = [x for x in unique if INTERESTING_RE.search(x["plain"])]

    (outdir / "all_decodes.json").write_text(json.dumps(unique, indent=2, sort_keys=True))
    (outdir / "interesting_decodes.json").write_text(json.dumps(interesting, indent=2, sort_keys=True))
    with open(outdir / "interesting_strings.txt", "w") as f:
        for x in interesting:
            f.write(f"{x['call_number_hex']} key={x['key']!r} score={x['score']:02d} {x['plain']!r}\n")
    with open(outdir / "all_strings.txt", "w") as f:
        for x in unique:
            f.write(f"{x['call_number_hex']} key={x['key']!r} score={x['score']:02d} {x['plain']!r}\n")

    print(f"[+] js: {rel(js_path, root)}")
    print(f"[+] encrypted strings: {len(enc_strings)}")
    print(f"[+] key candidates: {len(key_candidates)}")
    print(f"[+] printable unique decodes: {len(unique)}")
    print(f"[+] interesting decodes: {len(interesting)}")
    for x in interesting[:80]:
        print(f"    {x['call_number_hex']} key={x['key']!r} score={x['score']:02d} {x['plain']!r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
