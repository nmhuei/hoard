#!/usr/bin/env python3
from bs4 import BeautifulSoup
from pathlib import Path
import re

html = Path("handout/index.php").read_text()
soup = BeautifulSoup(html, "html.parser")
paras = [p.get_text(" ", strip=True) for p in soup.find_all("p")]
for i, p in enumerate(paras, 1):
    words = re.findall(r"[A-Za-z']+", p)
    print("==", i, p)
    print("first letters:", "".join(w[0] for w in words))
    print("last letters :", "".join(w[-1] for w in words))
    print("word lengths :", " ".join(map(str, map(len, words))))
print("sentence initials:", "".join(s.strip()[0] for p in paras for s in re.split(r"[.!?]+", p) if s.strip()))
