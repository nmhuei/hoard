#!/usr/bin/env python3
from pathlib import Path
import shutil
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[2]
ATTEMPT = ROOT / "solve" / "attempt-codex-01"
ORIG = ATTEMPT / "extract" / "IntelligentSoftware"
PATCHED = ATTEMPT / "IntelligentSoftware.patched"


def main() -> int:
    if not ORIG.exists():
        subprocess.run(["bash", str(ATTEMPT / "recon_unpack.sh")], cwd=ROOT, check=True)

    shutil.copy2(ORIG, PATCHED)
    data = bytearray(PATCHED.read_bytes())

    # VA 0x4005d8 maps to file offset 0x5d8 in the executable LOAD segment.
    # Original bytes: 74 15  => je 0x4005ef. Force the hidden constructor path.
    off = 0x5D8
    if data[off : off + 2] != b"\x74\x15":
        raise SystemExit(f"unexpected branch bytes at 0x{off:x}: {data[off:off+2].hex()}")
    data[off] = 0xEB
    PATCHED.write_bytes(data)
    PATCHED.chmod(0o755)

    proc = subprocess.run([str(PATCHED)], cwd=ATTEMPT, text=True, capture_output=True, check=True)
    sys.stdout.write(proc.stdout)

    first = proc.stdout.splitlines()[0]
    flag = first.split()[0]
    if not flag.startswith("FLAG-"):
        raise SystemExit(f"did not recover FLAG line from output: {first!r}")
    print(flag)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
