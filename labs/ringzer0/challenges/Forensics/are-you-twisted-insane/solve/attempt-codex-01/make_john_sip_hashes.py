#!/usr/bin/env python3
from pathlib import Path

CAPTURES = [
    ("10.0.75.166", "67.205.74.184", "133700", "montreal.voip.ms", "INVITE", "sip", "5145551337@montreal.voip.ms;transport=TCP", "", "1fdad2c4", "", "", "", "MD5", "ea5f206d267a1d04abc09b446b94d573"),
    ("10.0.75.166", "67.205.74.184", "133700", "montreal.voip.ms", "SUBSCRIBE", "sip", "133700@montreal.voip.ms;transport=TCP", "", "6c68b219", "", "", "", "MD5", "78e8382da353a085af1e2bcc66ab1c63"),
    ("10.0.75.166", "67.205.74.184", "133700", "montreal.voip.ms", "PUBLISH", "sip", "133700@montreal.voip.ms;transport=TCP", "", "46ce9bfc", "", "", "", "MD5", "c586c65710b4bb4de29aa8464eee5c5e"),
    ("10.0.75.166", "67.205.74.184", "133700", "montreal.voip.ms", "SUBSCRIBE", "sip", "133700@montreal.voip.ms;transport=TCP", "", "5b6e09f0", "", "", "", "MD5", "2ae705fe34f8572b90f67d5f0004915c"),
]

out = Path("solve/attempt-codex-01/john_sip_hashes.txt")
with out.open("w") as f:
    for i, fields in enumerate(CAPTURES, 1):
        f.write(f"cap{i}:$sip$*" + "*".join(fields) + "\n")
print(out)
