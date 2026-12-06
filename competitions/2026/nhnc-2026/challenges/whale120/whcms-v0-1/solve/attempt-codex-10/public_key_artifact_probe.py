#!/usr/bin/env python3
import base64
import binascii
import hashlib
import json
import os
import re
import ssl
import struct
import urllib.error
import urllib.request
import zlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "public_key_artifact_probe"
OUT.mkdir(parents=True, exist_ok=True)

REMOTE_BASE = os.environ.get("WHCMS_BASE", "https://nhnc-whale.whale-tw.com").rstrip("/")
FLAG_RE = re.compile(rb"(NHNC\{[ -~]{4,200}\}|flag\{[ -~]{4,200}\})", re.IGNORECASE)
WORDS = [b"NHNC", b"flag", b"FLAG", b"readflag", b"signer", b"secret", b"private", b"/flag", b"whale120"]


def printable_runs(data: bytes, min_len=6):
    out = []
    start = None
    for i, b in enumerate(data + b"\x00"):
        ok = 32 <= b <= 126 or b in (9, 10, 13)
        if ok and start is None:
            start = i
        if not ok and start is not None:
            if i - start >= min_len:
                out.append({"off": start, "text": data[start:i].decode("latin1", "replace")[:240]})
            start = None
    return out


def hit_terms(data: bytes):
    low = data.lower()
    hits = []
    for w in WORDS:
        if w.lower() in low:
            hits.append(w.decode("ascii", "replace"))
    flags = [m.group(0).decode("latin1", "replace") for m in FLAG_RE.finditer(data)]
    return {"terms": sorted(set(hits)), "flags": flags[:20]}


def try_decompress(data: bytes):
    attempts = []
    methods = [
        ("zlib", lambda d: zlib.decompress(d)),
        ("gzip", lambda d: zlib.decompress(d, 16 + zlib.MAX_WBITS)),
        ("raw-deflate", lambda d: zlib.decompress(d, -zlib.MAX_WBITS)),
    ]
    for off in range(min(len(data), 1024)):
        for name, fn in methods:
            try:
                dec = fn(data[off:])
            except Exception:
                continue
            if len(dec) >= 16:
                h = hit_terms(dec)
                attempts.append(
                    {
                        "method": name,
                        "off": off,
                        "len": len(dec),
                        "sha256": hashlib.sha256(dec).hexdigest(),
                        "hits": h,
                        "printable": printable_runs(dec, 8)[:10],
                    }
                )
    return attempts[:50]


def lsb_decode(data: bytes, width: int, bit: int):
    bits = []
    for b in data:
        bits.append((b >> bit) & 1)
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        v = 0
        chunk = bits[i : i + 8]
        if width == 0:
            for x in chunk:
                v = (v << 1) | x
        else:
            for j, x in enumerate(chunk):
                v |= x << j
        out.append(v)
    return bytes(out)


def transform_hits(data: bytes):
    candidates = []
    # Single-byte XOR is cheap and catches common "not part of the key format" payload tricks.
    for k in range(256):
        dec = bytes(b ^ k for b in data)
        h = hit_terms(dec)
        if h["flags"] or h["terms"]:
            candidates.append(
                {
                    "label": f"xor_{k:#04x}",
                    "hits": h,
                    "printable_ratio": sum(32 <= c <= 126 or c in (9, 10, 13) for c in dec) / max(1, len(dec)),
                    "runs": printable_runs(dec, 10)[:8],
                }
            )
    for bit in range(8):
        for order in (0, 1):
            dec = lsb_decode(data, order, bit)
            h = hit_terms(dec)
            ratio = sum(32 <= c <= 126 or c in (9, 10, 13) for c in dec) / max(1, len(dec))
            if h["flags"] or h["terms"] or ratio > 0.72:
                candidates.append(
                    {
                        "label": f"bit{bit}_{'msb' if order == 0 else 'lsb'}",
                        "hits": h,
                        "printable_ratio": ratio,
                        "runs": printable_runs(dec, 10)[:8],
                    }
                )
    return sorted(candidates, key=lambda x: (len(x["hits"]["flags"]), len(x["hits"]["terms"]), x["printable_ratio"]), reverse=True)[:80]


def parse_header(data: bytes):
    info = {"len": len(data), "sha256": hashlib.sha256(data).hexdigest(), "magic": data[:16].hex()}
    if data.startswith(b"WHUOV10"):
        info["magic_ascii"] = "WHUOV10"
        # Keep parsing deliberately conservative: record common endian scalar views near the header.
        info["u8_after_magic"] = list(data[7:32])
        scalars = []
        for off in range(7, min(64, len(data) - 4)):
            scalars.append({"off": off, "le32": struct.unpack_from("<I", data, off)[0], "be32": struct.unpack_from(">I", data, off)[0]})
        info["candidate_scalars"] = scalars[:24]
    return info


