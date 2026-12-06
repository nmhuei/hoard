#!/usr/bin/env python3
import os
import sys
import time

import pexpect

HOST = "challenges.ringzer0ctf.com"
PORT = "10183"
USER = "pwnage_x86_64"
PASS = "m86e99Q230W701L"

COMMANDS = r"""
set -euo pipefail
echo __BEGIN_RECON__
echo "=== id ==="; id
echo "=== uname ==="; uname -a
echo "=== pwd ==="; pwd
echo "=== home listing ==="; ls -la
echo "=== binary candidates ==="
for f in chal_sploit02 ./chal_sploit02 /home/pwnage_x86_64/chal_sploit02; do
  if [ -e "$f" ]; then
    echo "--- $f ---"
    ls -l "$f"
    file "$f" || true
    stat "$f" || true
  fi
done
echo "=== nearby files ==="
find . -maxdepth 3 -type f -printf "%m %u %g %s %p\n" 2>/dev/null | sort || true
echo "=== dirs ==="
find . -maxdepth 2 -type d -printf "%m %u %g %p\n" 2>/dev/null | sort || true
echo "=== strings head ==="
if [ -e ./chal_sploit02 ]; then strings -a ./chal_sploit02 | head -160; fi
echo __END_RECON__
"""


def main() -> int:
    log_path = os.path.join(os.path.dirname(__file__), "remote_recon_pexpect.out")
    cmd = [
        "ssh",
        "-tt",
        "-o",
        "StrictHostKeyChecking=no",
        "-o",
        "UserKnownHostsFile=/tmp/rz_known_hosts",
        "-o",
        "PreferredAuthentications=password",
        "-o",
        "PubkeyAuthentication=no",
        "-p",
        PORT,
        f"{USER}@{HOST}",
    ]
    child = pexpect.spawn(cmd[0], cmd[1:], encoding="utf-8", timeout=30)
    with open(log_path, "w", encoding="utf-8") as log:
        child.logfile_read = log
        while True:
            idx = child.expect(
                [
                    r"(?i)are you sure you want to continue connecting",
                    r"(?i)password:",
                    r"[$#>] ",
                    r"Permission denied",
                    pexpect.EOF,
                    pexpect.TIMEOUT,
                ]
            )
            if idx == 0:
                child.sendline("yes")
            elif idx == 1:
                child.sendline(PASS)
            elif idx == 2:
                break
            elif idx == 3:
                print("permission denied", file=sys.stderr)
                return 2
            elif idx == 4:
                print("ssh ended before prompt", file=sys.stderr)
                return 3
            else:
                print("timeout before prompt", file=sys.stderr)
                return 4

        child.sendline("bash -s <<'REMOTE_EOF'\n" + COMMANDS + "\nREMOTE_EOF")
        child.expect("__END_RECON__", timeout=60)
        time.sleep(0.5)
        child.sendline("exit")
        child.expect(pexpect.EOF, timeout=10)

    print(log_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
