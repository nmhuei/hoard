#!/usr/bin/env python3
from pwn import *

HOST = "challenges.ringzer0ctf.com"
PORT = 10162
USER = "pwnme"
PASSWORD = "6Kohr84Vsa"

context.log_level = "info"

def cmd(sh, c):
    sh.sendline(c)
    sh.recvuntil(b"__END__\n", timeout=5)

def run(sh, c):
    marker = "__END__"
    sh.sendline(c + f"; echo {marker}")
    data = sh.recvuntil((marker + "\n").encode(), timeout=10)
    return data.decode(errors="replace")

def main():
    s = ssh(user=USER, host=HOST, port=PORT, password=PASSWORD, timeout=15)
    sh = s.shell()
    sh.recv(timeout=2)
    checks = [
        "id",
        "pwd",
        "uname -a",
        "ls -la",
        "find /home -maxdepth 3 -type f -o -type d 2>/dev/null | sort",
        "find / -maxdepth 3 \\( -name '*flag*' -o -name '*password*' -o -perm -4000 \\) -ls 2>/dev/null | head -200",
        "env | sort",
    ]
    for c in checks:
        print(f"\\n### {c}")
        print(run(sh, c))
    sh.close()
    s.close()

if __name__ == "__main__":
    main()
