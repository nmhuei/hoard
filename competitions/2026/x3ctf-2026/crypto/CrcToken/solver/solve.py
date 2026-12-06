import argparse
import hashlib
import math
from pathlib import Path
import socket

CHALLENGE_NAME = "CrcToken"
CATEGORY = "crypto"
CHALLENGE_DIR = Path(__file__).resolve().parents[1] / "challenge"
BINARY_PATH = ""
LIBC_PATH = ""
HOST = "127.0.0.1"
PORT = 8000
REMOTE_URL = "http://127.0.0.1:41703/"
LOCAL_URL = "http://127.0.0.1:8000"
CRYPTO_PRIMITIVES = []
DETECTED_PARAMS = []
TRIAGE_JSON = CHALLENGE_DIR / "triage.json"


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--remote", metavar="HOST:PORT", default="")
    parser.add_argument("--url", default=REMOTE_URL)
    return parser.parse_args()


def solve(options):
    target_host = HOST
    target_port = PORT
    if options.remote:
        target_host, port_s = options.remote.rsplit(":", 1)
        target_port = int(port_s)
    print(
        f"challenge={CHALLENGE_NAME} host={target_host} port={target_port} "
        f"primitives={CRYPTO_PRIMITIVES}"
    )


if __name__ == "__main__":
    solve(parse_args())