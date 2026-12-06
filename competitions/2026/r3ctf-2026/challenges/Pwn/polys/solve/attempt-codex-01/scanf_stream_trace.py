#!/usr/bin/env python3
import subprocess
from pathlib import Path

HERE = Path("/work/solve/attempt-codex-01")
BIN = HERE / "extracted/polys"

data = "\n".join([
    "1", "0", "0", "1",
    "4", ("0" * 2048) + "A2",
    "5",
]) + "\n"
(HERE / "scanf_stream_trace.in").write_text(data)

proc = subprocess.run(
    ["strace", "-o", str(HERE / "scanf_stream_trace.strace"), "-e", "read", str(BIN)],
    input=data.encode(),
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    timeout=5,
)
(HERE / "scanf_stream_trace.stdout").write_bytes(proc.stdout)
(HERE / "scanf_stream_trace.stderr").write_bytes(proc.stderr)
print(f"returncode={proc.returncode}")
print(proc.stdout.decode("latin-1", errors="replace"))
