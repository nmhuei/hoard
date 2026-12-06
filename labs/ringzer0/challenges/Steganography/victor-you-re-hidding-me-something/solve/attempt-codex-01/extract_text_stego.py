#!/usr/bin/env python3
import re
import unicodedata
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
readme = ROOT / "README.md"
text = readme.read_text(encoding="utf-8")

quote = re.search(r"^> (.*)$", text, re.M).group(1)

print("QUOTE:")
print(quote)
print()

words = re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿ']+", quote)
caps = [w for w in words if w[:1].isupper()]
print("CAPITALIZED WORDS:")
for i, w in enumerate(caps, 1):
    print(f"{i:02d} {w} -> {w[0]}")
print("CAP_INITIALS:", "".join(w[0] for w in caps))
print()

ascii_initials = "".join(
    unicodedata.normalize("NFKD", w[0]).encode("ascii", "ignore").decode()
    for w in caps
)
print("CAP_INITIALS_ASCII:", ascii_initials)
print()

sentences = re.split(r"(?<=[.!?])\s+", quote)
print("SENTENCE_INITIALS:", "".join(s.lstrip()[0] for s in sentences if s.strip()))
print("SENTENCES:")
for i, s in enumerate(sentences, 1):
    print(f"{i:02d}: {s}")
print()

print("FIRST LETTERS BY WORD GROUPS:")
for n in range(2, 16):
    initials = "".join(w[0] for w in words[:n])
    print(f"{n:02d}: {initials}")

