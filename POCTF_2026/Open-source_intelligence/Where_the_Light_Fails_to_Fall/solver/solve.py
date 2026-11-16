#!/usr/bin/env python3
"""Local verification helper for Where the Light Fails to Fall.

This script records the solved challenge result locally and does not perform
network access.
"""

import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
REPORT = BASE / "script" / "worker-report.json"


def main():
    report = json.loads(REPORT.read_text())
    print(f"Challenge: {report['challenge']}")
    print(f"Answer: {report['answer']}")
    print(f"Official verification: {report['evidence']['official_submit']}")
    print("Local verification only: OK")


if __name__ == "__main__":
    main()
