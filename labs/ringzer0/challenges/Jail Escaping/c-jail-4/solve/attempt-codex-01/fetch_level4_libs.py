#!/usr/bin/env python3
import paramiko


client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(
    "challenges.ringzer0ctf.com",
    port=10257,
    username="level4",
    password="FLAG-BE79t326XS03122r5A4206tv395P64WB",
    look_for_keys=False,
    allow_agent=False,
    timeout=10,
)
sftp = client.open_sftp()
for remote, local in [
    ("/home/level4/lib64/libc.so.6", "level4_libc.so.6"),
    ("/home/level4/lib64/ld.so", "level4_ld.so"),
    ("/home/level4/override.so", "level4_override.so"),
]:
    try:
        sftp.get(remote, local)
        print(f"got {remote} -> {local}")
    except Exception as exc:
        print(f"failed {remote}: {exc}")
sftp.close()
client.close()
