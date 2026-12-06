#!/usr/bin/env python3
import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10165
USER = "x64_user"
PASSWORD = "rztpwnx64"

GDB = r"""cat > /tmp/level1-gdb.txt <<'EOF'
set pagination off
set confirm off
set disassembly-flavor intel
break *0x40058d
run AAAA
printf "RBP=%p\n", $rbp
printf "BUF=%p\n", $rbp-0x400
x/8gx $rbp-0x420
quit
EOF
gdb -q --batch /Challenges/level1 -x /tmp/level1-gdb.txt
"""


def main():
    c = paramiko.SSHClient()
    c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    c.connect(HOST, port=PORT, username=USER, password=PASSWORD, look_for_keys=False, allow_agent=False)
    _, out, err = c.exec_command(GDB, get_pty=False, timeout=20)
    chunks = []
    while not out.channel.exit_status_ready():
        if out.channel.recv_ready():
            chunks.append(out.channel.recv(4096))
        if err.channel.recv_stderr_ready():
            chunks.append(b"STDERR: " + err.channel.recv_stderr(4096))
    while out.channel.recv_ready():
        chunks.append(out.channel.recv(4096))
    while err.channel.recv_stderr_ready():
        chunks.append(b"STDERR: " + err.channel.recv_stderr(4096))
    print(b"".join(chunks).decode("utf-8", "replace"), end="")
    print(f"\nREMOTE_EXIT={out.channel.recv_exit_status()}")
    c.close()


if __name__ == "__main__":
    main()
