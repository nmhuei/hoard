#!/usr/bin/env python3
import json
import sys
from pathlib import Path


ROOT = Path("/Users/jeromequeck/CTF")
CHALLENGE = ROOT / "competitions/ringzer0/challenges/NorthSec 2023/ask-g-o-d-01-18"
FLAG = "FLAG-fc09fffacc501d24fa6affbe08e7d643"
NONCE = "CODX-MCP-005"
SOLVE_CMD = (
    "cd /work/solve/attempt-codex-01 && "
    "python3 -m pip install --quiet --break-system-packages pymssql && "
    f"python3 solve.py --nonce {NONCE}"
)


def main():
    sys.path.insert(0, str(ROOT / "mcp/sandbox_exec"))
    import server

    result = server.verify_flag(
        str(CHALLENGE),
        SOLVE_CMD,
        FLAG,
        NONCE,
        visual_read=False,
        timeout=60,
    )
    print(json.dumps(result, indent=2, sort_keys=True))
    if not result.get("reproduced"):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
