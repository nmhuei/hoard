#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from pathlib import Path


def walk(x):
    if isinstance(x, dict):
        if x.get("challenge_id") == 14 or x.get("challenge", {}).get("id") == 14:
            yield x
        for v in x.values():
            yield from walk(v)
    elif isinstance(x, list):
        for v in x:
            yield from walk(v)


data = json.loads(Path(sys.argv[1]).read_text())
for item in walk(data):
    ports = item.get("exposed_ports") or item.get("ports") or []
    for port in ports:
        addr = port.get("address") or port.get("url")
        if addr:
            if not addr.startswith(("http://", "https://")):
                addr = "http://" + addr
            if not addr.endswith("/"):
                addr += "/"
            print(addr)
            raise SystemExit(0)

raise SystemExit("no challenge 14 exposed port found")
