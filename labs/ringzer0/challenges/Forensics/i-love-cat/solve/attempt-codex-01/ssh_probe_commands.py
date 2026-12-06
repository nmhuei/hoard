#!/usr/bin/env python3
import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10252
USER = "cat"
PASSWORD = "cat"

COMMANDS = [
    "pwd",
    "ls -la commands",
    "ls -l commands/*",
    "cat flag.txt",
    "commands/cat flag.txt",
    "./commands/cat flag.txt",
    "cat .bashrc",
    "cat .bash_profile",
    "echo $PATH",
    "type cat",
    "type ls",
    "help",
]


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
        for command in COMMANDS:
            print(f"\n=== {command} ===", flush=True)
            try:
                _, stdout, stderr = client.exec_command(command, timeout=12)
                print(stdout.read().decode("utf-8", "replace"), end="")
                err = stderr.read().decode("utf-8", "replace")
                if err:
                    print("[stderr]", err, end="")
            except Exception as exc:
                print(f"[exception] {exc!r}")
    finally:
        client.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
