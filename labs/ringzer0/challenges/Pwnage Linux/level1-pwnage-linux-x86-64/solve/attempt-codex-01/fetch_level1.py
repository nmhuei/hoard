#!/usr/bin/env python3
import os
import stat

import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10165
USER = "x64_user"
PASSWORD = "rztpwnx64"
REMOTE = "/Challenges/level1"
LOCAL = "solve/attempt-codex-01/level1"


def main():
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(
        HOST,
        port=PORT,
        username=USER,
        password=PASSWORD,
        look_for_keys=False,
        allow_agent=False,
        timeout=15,
        auth_timeout=15,
        banner_timeout=15,
    )
    sftp = client.open_sftp()
    sftp.get(REMOTE, LOCAL)
    sftp.close()
    client.close()
    os.chmod(LOCAL, os.stat(LOCAL).st_mode | stat.S_IXUSR)
    print(f"downloaded {REMOTE} -> {LOCAL} ({os.path.getsize(LOCAL)} bytes)")


if __name__ == "__main__":
    main()
