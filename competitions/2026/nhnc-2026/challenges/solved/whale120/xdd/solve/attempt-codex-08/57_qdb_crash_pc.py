#!/usr/bin/env python3
from __future__ import annotations

import base64
import json
import os
import random
import re
import shutil
import socket
import subprocess
import time
from pathlib import Path


ROOT = Path("/work/solve/attempt-codex-08") if Path("/work").exists() else Path(__file__).resolve().parent
CHAL_ROOT = Path("/work") if Path("/work").exists() else ROOT.parents[2]
EXT = ROOT / "work" / "55_folio_api_php81.so"
CASE = ROOT / "55_taint_case.php"
JSON_OUT = ROOT / "57_qdb_crash_pc.json"
TEXT_OUT = ROOT / "57_qdb_crash_pc.out"
LOG_OUT = ROOT / "57_qdb_gdbstub.log"


def b64(data: bytes) -> str:
    return base64.b64encode(data).decode()


def token_stream(prefix: bytes, count: int, width: int = 4) -> bytes:
    toks = [prefix + f"{i:03d}".encode() + b"|" for i in range(count)]
    return b"".join(toks)[: width * count]


def free_port() -> int:
    for _ in range(50):
        port = random.randint(20000, 40000)
        with socket.socket() as s:
            try:
                s.bind(("127.0.0.1", port))
            except OSError:
                continue
            return port
    raise RuntimeError("no free port found")


def wait_port(port: int, deadline: float) -> bool:
    while time.time() < deadline:
        with socket.socket() as s:
            s.settimeout(0.1)
            if s.connect_ex(("127.0.0.1", port)) == 0:
                return True
        time.sleep(0.05)
    return False


def run_qemu_gdbstub() -> dict:
    php = Path("/usr/bin/php8.1")
    qemu = shutil.which("qemu-x86_64")
    gdb = shutil.which("gdb")
    if not qemu or not gdb or not php.exists():
        return {"available": False, "qemu": qemu, "gdb": gdb, "php": str(php)}

    name = b"'" * 280
    memo = token_stream(b"M", 60)[:320]
    reserve = token_stream(b"R", 60).ljust(255, b" ")
    args = [
        str(php),
        "-d",
        f"extension={EXT}",
        str(CASE),
        b64(name),
        b64(memo),
        b64(reserve),
    ]

    port = free_port()
    qemu_cmd = [qemu, "-g", str(port)] + args
    qemu_proc = subprocess.Popen(
        qemu_cmd,
        cwd=str(CHAL_ROOT),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    connected = wait_port(port, time.time() + 4.0)
    if not connected:
        qout, qerr = qemu_proc.communicate(timeout=2)
        return {
            "available": True,
            "connected": False,
            "qemu_returncode": qemu_proc.returncode,
            "qemu_stdout": qout[:1000],
            "qemu_stderr": qerr[:1000],
            "port": port,
        }

    gdb_cmd = [
        gdb,
        "-q",
        "-nx",
        "-batch",
        "-ex",
        "set architecture i386:x86-64",
        "-ex",
        f"file {php}",
        "-ex",
        f"target remote :{port}",
        "-ex",
        "set pagination off",
        "-ex",
        "continue",
        "-ex",
        "bt",
        "-ex",
        "info registers rip rsp rbp rax rbx rcx rdx rsi rdi r8 r9",
        "-ex",
        "info sharedlibrary",
        "-ex",
        "x/16i $pc-32",
        "-ex",
        "detach",
        "-ex",
        "quit",
    ]
    def as_text(value: object) -> str:
        if value is None:
            return ""
        if isinstance(value, bytes):
            return value.decode("latin1", "replace")
        return str(value)

    try:
        gres = subprocess.run(
            gdb_cmd,
            cwd=str(CHAL_ROOT),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=15,
        )
    except subprocess.TimeoutExpired as exc:
        gres = subprocess.CompletedProcess(
            gdb_cmd,
            124,
            stdout=as_text(exc.stdout),
            stderr=as_text(exc.stderr) or "gdb timeout",
        )

    try:
        qout, qerr = qemu_proc.communicate(timeout=2)
    except subprocess.TimeoutExpired:
        qemu_proc.terminate()
        try:
            qout, qerr = qemu_proc.communicate(timeout=2)
        except subprocess.TimeoutExpired:
            qemu_proc.kill()
            qout, qerr = qemu_proc.communicate(timeout=2)
    qout = as_text(qout)
    qerr = as_text(qerr)
    gstdout = as_text(gres.stdout)
    gstderr = as_text(gres.stderr)

    log = "\n".join(
        [
            "$ " + " ".join(qemu_cmd),
            "$ " + " ".join(gdb_cmd),
            "--- GDB STDOUT ---",
            gstdout,
            "--- GDB STDERR ---",
            gstderr,
            "--- QEMU STDOUT ---",
            qout,
            "--- QEMU STDERR ---",
            qerr,
        ]
    )
    LOG_OUT.write_text(log)

    signal = None
    m = re.search(r"Program received signal ([A-Z0-9]+)", log)
    if m:
        signal = m.group(1)
    pc = None
    for pat in [r"\brip\s+0x([0-9a-fA-F]+)", r"Program received signal [^\n]+,\s+.*?(0x[0-9a-fA-F]+)"]:
        m = re.search(pat, log, re.S)
        if m:
            pc = int(m.group(1), 16) if not m.group(1).startswith("0x") else int(m.group(1), 16)
            break
    frames = [ln for ln in log.splitlines() if re.match(r"^#[0-9]+\s+", ln)][:20]
    shared = [ln.strip() for ln in log.splitlines() if "55_folio_api_php81.so" in ln or "folio" in ln.lower()][:20]
    return {
        "available": True,
        "connected": connected,
        "port": port,
        "gdb_returncode": gres.returncode,
        "qemu_returncode": qemu_proc.returncode,
        "signal": signal,
        "pc": f"0x{pc:x}" if pc is not None else None,
        "frames": frames,
        "shared_lines": shared,
        "log_path": str(LOG_OUT),
        "gdb_stdout_head": gstdout[:1200],
        "gdb_stderr_head": gstderr[:1200],
        "qemu_stdout_head": qout[:1200],
        "qemu_stderr_head": qerr[:1200],
    }


def main() -> int:
    result = run_qemu_gdbstub()
    JSON_OUT.write_text(json.dumps(result, indent=2, sort_keys=True))
    lines = [
        "# qdb/qemu-gdbstub crash PC",
        "available=" + str(result.get("available")),
        "connected=" + str(result.get("connected")),
        "gdb_returncode=" + str(result.get("gdb_returncode")),
        "qemu_returncode=" + str(result.get("qemu_returncode")),
        "signal=" + str(result.get("signal")),
        "pc=" + str(result.get("pc")),
        "frames=" + json.dumps(result.get("frames", [])[:8]),
        "shared_lines=" + json.dumps(result.get("shared_lines", [])[:8]),
        "log_path=" + str(result.get("log_path")),
    ]
    TEXT_OUT.write_text("\n".join(lines) + "\n")
    print(TEXT_OUT.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
