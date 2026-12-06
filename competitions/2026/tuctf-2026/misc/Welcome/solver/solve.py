import argparse
from pathlib import Path

CHALLENGE_NAME = "Welcome"
CATEGORY = "misc"
CHALLENGE_DIR = Path(__file__).resolve().parents[1] / "challenge"
BINARY_PATH = ""
LIBC_PATH = ""
REMOTE_URL = "https://tuctf.com/rules/"
LOCAL_URL = "http://127.0.0.1:8000"
HOST = "127.0.0.1"
PORT = 1337
TRIAGE_JSON = CHALLENGE_DIR / "triage.json"


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--remote", metavar="HOST:PORT", default="")
    parser.add_argument("--url", default=REMOTE_URL)
    return parser.parse_args()


def solve(options):
    print(f"challenge={CHALLENGE_NAME} category={CATEGORY} dir={CHALLENGE_DIR}")


if __name__ == "__main__":
    solve(parse_args())