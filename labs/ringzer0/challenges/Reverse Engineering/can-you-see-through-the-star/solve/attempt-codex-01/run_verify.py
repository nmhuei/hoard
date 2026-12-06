#!/usr/bin/env python3
import json
import pathlib
import sys

sys.path.insert(0, "/Users/jeromequeck/CTF/mcp/sandbox_exec")
import server  # noqa: E402

CHALLENGE = pathlib.Path(__file__).resolve().parents[2]
CANDIDATE = "FLAG-maskedTextBox1vcbutton1"
NONCE = "star-codex01-20260703-001"
CMD = f"python3 solve/attempt-codex-01/solve.py --nonce {NONCE}"

result = server.verify_flag(str(CHALLENGE), CMD, CANDIDATE, NONCE, visual_read=False, timeout=60)
print(json.dumps(result, indent=2, sort_keys=True))
pathlib.Path(__file__).with_name("verify_flag_result.json").write_text(
    json.dumps(result, indent=2, sort_keys=True) + "\n"
)
raise SystemExit(0 if result.get("reproduced") else 1)
