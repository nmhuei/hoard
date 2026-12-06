#!/usr/bin/env python3
import paramiko

HOST = "challenges.ringzer0ctf.com"
PASSWORD = "FLAG-BE79t326XS03122r5A4206tv395P64WB"

c = paramiko.SSHClient()
c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect(HOST, port=10257, username="level4", password=PASSWORD, look_for_keys=False, allow_agent=False, timeout=20)
try:
    s = c.open_sftp()
    for path in ["flag.txt", "/home/level4/flag.txt", ".", "/home/level4"]:
        try:
            if path.endswith("txt"):
                print(path, s.open(path).read().decode("utf-8", "replace"))
            else:
                print(path, s.listdir(path))
        except Exception as e:
            print(path, type(e).__name__, e)
finally:
    c.close()