def analyze_blob(name: str, data: bytes):
    safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", name)
    (OUT / f"{safe}.bin").write_bytes(data)
    return {
        "name": name,
        "header": parse_header(data),
        "raw_hits": hit_terms(data),
        "printable": printable_runs(data, 8)[:20],
        "decompressions": try_decompress(data),
        "transform_hits": transform_hits(data),
    }


def fetch(url: str):
    ctx = ssl.create_default_context()
    req = urllib.request.Request(url, headers={"User-Agent": "codex-public-key-artifact-probe/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=15, context=ctx) as resp:
            body = resp.read(2_000_000)
            return {
                "ok": True,
                "status": resp.status,
                "headers": dict(resp.headers.items()),
                "body": body,
            }
    except urllib.error.HTTPError as e:
        return {"ok": False, "status": e.code, "headers": dict(e.headers.items()), "body": e.read(200000)}
    except Exception as e:
        return {"ok": False, "error": repr(e), "body": b""}


def main():
    blobs = []
    for p in sorted(ROOT.glob("solve/**/config/uov_public.bin")) + sorted(ROOT.glob("solve/**/uov_public.bin")):
        try:
            data = p.read_bytes()
        except Exception:
            continue
        blobs.append((str(p.relative_to(ROOT)), data))

    seen = set()
    unique_blobs = []
    for name, data in blobs:
        h = hashlib.sha256(data).hexdigest()
        if h in seen:
            continue
        seen.add(h)
        unique_blobs.append((name, data))

    report = {
        "approach": "Unauthenticated public-key artifact analysis, not UOV algebra: parse/scan local and live /public-key blobs for hidden payloads or format irregularity.",
        "remote_base": REMOTE_BASE,
        "local_public_key_count": len(blobs),
        "local_unique_public_key_count": len(unique_blobs),
        "local": [analyze_blob(f"local_{i}_{Path(name).parts[-3] if len(Path(name).parts) >= 3 else i}", data) for i, (name, data) in enumerate(unique_blobs[:20])],
        "remote": {},
    }

    for path in ["/public-key", "/", "/assets/realtime.js"]:
        r = fetch(REMOTE_BASE + path)
        entry = {k: v for k, v in r.items() if k != "body"}
        body = r.get("body", b"")
        entry["len"] = len(body)
        entry["sha256"] = hashlib.sha256(body).hexdigest() if body else None
        entry["hits"] = hit_terms(body)
        entry["printable_sample"] = printable_runs(body, 8)[:10]
        if path == "/public-key" and body:
            entry["analysis"] = analyze_blob("remote_public_key", body)
        (OUT / f"remote_{path.strip('/').replace('/', '_') or 'root'}.body").write_bytes(body)
        report["remote"][path] = entry

    # Compare remote key to known local generated shapes.
    remote_body = (OUT / "remote_public-key.body").read_bytes() if (OUT / "remote_public-key.body").exists() else b""
    if remote_body:
        rh = hashlib.sha256(remote_body).hexdigest()
        report["remote_public_key_hash_matches_local"] = [name for name, data in unique_blobs if hashlib.sha256(data).hexdigest() == rh]

    flag_like = []
    for section in [report["local"], report["remote"]]:
        encoded = json.dumps(section, ensure_ascii=False)
        flag_like.extend(re.findall(r"(?i)(?:NHNC|flag)\{[ -~]{4,200}\}", encoded))
    report["flag_like_strings_in_report"] = sorted(set(flag_like))

    conclusion = "No obvious hidden payload found in parsed/scanned public-key artifacts."
    if report["flag_like_strings_in_report"]:
        conclusion = "Flag-like string found in public-key artifact report; verify manually."
    report["conclusion"] = conclusion

    (OUT / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    summary = {
        "local_unique_public_key_count": report["local_unique_public_key_count"],
        "remote_statuses": {k: {"ok": v.get("ok"), "status": v.get("status"), "len": v.get("len"), "hits": v.get("hits")} for k, v in report["remote"].items()},
        "remote_public_key_hash_matches_local": report.get("remote_public_key_hash_matches_local", []),
        "flag_like_strings_in_report": report["flag_like_strings_in_report"],
        "conclusion": report["conclusion"],
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
