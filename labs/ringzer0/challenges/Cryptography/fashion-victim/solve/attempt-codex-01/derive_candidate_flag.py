#!/usr/bin/env python3
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
out = subprocess.check_output(["python3", str(ROOT / "solve.py")], text=True)
answer = None
for line in out.splitlines():
    if line.startswith("ANSWER:"):
        answer = line.split(":", 1)[1].strip()
        break
if not answer:
    raise SystemExit("solve.py did not emit ANSWER")

# RingZer0 low-point decoded-text challenges in the local queue commonly use
# FLAG- + the decoded answer with spaces removed. Platform still must confirm.
candidate = "FLAG-" + answer.replace(" ", "")
print(out, end="")
print(f"CANDIDATE_FLAG: {candidate}")
