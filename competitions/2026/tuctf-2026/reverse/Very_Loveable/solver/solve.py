import argparse
from pathlib import Path

CHALLENGE_NAME = "Very Loveable"
CATEGORY = "reverse"
CHALLENGE_DIR = Path(__file__).resolve().parents[1] / "challenge"
BINARY_PATH = "very-loveable.exe"
LIBC_PATH = ""
REMOTE_URL = ""
LOCAL_URL = "http://127.0.0.1:8000"
HOST = "127.0.0.1"
PORT = 1337
BINARY_FORMAT = "pe"
ARCH = "amd64"
TRIAGE_JSON = CHALLENGE_DIR / "triage.json"


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--remote", metavar="HOST:PORT", default="")
    parser.add_argument("--url", default=REMOTE_URL)
    return parser.parse_args()


def solve(options):
    binary = CHALLENGE_DIR / BINARY_PATH if BINARY_PATH else None
    exists = binary.is_file() if binary is not None else False
    print(
        f"challenge={CHALLENGE_NAME} binary={BINARY_PATH} exists={exists} "
        f"format={BINARY_FORMAT} arch={ARCH}"
    )


if __name__ == "__main__":
    solve(parse_args())