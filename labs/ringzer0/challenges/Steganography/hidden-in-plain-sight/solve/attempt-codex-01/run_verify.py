#!/usr/bin/env python3
import json
import pathlib
import shlex
import sys
import time


ROOT = pathlib.Path(__file__).resolve().parents[7]
CHALLENGE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "mcp" / "sandbox_exec"))

import server  # noqa: E402


CANDIDATE = "FLAG-NothingIsEverWhatItSeems"
NONCE = f"hidden-plain-codex01-{int(time.time())}"
CMD = "python3 solve/attempt-codex-01/solve.py --nonce " + shlex.quote(NONCE)

result = server.verify_flag(str(CHALLENGE), CMD, CANDIDATE, NONCE, visual_read=False, timeout=60)
pathlib.Path(__file__).with_name("verify_flag_result.json").write_text(
    json.dumps(result, indent=2, sort_keys=True) + "\n"
)
print(json.dumps(result, indent=2, sort_keys=True))
