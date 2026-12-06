#!/usr/bin/env python3
import os
import re

import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10253
USER = "level6"
PASSWORD = "FLAG-PcttpB5gR3faGUnuf6i1VP90ZMj42IEn"
FLAG_RE = re.compile(r"FLAG-[A-Za-z0-9_-]+")


def main():
    nonce = os.environ.get("VERIFY_NONCE", "l6-sftp")
    print(f"NONCE={nonce}")
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(HOST, port=PORT, username=USER, password=PASSWORD, look_for_keys=False, allow_agent=False, timeout=20)
    sftp = client.open_sftp()
    for path in ["flag.txt", "/home/level6/flag.txt"]:
        try:
            data = sftp.file(path, "r").read().decode("utf-8", "replace")
            print(f"READ {path}: {data!r}")
        except Exception as exc:
            print(f"ERR {path}: {type(exc).__name__}: {exc}")
    sftp.close()
    client.close()
    print(f"NONCE_ECHO={nonce}")


if __name__ == "__main__":
    main()
