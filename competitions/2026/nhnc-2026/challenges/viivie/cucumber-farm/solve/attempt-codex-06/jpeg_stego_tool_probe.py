#!/usr/bin/env python3
import datetime as dt
import json
import os
import re
import shutil
import subprocess
from pathlib import Path


ATTEMPT_DIR = Path(__file__).resolve().parent
CHALLENGE_DIR = ATTEMPT_DIR.parents[1]
IMAGE = CHALLENGE_DIR / "handout" / "captured-live" / "Mutsumi.ico"
FLAG_RE = re.compile(r"NHNC\{[^}\s]{1,300}\}")


def stamp():
    return dt.datetime.utcnow().strftime("%Y%m%d-%H%M%S")


def run(cmd, outdir, label, timeout=20):
    record = {
        "label": label,
        "cmd": cmd,
        "tool_present": shutil.which(cmd[0]) is not None,
        "returncode": None,
        "stdout_file": "",
        "stderr_file": "",
        "flags": [],
    }
    if not record["tool_present"]:
        return record
    stdout_path = outdir / f"{label}.stdout.txt"
    stderr_path = outdir / f"{label}.stderr.txt"
    try:
        proc = subprocess.run(cmd, cwd=outdir, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout)
        record["returncode"] = proc.returncode
        stdout_path.write_bytes(proc.stdout)
        stderr_path.write_bytes(proc.stderr)
        record["stdout_file"] = stdout_path.name
        record["stderr_file"] = stderr_path.name
        text = proc.stdout.decode("utf-8", "replace") + "\n" + proc.stderr.decode("utf-8", "replace")
        record["flags"] = sorted(set(FLAG_RE.findall(text)))
    except subprocess.TimeoutExpired as exc:
        record["returncode"] = "timeout"
        stdout_path.write_bytes(exc.stdout or b"")
        stderr_path.write_bytes(exc.stderr or b"")
        record["stdout_file"] = stdout_path.name
        record["stderr_file"] = stderr_path.name
    return record


def parse_jpeg_segments(data):
    segments = []
    i = 0
    if not data.startswith(b"\xff\xd8"):
        return [{"error": "not jpeg soi"}]
    i = 2
    while i + 4 <= len(data):
        if data[i] != 0xFF:
            nxt = data.find(b"\xff", i)
            if nxt < 0:
                break
            i = nxt
            continue
        while i < len(data) and data[i] == 0xFF:
            i += 1
        if i >= len(data):
            break
        marker = data[i]
        i += 1
        if marker == 0xD9:
            segments.append({"marker": "EOI", "offset": i - 2, "trailing_len": len(data) - i})
            break
        if marker == 0xDA:
            scan_start = i - 2
            eoi = data.find(b"\xff\xd9", i)
            if eoi < 0:
                segments.append({"marker": "SOS", "offset": scan_start, "scan_to_eof": len(data) - scan_start})
                break
            segments.append({"marker": "SOS", "offset": scan_start, "scan_len": eoi + 2 - scan_start})
            i = eoi + 2
            segments.append({"marker": "EOI", "offset": eoi, "trailing_len": len(data) - i})
            break
        if i + 2 > len(data):
            break
        size = int.from_bytes(data[i:i + 2], "big")
        payload = data[i + 2:i + size]
        name = f"FF{marker:02X}"
        if 0xE0 <= marker <= 0xEF:
            name = f"APP{marker - 0xE0}"
        segments.append({
            "marker": name,
            "offset": i - 2,
            "declared_len": size,
            "payload_len": len(payload),
            "ascii_preview": re.sub(r"[^ -~]", ".", payload[:80].decode("latin-1", "replace")),
        })
        i += size
    return segments


def strings_scan(data):
    strings = []
    cur = bytearray()
    for b in data:
        if 32 <= b <= 126:
            cur.append(b)
        else:
            if len(cur) >= 4:
                strings.append(cur.decode("ascii", "replace"))
            cur.clear()
    if len(cur) >= 4:
        strings.append(cur.decode("ascii", "replace"))
    return strings


def main():
    outdir = ATTEMPT_DIR / "jpeg-stego-probe" / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    data = IMAGE.read_bytes()
    local_copy = outdir / "Mutsumi.ico"
    local_copy.write_bytes(data)
    passwords = [
        "",
        "itsneversun",
        "ItsNeverSun",
        "ITSNEVERSUN",
        "mutsumi",
        "Mutsumi",
        "wakaba",
        "Wakaba",
        "cucumber",
        "Mutsumi.ico",
    ]
    records = []
    records.append(run(["file", str(local_copy)], outdir, "file"))
    records.append(run(["exiftool", str(local_copy)], outdir, "exiftool"))
    records.append(run(["exiv2", "-pa", str(local_copy)], outdir, "exiv2"))
    records.append(run(["identify", "-verbose", str(local_copy)], outdir, "identify", timeout=30))
    records.append(run(["binwalk", str(local_copy)], outdir, "binwalk", timeout=30))
    for password in passwords:
        safe = password or "empty"
        extract_dir = outdir / f"steghide-{safe}"
        extract_dir.mkdir(exist_ok=True)
        records.append(run(["steghide", "info", "-sf", str(local_copy), "-p", password], extract_dir, f"steghide-info-{safe}", timeout=15))
        records.append(run(["steghide", "extract", "-sf", str(local_copy), "-p", password, "-xf", f"extracted-{safe}.bin", "-f"], extract_dir, f"steghide-extract-{safe}", timeout=15))
    for password in passwords:
        safe = password or "empty"
        records.append(run(["outguess", "-k", password, "-r", str(local_copy), f"outguess-{safe}.bin"], outdir, f"outguess-{safe}", timeout=20))

    extracted_flags = []
    extracted_files = []
    for path in outdir.rglob("*"):
        if path.is_file() and path.stat().st_size <= 2_000_000:
            text = path.read_bytes().decode("utf-8", "replace")
            flags = sorted(set(FLAG_RE.findall(text)))
            if flags:
                extracted_flags.extend(flags)
                extracted_files.append(path.relative_to(outdir).as_posix())
    strings = strings_scan(data)
    report = {
        "image": str(IMAGE),
        "size": len(data),
        "sha256": run(["sha256sum", str(local_copy)], outdir, "sha256sum").get("flags", []),
        "segments": parse_jpeg_segments(data),
        "interesting_strings": [s for s in strings if any(tok.lower() in s.lower() for tok in ["its", "sun", "NHNC", "flag", "mutsumi", "photoshop"])],
        "passwords": passwords,
        "records": records,
        "flags": sorted(set(extracted_flags)),
        "flag_files": sorted(set(extracted_files)),
    }
    (outdir / "summary.json").write_text(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps({
        "outdir": str(outdir),
        "tool_records": len(records),
        "flags": report["flags"],
        "flag_files": report["flag_files"],
        "segment_count": len(report["segments"]),
        "interesting_strings": report["interesting_strings"][:20],
    }, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if report["flags"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
