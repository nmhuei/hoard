#!/usr/bin/env python3
import re
import sys
import time

import paramiko

HOST = "challenges.ringzer0ctf.com"
FLAG_RE = re.compile(r"FLAG-[A-Za-z0-9_-]+")


def recv_all(chan, wait=0.4, limit=65536):
    end = time.time() + wait
    data = b""
    while time.time() < end and len(data) < limit:
        if chan.recv_ready():
            data += chan.recv(4096)
            end = time.time() + wait
        else:
            time.sleep(0.05)
    return data.decode("utf-8", "replace")


def connect(user, password, port):
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(
        HOST,
        port=port,
        username=user,
        password=password,
        look_for_keys=False,
        allow_agent=False,
        timeout=20,
        banner_timeout=20,
        auth_timeout=20,
    )
    chan = client.invoke_shell(width=120, height=40)
    chan.settimeout(3)
    banner = recv_all(chan, 1.0)
    return client, chan, banner


def run_line(chan, line, wait=0.8):
    chan.send(line + "\n")
    return recv_all(chan, wait)


def probe(user, password, port, commands):
    print(f"=== CONNECT {user}@{HOST}:{port} pass={password} ===")
    client, chan, banner = connect(user, password, port)
    print("--- BANNER ---")
    print(banner)
    all_text = banner
    for cmd in commands:
        print(f"--- CMD {cmd!r} ---")
        out = run_line(chan, cmd)
        print(out)
        all_text += "\n" + out
    client.close()
    flags = FLAG_RE.findall(all_text)
    print(f"=== FLAGS {flags} ===")
    return flags, all_text


def main():
    common = [
        "id",
        "pwd",
        "ls",
        "ls -la",
        "cat flag.txt",
        "/bin/cat flag.txt",
        "cat /home/level1/flag.txt",
        "/bin/cat /home/level1/flag.txt",
        "echo test",
        "help",
        "?",
    ]
    flags1, _ = probe("level1", "level1", 10228, common)
    if not flags1:
        print("NO_LEVEL1_FLAG", file=sys.stderr)
        return 2
    level1_flag = flags1[-1]
    flags2, _ = probe("level2", level1_flag, 10229, common)
    if not flags2:
        print("NO_LEVEL2_FLAG", file=sys.stderr)
        return 3
    level2_flag = flags2[-1]
    flags3, _ = probe("level3", level2_flag, 10230, common)
    if flags3:
        print(f"LEVEL3_FLAG={flags3[-1]}")
        return 0
    print("NO_LEVEL3_FLAG")
    return 4


if __name__ == "__main__":
    raise SystemExit(main())
