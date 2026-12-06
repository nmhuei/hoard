#!/usr/bin/env python3
import importlib.util
import json
import os
from pathlib import Path

server_path = Path('/Users/jeromequeck/CTF/mcp/sandbox_exec/server.py')
spec = importlib.util.spec_from_file_location('sandbox_exec_server', server_path)
server = importlib.util.module_from_spec(spec)
spec.loader.exec_module(server)
challenge = '/Users/jeromequeck/CTF/competitions/nhnc-2026/challenges/hsuan0223x/newbie-crypto'
candidate = 'NHNC{c7r_k3y57r34m5_5h0uld_n3v3r_r37urn}'
nonce = os.environ['VERIFY_NONCE']
cmd = 'python3 solve/attempt-codex-01/solve_ctr_reuse.py'
result = server.verify_flag(challenge, cmd, candidate, nonce)
print('VERIFY_NONCE=' + nonce)
print(json.dumps(result, sort_keys=True, default=str))
