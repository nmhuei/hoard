#!/usr/bin/env python3
import paramiko
import socket
import sys
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10165
USER = "x64_user"
PASSWORD = "rztpwnx64"


COMMANDS = [
    "printf 'MARK:whoami\\n'; whoami; id; pwd; uname -a",
    "printf 'MARK:home\\n'; ls -la; find . -maxdepth 3 -type f -o -type d | sort | sed -n '1,120p'",
    "printf 'MARK:users\\n'; ls -la /home; find /home -maxdepth 3 -type f -name '*flag*' -o -name 'flag*' 2>/dev/null",
    "printf 'MARK:interesting-suid\\n'; find / -perm -4000 -type f -ls 2>/dev/null | sort -k 11",
    "printf 'MARK:writable\\n'; find / -writable -type d 2>/dev/null | sed -n '1,120p'",
    "printf 'MARK:level-files\\n'; find / -maxdepth 4 \\( -iname '*level*' -o -iname '*pwn*' -o -iname '*flag*' \\) -ls 2>/dev/null | sed -n '1,200p'",
]


def run(client, command, timeout=20):
    stdin, stdout, stderr = client.exec_command(command, timeout=timeout, get_pty=True)
    out = stdout.read().decode("utf-8", "replace")
    err = stderr.read().decode("utf-8", "replace")
    status = stdout.channel.recv_exit_status()
    return status, out, err


def main():
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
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
    except (socket.error, paramiko.SSHException) as exc:
        print(f"CONNECT_FAILED: {exc}", file=sys.stderr)
        return 2

    print(f"CONNECTED {USER}@{HOST}:{PORT} at {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}")
    for command in COMMANDS:
        print(f"\n$ {command}")
        status, out, err = run(client, command)
        print(out, end="" if out.endswith("\n") else "\n")
        if err:
            print("STDERR:", err, end="" if err.endswith("\n") else "\n")
        print(f"[exit={status}]")
    client.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
