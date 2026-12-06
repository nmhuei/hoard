#!/usr/bin/env python3
from pathlib import Path
import re

p = Path("/work/competitions/ringzer0/SUBMIT-QUEUE.md")
data = p.read_text(errors="ignore")
print("exists", p.exists(), "len", len(data))
print(repr(data[:500]))
print("simple", re.findall(r"FLAG-[A-Za-z0-9_-]+", data)[:10])
print("broad", re.findall(r"FLAG-\\S+", data)[:10])
