#!/usr/bin/env python3
import paramiko

HOST = "challenges.ringzer0ctf.com"
PASSWORD = "FLAG-BE79t326XS03122r5A4206tv395P64WB"

for cmd in ["cat /home/level4/flag.txt", "/bin/cat /home/level4/flag.txt", "id", "pwd"]:
    c = paramiko.SSHClient()
    c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    c.connect(HOST, port=10257, username="level4", password=PASSWORD, look_for_keys=False, allow_agent=False, timeout=20)
    try:
        stdin, stdout, stderr = c.exec_command(cmd, timeout=8)
        out = stdout.read().decode("utf-8", "replace")
        err = stderr.read().decode("utf-8", "replace")
        print("===", cmd, "===")
        print("OUT:", out)
        print("ERR:", err)
    except Exception as e:
        print("===", cmd, type(e).__name__, e, "===")
    finally:
        c.close()
