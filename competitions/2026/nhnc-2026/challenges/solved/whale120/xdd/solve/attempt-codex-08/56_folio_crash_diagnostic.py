#!/usr/bin/env python3
from __future__ import annotations

import base64
import json
import os
import re
import shutil
import struct
import subprocess
import zipfile
from pathlib import Path


ROOT = Path("/work/solve/attempt-codex-08") if Path("/work").exists() else Path(__file__).resolve().parent
CHAL_ROOT = Path("/work") if Path("/work").exists() else ROOT.parents[2]
DIST = CHAL_ROOT / "handout" / "dist.zip"
SO_IN_ZIP = "dist/app/ext/folio/prebuilt/folio.so"
EXT = ROOT / "work" / "55_folio_api_php81.so"
CASE = ROOT / "55_taint_case.php"
JSON_OUT = ROOT / "56_folio_crash_diagnostic.json"
TEXT_OUT = ROOT / "56_folio_crash_diagnostic.out"
STRACE_LOG = ROOT / "56_strace_samebin.log"
GDB_LOG = ROOT / "56_gdb_samebin.log"


def b64(data: bytes) -> str:
    return base64.b64encode(data).decode()


def token_stream(prefix: bytes, count: int, width: int = 4) -> bytes:
    toks = [prefix + f"{i:03d}".encode() + b"|" for i in range(count)]
    return b"".join(toks)[: width * count]


def patch_ext_if_needed() -> None:
    EXT.parent.mkdir(parents=True, exist_ok=True)
    if EXT.exists():
        return
    with zipfile.ZipFile(DIST) as zf:
        data = bytearray(zf.read(SO_IN_ZIP))
    data = data.replace(b"API20230831,NTS", b"API20210902,NTS")
    old = struct.pack("<I", 20230831)
    new = struct.pack("<I", 20210902)
    pos = data.find(old)
    if pos != -1:
        data[pos : pos + 4] = new
    EXT.write_bytes(data)


def php_args(name: bytes, memo: bytes, reserve: bytes) -> list[str]:
    return [
        "php",
        "-d",
        f"extension={EXT}",
        str(CASE),
        b64(name),
        b64(memo),
        b64(reserve),
    ]


def run_cmd(cmd: list[str], timeout: int = 8) -> dict:
    try:
        p = subprocess.run(cmd, cwd=str(CHAL_ROOT), stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout)
        return {
            "returncode": p.returncode,
            "stdout": p.stdout.decode("latin1", "replace"),
            "stderr": p.stderr.decode("latin1", "replace"),
            "timed_out": False,
        }
    except subprocess.TimeoutExpired as exc:
        return {
            "returncode": 124,
            "stdout": (exc.stdout or b"").decode("latin1", "replace"),
            "stderr": (exc.stderr or b"").decode("latin1", "replace"),
            "timed_out": True,
        }


def parse_php_stdout(text: str) -> dict:
    if not text.strip():
        return {}
    try:
        return json.loads(text)
    except Exception as exc:
        return {"parse_error": repr(exc), "head": text[:400]}


def run_case(label: str, name_len: int, memo_len: int, reserve_len: int = 255) -> dict:
    name = b"'" * name_len
    memo = token_stream(b"M", 160)[:memo_len]
    reserve = token_stream(b"R", 160).ljust(reserve_len, b" ")[:reserve_len]
    rec = {
        "label": label,
        "input_lens": {"name": len(name), "memo": len(memo), "reserve": len(reserve)},
    }
    res = run_cmd(php_args(name, memo, reserve), timeout=6)
    rec.update({k: v for k, v in res.items() if k != "stdout"})
    rec["stdout_head"] = res["stdout"][:800]
    rec["parsed"] = parse_php_stdout(res["stdout"])
    return rec


def run_strace_exact(name: bytes, memo: bytes, reserve: bytes) -> dict:
    if not shutil.which("strace"):
        return {"available": False}
    if STRACE_LOG.exists():
        STRACE_LOG.unlink()
    cmd = ["strace", "-f", "-s", "160", "-o", str(STRACE_LOG)] + php_args(name, memo, reserve)
    res = run_cmd(cmd, timeout=8)
    tail = ""
    if STRACE_LOG.exists():
        data = STRACE_LOG.read_text("latin1", "replace")
        tail = data[-4000:]
    return {
        "available": True,
        "returncode": res["returncode"],
        "timed_out": res["timed_out"],
        "stderr_head": res["stderr"][:800],
        "stdout_head": res["stdout"][:800],
        "log_path": str(STRACE_LOG),
        "log_tail": tail,
    }


