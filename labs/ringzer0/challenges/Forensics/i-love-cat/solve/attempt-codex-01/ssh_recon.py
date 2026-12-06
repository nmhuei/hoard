#!/usr/bin/env python3
import sys
import time

import paramiko


HOST = "challenges.ringzer0ctf.com"
PORT = 10252
USER = "cat"
PASSWORD = "cat"


COMMANDS = [
    "whoami; id; hostname; pwd",
    "env | sort | sed -n '1,120p'",
    "ls -la",
    "find . -maxdepth 4 -printf '%M %u %g %s %p\\n' 2>/dev/null | sort",
    "find /home /tmp /var/tmp -maxdepth 5 \\( -iname '*flag*' -o -iname '*cat*' -o -iname '*.txt' -o -iname '.*' \\) -printf '%M %u %g %s %p\\n' 2>/dev/null | sort | head -300",
]


def run_exec(client: paramiko.SSHClient) -> bool:
    ok = False
    for command in COMMANDS:
        print(f"\n=== exec: {command} ===", flush=True)
        try:
            stdin, stdout, stderr = client.exec_command(command, timeout=20)
            out = stdout.read().decode("utf-8", "replace")
            err = stderr.read().decode("utf-8", "replace")
            print(out, end="")
            if err:
                print("[stderr]", err, end="", file=sys.stderr)
            ok = True
        except Exception as exc:
            print(f"[exec failed] {exc!r}", file=sys.stderr)
    return ok


def run_shell(client: paramiko.SSHClient) -> None:
    print("\n=== invoke shell fallback ===", flush=True)
    chan = client.invoke_shell(width=160, height=48)
    chan.settimeout(2.0)
    time.sleep(0.5)
    if chan.recv_ready():
        print(chan.recv(65535).decode("utf-8", "replace"), end="")
    joined = " ; ".join(COMMANDS) + "\nexit\n"
    chan.send(joined)
    deadline = time.time() + 25
    while time.time() < deadline:
        if chan.recv_ready():
            data = chan.recv(65535)
            if not data:
                break
            print(data.decode("utf-8", "replace"), end="")
        if chan.exit_status_ready():
            break
        time.sleep(0.2)


def main() -> int:
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(
        HOST,
        PORT,
        username=USER,
        password=PASSWORD,
        look_for_keys=False,
        allow_agent=False,
        timeout=15,
        banner_timeout=15,
        auth_timeout=15,
    )
    try:
        if not run_exec(client):
            run_shell(client)
    finally:
        client.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
