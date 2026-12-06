#!/usr/bin/env python3
import shutil
import subprocess

COMMANDS = [
    ["wg", "show", "interfaces"],
    ["wg", "show", "all", "endpoints"],
    ["wg", "show", "all", "allowed-ips"],
    ["wg", "show", "all", "latest-handshakes"],
]


def main() -> None:
    if not shutil.which("wg"):
        print("wg binary not found")
        return
    for cmd in COMMANDS:
        print("===", " ".join(cmd))
        p = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=10)
        print("returncode", p.returncode)
        if p.stdout:
            print(p.stdout)
        if p.stderr:
            print("stderr:", p.stderr)


if __name__ == "__main__":
    main()
