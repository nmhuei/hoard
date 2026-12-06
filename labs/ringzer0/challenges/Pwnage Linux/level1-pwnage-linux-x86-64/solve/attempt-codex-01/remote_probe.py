#!/usr/bin/env python3
import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10165
USER = "x64_user"
PASSWORD = "rztpwnx64"

COMMANDS = [
    "printf 'MARK:aslr\\n'; cat /proc/sys/kernel/randomize_va_space; command -v setarch || true; id",
    "printf 'MARK:chal1-files\\n'; find / -user chal1 -o -group chal1 2>/dev/null | sort",
    "printf 'MARK:challenge-dir\\n'; ls -la /Challenges; ls -la /home/ubuntu /home/x64_user",
    "printf 'MARK:tooling\\n'; command -v gdb || true; command -v python3 || true; command -v perl || true; command -v strace || true; ulimit -c",
]


def main():
    c = paramiko.SSHClient()
    c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    c.connect(HOST, port=PORT, username=USER, password=PASSWORD, look_for_keys=False, allow_agent=False)
    for cmd in COMMANDS:
        print(f"\n$ {cmd}")
        _, out, err = c.exec_command(cmd, get_pty=True, timeout=30)
        print(out.read().decode("utf-8", "replace"), end="")
        e = err.read().decode("utf-8", "replace")
        if e:
            print("STDERR:", e, end="")
        print(f"[exit={out.channel.recv_exit_status()}]")
    c.close()


if __name__ == "__main__":
    main()
