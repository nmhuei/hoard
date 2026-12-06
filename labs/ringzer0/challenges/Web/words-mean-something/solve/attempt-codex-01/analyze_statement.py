#!/usr/bin/env python3
import re
import string
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
readme = ROOT / "README.md"
text = readme.read_text()

quote = re.search(r"^> (.*)$", text, re.M | re.S)
if not quote:
    raise SystemExit("no quoted challenge statement found")

statement = quote.group(1).strip()
statement = re.sub(r"\n> ?", " ", statement)
words = re.findall(r"[A-Za-z]+", statement)
sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", statement) if s.strip()]

print(f"chars={len(statement)} words={len(words)} sentences={len(sentences)}")
print()

def letters_to_ascii(nums):
    out = []
    for n in nums:
        if 32 <= n <= 126:
            out.append(chr(n))
        else:
            out.append(".")
    return "".join(out)

print("[initials]")
initials = "".join(w[0] for w in words)
print(initials)
print("rot13:", initials.translate(str.maketrans(
    "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz",
    "NOPQRSTUVWXYZABCDEFGHIJKLMnopqrstuvwxyzabcdefghijklm",
)))
print()

print("[last letters]")
lasts = "".join(w[-1] for w in words)
print(lasts)
print()

print("[sentence initials / lasts]")
for i, s in enumerate(sentences, 1):
    ws = re.findall(r"[A-Za-z]+", s)
    print(i, len(ws), "".join(w[0] for w in ws), "".join(w[-1] for w in ws))
print()

print("[word lengths]")
lengths = [len(w) for w in words]
print(lengths)
for base in (26, 27):
    mapped = "".join(chr(ord("A") + ((n - 1) % 26)) for n in lengths if n)
    print(f"A1Z26 word-lengths mod {base}:", mapped)
print("ascii lengths direct:", letters_to_ascii(lengths))
print()

print("[first letters by every n]")
for n in range(2, 12):
    s = "".join(words[i][0] for i in range(n - 1, len(words), n))
    if len(s) >= 4:
        print(n, s)
print()

print("[acrostic grid widths]")
for width in range(4, 17):
    rows = [words[i:i + width] for i in range(0, len(words), width)]
    cols = []
    for c in range(width):
        cols.append("".join(row[c][0] for row in rows if c < len(row)))
    interesting = [c for c in cols if re.search(r"flag|key|pass|word|rz|ring", c, re.I)]
    if interesting:
        print("width", width, interesting)
print()

print("[capitalization / punctuation]")
print("caps:", "".join(ch for ch in statement if ch in string.ascii_uppercase))
print("punct:", "".join(ch for ch in statement if ch in string.punctuation))
