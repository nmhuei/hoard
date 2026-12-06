#!/usr/bin/env python3
import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10127
USER = "level6"
PASSWORD = "FLAG-5ieX3wF1IQ1nZR3X7813I56AZw"


def main():
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(
        HOST,
        PORT,
        USER,
        PASSWORD,
        look_for_keys=False,
        allow_agent=False,
        timeout=10,
        banner_timeout=10,
        auth_timeout=10,
    )
    for cmd in ["pwd", "ls -la", "id", "cat /home/level6/level6.flag"]:
        print(f"=== exec {cmd!r} ===")
        stdin, stdout, stderr = client.exec_command(cmd, timeout=5)
        try:
            print(stdout.read().decode("latin-1", "replace"))
            print(stderr.read().decode("latin-1", "replace"))
        except Exception as exc:
            print(f"ERR {exc!r}")
    client.close()


if __name__ == "__main__":
    main()
