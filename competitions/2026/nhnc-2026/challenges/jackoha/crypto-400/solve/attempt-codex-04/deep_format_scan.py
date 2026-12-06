#!/usr/bin/env python3
import json
import re
import shutil
import subprocess
import zlib
from pathlib import Path


HERE = Path(__file__).resolve().parent
CAND = HERE / "candidates"
OUT = HERE / "deep_scan"
REPORT = HERE / "deep_format_scan_report.txt"


MAGICS = {
    "der30_82": b"\x30\x82",
    "der30_81": b"\x30\x81",
    "gzip": b"\x1f\x8b",
    "zlib_789c": b"\x78\x9c",
    "zlib_7801": b"\x78\x01",
    "zlib_78da": b"\x78\xda",
    "png": b"\x89PNG\r\n\x1a\n",
    "zip": b"PK\x03\x04",
    "pem": b"-----BEGIN",
}


def run(args, timeout=10):
    try:
        p = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout, check=False)
    except Exception as exc:
        return 999, f"ERROR: {exc}"
    return p.returncode, p.stdout.decode("utf-8", "replace")


def printable(blob, limit=240):
    return "".join(chr(b) if 32 <= b <= 126 else "." for b in blob[:limit])


def ratio(blob):
    if not blob:
        return 0.0
    return sum((32 <= b <= 126) or b in (9, 10, 13) for b in blob) / len(blob)


def der_length_at(blob, off):
    if off >= len(blob) or blob[off] != 0x30 or off + 2 > len(blob):
        return None
    first = blob[off + 1]
    if first < 0x80:
        hdr = 2
        length = first
    else:
        n = first & 0x7f
        if n == 0 or n > 4 or off + 2 + n > len(blob):
            return None
        hdr = 2 + n
        length = int.from_bytes(blob[off + 2:off + 2 + n], "big")
    total = hdr + length
    if total <= 0 or off + total > len(blob):
        return None
    return hdr, length, total


def try_der(name, blob, off, total):
    safe = re.sub(r"[^A-Za-z0-9_.-]", "_", name)
    path = OUT / f"{safe}.off{off}.der"
    path.write_bytes(blob[off:off + total])
    rc1, asn1 = run(["openssl", "asn1parse", "-inform", "DER", "-in", str(path)], timeout=8)
    if rc1 == 0:
        rc2, x509 = run(["openssl", "x509", "-inform", "DER", "-in", str(path), "-noout", "-text"], timeout=8)
    else:
        rc2, x509 = 999, "skipped: ASN.1 parse failed"
    rc3, fdesc = run(["file", "-b", str(path)], timeout=5) if shutil.which("file") else (999, "file unavailable")
    return {
        "carve": str(path.relative_to(HERE)),
        "off": off,
        "total": total,
        "file": fdesc.strip(),
        "asn1_rc": rc1,
        "asn1_head": asn1[:1000].strip(),
        "x509_rc": rc2,
        "x509_head": x509[:1000].strip(),
    }


def try_compressed(name, blob, off, kind):
    payload = blob[off:]
    attempts = []
    for label, wbits in [("zlib", 15), ("gzip", 31), ("raw", -15)]:
        if kind == "gzip" and label not in ("gzip",):
            continue
        if kind.startswith("zlib") and label == "gzip":
            continue
        try:
            dec = zlib.decompress(payload, wbits)
        except Exception:
            continue
        safe = re.sub(r"[^A-Za-z0-9_.-]", "_", name)
        path = OUT / f"{safe}.off{off}.{label}.decompressed"
        path.write_bytes(dec)
        fdesc = run(["file", "-b", str(path)], timeout=5)[1].strip() if shutil.which("file") else "file unavailable"
        attempts.append({
            "path": str(path.relative_to(HERE)),
            "off": off,
            "label": label,
            "len": len(dec),
            "printable": round(ratio(dec), 4),
            "file": fdesc,
            "preview": printable(dec),
            "flag_hits": [m.group(0).decode("latin1", "replace") for m in re.finditer(rb"(?i)nhnc\{[^}]{0,220}\}", dec)],
        })
    return attempts


def main():
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*"):
        if old.is_file():
            old.unlink()
    report = []
    positives = []
    candidate_paths = sorted(p for p in CAND.glob("*.bin") if ".decompressed." not in p.name)
    report.append(f"candidate_files: {len(candidate_paths)}")
    report.append(f"binwalk: {shutil.which('binwalk') or 'unavailable'}")

    for path in candidate_paths:
        blob = path.read_bytes()
        name = path.name[:-4]
        if re.search(rb"(?i)(nhnc\{|-----BEGIN|chal2|chal3|certificate|flag)", blob):
            positives.append({"name": name, "kind": "literal-string", "preview": printable(blob, 600)})

        der_offsets = set()
        for magic in (b"\x30\x81", b"\x30\x82", b"\x30\x83", b"\x30\x84"):
            start = 0
            while True:
                off = blob.find(magic, start)
                if off < 0:
                    break
                der_offsets.add(off)
                start = off + 1
        if blob.startswith(b"\x30"):
            der_offsets.add(0)

        for off in sorted(der_offsets):
            der = der_length_at(blob, off)
            if not der:
                continue
            hdr, length, total = der
            # Filter out trivial one-byte SEQUENCE false positives.
            if total < 64:
                continue
            res = try_der(name, blob, off, total)
            if res["asn1_rc"] == 0 or res["x509_rc"] == 0 or off == 0:
                positives.append({"name": name, "kind": "der", **res})

        for kind, magic in MAGICS.items():
            start = 0
            while True:
                off = blob.find(magic, start)
                if off < 0:
                    break
                if kind.startswith("zlib") or kind == "gzip":
                    for res in try_compressed(name, blob, off, kind):
                        if res["len"] >= 16 or res["flag_hits"] or res["printable"] > 0.8:
                            positives.append({"name": name, "kind": "decompress", "magic": kind, **res})
                elif kind in ("png", "zip", "pem"):
                    safe = re.sub(r"[^A-Za-z0-9_.-]", "_", name)
                    carve = OUT / f"{safe}.off{off}.{kind}"
                    carve.write_bytes(blob[off:])
                    fdesc = run(["file", "-b", str(carve)], timeout=5)[1].strip() if shutil.which("file") else "file unavailable"
                    positives.append({"name": name, "kind": kind, "off": off, "carve": str(carve.relative_to(HERE)), "file": fdesc, "preview": printable(blob[off:off + 500])})
                start = off + 1

    if shutil.which("binwalk"):
        # Binwalk only the compact candidate set; output is saved, not parsed as authority.
        sample = candidate_paths[:200]
        lines = []
        for path in sample:
            rc, out = run(["binwalk", str(path)], timeout=8)
            hits = [ln for ln in out.splitlines() if re.search(r"certificate|gzip|zlib|png|zip|DER|ASN|PEM|OpenPGP", ln, re.I)]
            if hits:
                lines.append(path.name + "\n" + "\n".join(hits))
        (OUT / "binwalk_hits.txt").write_text("\n\n".join(lines) + ("\n" if lines else ""))

    report.append(f"positive_records: {len(positives)}")
    for pos in positives:
        report.append(json.dumps(pos, ensure_ascii=False))
    REPORT.write_text("\n".join(report) + "\n")
    print(REPORT)
    print(f"positive_records={len(positives)}")
    for pos in positives[:40]:
        print(json.dumps(pos, ensure_ascii=False)[:1200])


if __name__ == "__main__":
    raise SystemExit(main())
