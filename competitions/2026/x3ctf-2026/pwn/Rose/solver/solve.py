import argparse
import os
from pathlib import Path
from pwn import ELF, context, process, remote

CHALLENGE_NAME = "Rose"
CATEGORY = "pwn"
CHALLENGE_DIR = Path(__file__).resolve().parents[1] / "challenge"
BINARY_PATH = "rose"
LIBC_PATH = "libc.so.6"
HOST = "127.0.0.1"
PORT = 33713
REMOTE_URL = ""
LOCAL_URL = "http://127.0.0.1:31337"
ARCH = "amd64"
TRIAGE_JSON = CHALLENGE_DIR / "triage.json"


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--remote", metavar="HOST:PORT")
    parser.add_argument("--local", action="store_true")
    parser.add_argument("--url", default=REMOTE_URL)
    return parser.parse_args()


def connect(options):
    if options.remote:
        host, port_s = options.remote.rsplit(":", 1)
        return remote(host, int(port_s))
    if not options.local and HOST not in ("", "127.0.0.1", "localhost") and not BINARY_PATH:
        return remote(HOST, PORT)
    target = CHALLENGE_DIR / BINARY_PATH if BINARY_PATH else None
    env = dict(os.environ)
    if LIBC_PATH:
        libc_abs = CHALLENGE_DIR / LIBC_PATH
        if libc_abs.is_file():
            env["LD_PRELOAD"] = str(libc_abs)
    if target is not None and target.is_file():
        context.binary = ELF(str(target), checksec=False)
        return process([str(target)], env=env)
    return remote(HOST, PORT)


def solve(options):
    context.log_level = "info"
    if ARCH:
        context.arch = ARCH
    io = connect(options)
    io.interactive()


if __name__ == "__main__":
    solve(parse_args())