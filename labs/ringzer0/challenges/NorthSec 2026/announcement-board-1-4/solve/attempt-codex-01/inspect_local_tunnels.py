#!/usr/bin/env python3
import json
import os
import re
import subprocess

CMDS = {
    "ifconfig": ["ifconfig"],
    "routes_inet": ["netstat", "-rn", "-f", "inet"],
    "routes_inet6": ["netstat", "-rn", "-f", "inet6"],
    "scutil_dns": ["scutil", "--dns"],
}

def run(cmd):
    try:
        return subprocess.check_output(cmd, text=True, stderr=subprocess.STDOUT, timeout=10)
    except Exception as e:
        return f"ERROR: {e!r}"

data = {name: run(cmd) for name, cmd in CMDS.items()}
interesting = {}
all_text = "\n".join(data.values())
interesting["ipv4s"] = sorted(set(re.findall(r"\b(?:10|100|172|192)\.\d+\.\d+\.\d+\b", all_text)))
interesting["interfaces"] = sorted(set(re.findall(r"^([a-z]+\d+):", data["ifconfig"], re.M)))
interesting["wireguard_terms"] = [
    line for line in all_text.splitlines()
    if re.search(r"wg|wireguard|spawn|utun|100\.64|10\.", line, re.I)
]
print(json.dumps({"interesting": interesting, "raw": data}, indent=2))
