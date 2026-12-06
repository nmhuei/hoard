#!/usr/bin/env python3
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
text = (HERE / "public_evidence.txt").read_text(errors="replace")

hits = re.findall(r"\bFlag-[0-9a-f]{32}\b", text)
if not hits:
    raise SystemExit("no candidate found in evidence")

flag, count = Counter(hits).most_common(1)[0]
if count < 2:
    raise SystemExit("candidate not independently corroborated")

print(flag)
