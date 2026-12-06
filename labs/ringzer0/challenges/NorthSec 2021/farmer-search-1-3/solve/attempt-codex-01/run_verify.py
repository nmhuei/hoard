#!/usr/bin/env python3
import json
import pathlib
import sys

sys.path.insert(0, "/Users/jeromequeck/CTF/mcp/sandbox_exec")
import server  # noqa: E402

CHALLENGE = pathlib.Path(__file__).resolve().parents[2]
CANDIDATE = "FLAG-900a89583377b83d2cf1d48f57dbbae4"
NONCE = "farmer-search-1-codex01-20260703-verify"
CMD = (
    "cd /work/solve/attempt-codex-01 && "
    f"VERIFY_NONCE={NONCE} python3 solve.py"
)

result = server.verify_flag(str(CHALLENGE), CMD, CANDIDATE, NONCE, visual_read=False, timeout=90)
print(json.dumps(result, indent=2, sort_keys=True))
pathlib.Path("verify_flag_result.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
raise SystemExit(0 if result.get("reproduced") else 1)
