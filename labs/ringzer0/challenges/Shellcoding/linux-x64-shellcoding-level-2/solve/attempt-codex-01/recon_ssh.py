#!/usr/bin/env python3
import subprocess
import sys

cmd = [
    "sshpass",
    "-p",
    "level1",
    "ssh",
    "-tt",
    "-o",
    "StrictHostKeyChecking=no",
    "-o",
    "UserKnownHostsFile=/dev/null",
    "-o",
    "ConnectTimeout=10",
    "-p",
    "10127",
    "level2@challenges.ringzer0ctf.com",
]

proc = subprocess.run(cmd, input=b"\n", stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=20)
sys.stdout.buffer.write(proc.stdout)
raise SystemExit(proc.returncode)
