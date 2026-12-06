import argparse
from pathlib import Path
import requests

CHALLENGE_NAME = "Roast of the Month"
CATEGORY = "web"
CHALLENGE_DIR = Path(__file__).resolve().parents[1] / "challenge"
BINARY_PATH = ""
LIBC_PATH = ""
REMOTE_URL = "https://roast-of-the-month.tuctf.com/"
LOCAL_URL = "http://127.0.0.1:8000"
HOST = "127.0.0.1"
PORT = 1337
DETECTED_ROUTES = []
TRIAGE_JSON = CHALLENGE_DIR / "triage.json"


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", default="")
    parser.add_argument("--remote", metavar="HOST:PORT", default="")
    return parser.parse_args()


def resolve_target(options):
    if options.url:
        return options.url.rstrip("/")
    if options.remote:
        return f"http://{options.remote}".rstrip("/")
    if REMOTE_URL:
        return REMOTE_URL.rstrip("/")
    return LOCAL_URL.rstrip("/")


def solve(options):
    base_url = resolve_target(options)
    session = requests.Session()
    resp = session.get(base_url, timeout=15)
    print(f"status={resp.status_code} length={len(resp.content)}")


if __name__ == "__main__":
    solve(parse_args())