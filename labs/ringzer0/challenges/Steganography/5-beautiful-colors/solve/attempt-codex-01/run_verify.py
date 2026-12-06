#!/usr/bin/env python3
from __future__ import annotations

import json
import pathlib
import sys
import time

sys.path.insert(0, "/Users/jeromequeck/CTF/mcp/sandbox_exec")
import server  # type: ignore  # noqa: E402


CHALLENGE = pathlib.Path("/Users/jeromequeck/CTF/competitions/ringzer0/challenges/Steganography/5-beautiful-colors")
CANDIDATE = "FLAG-POLYHACK"
NONCE = f"beautiful-colors-codex01-{int(time.time())}"
CMD = "python3 solve/attempt-codex-01/solve.py"

result = server.verify_flag(str(CHALLENGE), CMD, CANDIDATE, NONCE, visual_read=True, timeout=60)
pathlib.Path("verify_flag_result.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
print(json.dumps(result, indent=2, sort_keys=True))
