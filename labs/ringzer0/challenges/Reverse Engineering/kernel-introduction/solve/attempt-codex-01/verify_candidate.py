#!/usr/bin/env python3
from __future__ import annotations

import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
CHALLENGE = Path(__file__).resolve().parents[2]
SERVER = ROOT / "mcp" / "sandbox_exec" / "server.py"
CANDIDATE = "FLAG-zIv78662C27a35R6375HW8RJ5364"
NONCE = "RZKERNELVERIFY02"


spec = importlib.util.spec_from_file_location("sandbox_exec_server", SERVER)
if spec is None or spec.loader is None:
    raise RuntimeError(f"cannot load {SERVER}")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

result = module.verify_flag(
    str(CHALLENGE),
    "python3 solve/attempt-codex-01/solve.py",
    CANDIDATE,
    NONCE,
    timeout=120,
)
print(json.dumps(result, indent=2, sort_keys=True))
