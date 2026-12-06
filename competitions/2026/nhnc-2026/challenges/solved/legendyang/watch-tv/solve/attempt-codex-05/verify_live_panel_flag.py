#!/usr/bin/env python3
import json
import re
import secrets
import urllib.request
from pathlib import Path


ATTEMPT = Path("/Users/jeromequeck/CTF/competitions/nhnc-2026/challenges/legendyang/watch-tv/solve/attempt-codex-05")
REPORT = ATTEMPT / "live_description_ssrf" / "report.json"
OUT = ATTEMPT / "verify_live_panel_flag.out"


def main():
    report = json.loads(REPORT.read_text(encoding="utf-8"))
    panel = report["panel_url"].rstrip("/")
    nonce = "codex05-" + secrets.token_hex(8)
    body = urllib.request.urlopen(panel + "/", timeout=20).read().decode("utf-8", "replace")
    flags = re.findall(r"NHNC\{[^}]+\}|grey\{[^}]+\}", body)
    result = {
        "nonce": nonce,
        "panel_url": panel,
        "flags": flags,
        "body_prefix": body[:1000],
    }
    OUT.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
