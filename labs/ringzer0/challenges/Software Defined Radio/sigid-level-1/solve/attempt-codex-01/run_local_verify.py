#!/usr/bin/env python3
import json
import sys
from pathlib import Path

ROOT = Path("/Users/jeromequeck/CTF")
sys.path.insert(0, str(ROOT / "mcp" / "sandbox_exec"))

import server  # noqa: E402

CHALLENGE = ROOT / "competitions/ringzer0/challenges/Software Defined Radio/sigid-level-1"
CANDIDATE = "mathsRulesTheUniverse"
NONCE = "RZ-SIGID1-CODEX01-20260702171932"
CMD = "python3 solve/attempt-codex-01/recover_from_public_sources.py"

result = server.verify_flag(str(CHALLENGE), CMD, CANDIDATE, NONCE, visual_read=False, timeout=60)
print(json.dumps(result, indent=2, sort_keys=True))
