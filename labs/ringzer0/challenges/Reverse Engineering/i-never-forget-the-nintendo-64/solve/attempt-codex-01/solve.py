#!/usr/bin/env python3
import os
import re
import stat
import subprocess


BIN = "extracted/922cb8ea8a0ef26b7cd18388b10fd70d"
A = 0x2398ABF2
B = 0x4BDBEDFA


def main() -> None:
    password = A + B
    first = password + 0x539
    expected = f"FLAG-{first:x}{password:d}"

    mode = os.stat(BIN).st_mode
    os.chmod(BIN, mode | stat.S_IXUSR)
    proc = subprocess.run(
        [f"./{BIN}"],
        input=f"{password}\n",
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    match = re.search(r"FLAG-[^\s]+", proc.stdout)
    if not match:
        raise SystemExit(f"flag not found in output: {proc.stdout!r} stderr={proc.stderr!r}")
    flag = match.group(0)
    if flag != expected:
        raise SystemExit(f"derived {expected}, binary emitted {flag}")
    print(flag)


if __name__ == "__main__":
    main()