def run_gdb_exact(name: bytes, memo: bytes, reserve: bytes) -> dict:
    if not shutil.which("gdb"):
        return {"available": False}
    if GDB_LOG.exists():
        GDB_LOG.unlink()
    cmd = [
        "gdb",
        "-q",
        "-batch",
        "-ex",
        "set pagination off",
        "-ex",
        "run",
        "-ex",
        "bt",
        "-ex",
        "info registers",
        "-ex",
        "info proc mappings",
        "-ex",
        "x/16i $pc-32",
        "--args",
    ] + php_args(name, memo, reserve)
    res = run_cmd(cmd, timeout=12)
    log = res["stdout"] + "\n--- STDERR ---\n" + res["stderr"]
    GDB_LOG.write_text(log)
    signal = None
    m = re.search(r"Program received signal ([A-Z0-9]+)", log)
    if m:
        signal = m.group(1)
    rip = None
    m = re.search(r"\brip\s+0x([0-9a-fA-F]+)", log)
    if m:
        rip = int(m.group(1), 16)
    folio_offset = None
    folio_mapping = None
    if rip is not None:
        for line in log.splitlines():
            if "55_folio_api_php81.so" not in line:
                continue
            nums = re.findall(r"0x[0-9a-fA-F]+", line)
            if len(nums) >= 2:
                lo = int(nums[0], 16)
                hi = int(nums[1], 16)
                if lo <= rip < hi:
                    folio_offset = rip - lo
                    folio_mapping = line.strip()
                    break
    frames = [ln for ln in log.splitlines() if re.match(r"^#[0-9]+\s+", ln)][:10]
    return {
        "available": True,
        "returncode": res["returncode"],
        "timed_out": res["timed_out"],
        "signal": signal,
        "rip": f"0x{rip:x}" if rip is not None else None,
        "folio_offset_from_mapping": f"0x{folio_offset:x}" if folio_offset is not None else None,
        "folio_mapping": folio_mapping,
        "frames": frames,
        "log_path": str(GDB_LOG),
    }


def main() -> int:
    patch_ext_if_needed()
    exact_name = b"'" * 280
    exact_memo = token_stream(b"M", 60)[:320]
    exact_reserve = token_stream(b"R", 60).ljust(255, b" ")

    grid: list[tuple[str, int, int]] = []
    for n in [248, 256, 264, 272, 276, 280, 284, 288, 296, 304, 312]:
        grid.append((f"name{n}_memo{len(exact_memo)}", n, len(exact_memo)))
    for m in [160, 192, 224, 240, 256, 288, 320, 360]:
        grid.append((f"name280_memo{m}", 280, m))

    cases = [run_case(label, n, m) for label, n, m in grid]
    exact_normal = run_cmd(php_args(exact_name, exact_memo, exact_reserve), timeout=6)
    strace = run_strace_exact(exact_name, exact_memo, exact_reserve)
    gdb = run_gdb_exact(exact_name, exact_memo, exact_reserve)

    crash_labels = [c["label"] for c in cases if c["returncode"] not in (0,)]
    summary = {
        "tools": {name: shutil.which(name) for name in ["php", "gdb", "strace", "qdb", "timeout"]},
        "extension": str(EXT),
        "case_file": str(CASE),
        "exact_input_lens": {"name": len(exact_name), "memo": len(exact_memo), "reserve": len(exact_reserve)},
        "case_count": len(cases),
        "crash_labels": crash_labels,
        "cases": cases,
        "exact_normal": {
            "returncode": exact_normal["returncode"],
            "timed_out": exact_normal["timed_out"],
            "stdout_head": exact_normal["stdout"][:800],
            "stderr_head": exact_normal["stderr"][:800],
        },
        "strace": strace,
        "gdb": gdb,
    }
    JSON_OUT.write_text(json.dumps(summary, indent=2, sort_keys=True))

    lines = [
        "# folio same-bin crash diagnostic",
        f"extension={EXT}",
        f"tools={json.dumps(summary['tools'], sort_keys=True)}",
        f"exact_input_lens={summary['exact_input_lens']}",
        f"case_count={len(cases)} crash_count={len(crash_labels)}",
        "crash_labels=" + json.dumps(crash_labels),
        f"exact_normal_rc={summary['exact_normal']['returncode']} timed_out={summary['exact_normal']['timed_out']}",
        (
            "gdb="
            + json.dumps(
                {
                    "available": gdb.get("available"),
                    "rc": gdb.get("returncode"),
                    "signal": gdb.get("signal"),
                    "rip": gdb.get("rip"),
                    "folio_offset": gdb.get("folio_offset_from_mapping"),
                    "frames": gdb.get("frames", [])[:4],
                },
                sort_keys=True,
            )
        ),
        (
            "strace="
            + json.dumps(
                {
                    "available": strace.get("available"),
                    "rc": strace.get("returncode"),
                    "timed_out": strace.get("timed_out"),
                    "log_path": strace.get("log_path"),
                },
                sort_keys=True,
            )
        ),
    ]
    TEXT_OUT.write_text("\n".join(lines) + "\n")
    print(TEXT_OUT.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
