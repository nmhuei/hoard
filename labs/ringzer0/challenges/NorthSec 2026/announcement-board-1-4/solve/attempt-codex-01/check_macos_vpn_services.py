#!/usr/bin/env python3
import subprocess

COMMANDS = [
    ["scutil", "--nc", "list"],
    ["networksetup", "-listallnetworkservices"],
    ["ifconfig"],
    ["netstat", "-rn", "-f", "inet"],
]


def main() -> None:
    for cmd in COMMANDS:
        print("===", " ".join(cmd))
        try:
            p = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=15)
        except Exception as exc:
            print("ERR", repr(exc))
            continue
        print("returncode", p.returncode)
        text = (p.stdout + ("\nstderr:\n" + p.stderr if p.stderr else ""))
        for line in text.splitlines():
            low = line.lower()
            if any(term in low for term in ["ring", "spawn", "wire", "wg", "utun", "100.", "10.", "172."]):
                print(line)


if __name__ == "__main__":
    main()
