#!/usr/bin/env python3
from __future__ import annotations

import base64
import json
import re
import shutil
import subprocess
from pathlib import Path


ROOT = Path("/work/solve/attempt-codex-08") if Path("/work").exists() else Path(__file__).resolve().parent
CHAL_ROOT = Path("/work") if Path("/work").exists() else ROOT.parents[2]
EXT = ROOT / "work" / "55_folio_api_php81.so"
CASE = ROOT / "55_taint_case.php"
JSON_OUT = ROOT / "58_qemu_trace_crash_tail.json"
TEXT_OUT = ROOT / "58_qemu_trace_crash_tail.out"
QEMU_LOG = ROOT / "58_qemu_trace.log"


def b64(data: bytes) -> str:
    return base64.b64encode(data).decode()


def token_stream(prefix: bytes, count: int, width: int = 4) -> bytes:
    return b"".join(prefix + f"{i:03d}".encode() + b"|" for i in range(count))[: width * count]


def read_tail(path: Path, size: int = 240_000) -> str:
    if not path.exists():
        return ""
    with path.open("rb") as f:
        f.seek(0, 2)
        end = f.tell()
        f.seek(max(0, end - size))
        return f.read().decode("latin1", "replace")


def last_blocks(trace: str) -> list[str]:
    starts = [m.start() for m in re.finditer(r"(?m)^IN: ", trace)]
    if not starts:
        return []
    blocks = []
    cutpoints = starts[-8:] + [len(trace)]
    for a, b in zip(cutpoints, cutpoints[1:]):
        blocks.append(trace[a:b].strip())
    return blocks[-6:]


def main() -> int:
    qemu = shutil.which("qemu-x86_64")
    php = Path("/usr/bin/php8.1")
    if QEMU_LOG.exists():
        QEMU_LOG.unlink()
    name = b"'" * 280
    memo = token_stream(b"M", 60)[:320]
    reserve = token_stream(b"R", 60).ljust(255, b" ")
    cmd = [
        qemu or "qemu-x86_64",
        "-d",
        "in_asm,int,guest_errors",
        "-D",
        str(QEMU_LOG),
        str(php),
        "-d",
        f"extension={EXT}",
        str(CASE),
        b64(name),
        b64(memo),
        b64(reserve),
    ]
    try:
        p = subprocess.run(
            cmd,
            cwd=str(CHAL_ROOT),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=20,
        )
        timed_out = False
    except subprocess.TimeoutExpired as exc:
        p = subprocess.CompletedProcess(cmd, 124, stdout=exc.stdout or "", stderr=exc.stderr or "timeout")
        timed_out = True
    tail = read_tail(QEMU_LOG)
    blocks = last_blocks(tail)
    addrs = re.findall(r"0x[0-9a-fA-F]+", "\n".join(blocks))
    result = {
        "qemu": qemu,
        "php": str(php),
        "returncode": p.returncode,
        "timed_out": timed_out,
        "stdout_head": (p.stdout if isinstance(p.stdout, str) else (p.stdout or b"").decode("latin1", "replace"))[:1000],
        "stderr_head": (p.stderr if isinstance(p.stderr, str) else (p.stderr or b"").decode("latin1", "replace"))[:1600],
        "log_path": str(QEMU_LOG),
        "log_size": QEMU_LOG.stat().st_size if QEMU_LOG.exists() else 0,
        "last_addresses": addrs[-20:],
        "last_blocks": blocks,
    }
    JSON_OUT.write_text(json.dumps(result, indent=2, sort_keys=True))
    lines = [
        "# qemu instruction trace crash tail",
        f"returncode={result['returncode']} timed_out={timed_out}",
        f"log_size={result['log_size']} log_path={QEMU_LOG}",
        f"stderr_head={result['stderr_head'][:300]!r}",
        "last_addresses=" + json.dumps(result["last_addresses"][-8:]),
    ]
    if blocks:
        lines.append("last_block_head=" + blocks[-1][:900].replace("\n", "\\n"))
    TEXT_OUT.write_text("\n".join(lines) + "\n")
    print(TEXT_OUT.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
