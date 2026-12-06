#!/usr/bin/env python3
import os

import paramiko

HOST = "challenges.ringzer0ctf.com"
USER = "level4"
PASSWORD = "FLAG-BE79t326XS03122r5A4206tv395P64WB"
PORT = 10257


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
        banner_timeout=15,
        auth_timeout=15,
    )
    sftp = client.open_sftp()
    for path in (".", "/home/level4", "/home/level4/lib64"):
        print("LIST", path)
        try:
            for item in sftp.listdir_attr(path):
                print(item.longname)
        except Exception as exc:
            print("ERR", repr(exc))
    os.makedirs("remote-level4", exist_ok=True)
    for remote in (
        "/home/level4/lib64/libc.so.6",
        "/home/level4/lib64/ld.so",
        "/home/level4/override.so",
    ):
        local = "remote-level4/" + remote.rsplit("/", 1)[-1]
        try:
            sftp.get(remote, local)
            print("GOT", remote, local, os.path.getsize(local))
        except Exception as exc:
            print("GETERR", remote, repr(exc))
    sftp.close()
    client.close()


if __name__ == "__main__":
    main()
