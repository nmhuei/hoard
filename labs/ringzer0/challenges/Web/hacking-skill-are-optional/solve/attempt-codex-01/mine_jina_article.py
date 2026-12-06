#!/usr/bin/env python3
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent
FILES = [BASE / "search_cache_probe" / "12.txt", BASE / "search_cache_probe" / "13.txt"]


def main():
    for path in FILES:
        text = path.read_text(errors="replace")
        print(f"FILE={path} bytes={path.stat().st_size}")
        print("TITLE_LINES")
        for line in text.splitlines()[:80]:
            if line.strip():
                print(line[:240])
        print("KEY_SNIPPETS")
        for word in ["63", "default", "stolen", "password", "credentials", "privileged", "admin", "APT", "hacking", "Cyber Essentials"]:
            seen = set()
            for m in re.finditer(re.escape(word), text, re.I):
                s = re.sub(r"\s+", " ", text[max(0, m.start()-220):m.end()+320]).strip()
                if s not in seen:
                    seen.add(s)
                    print(f"[{word}] {s[:650]}")
                if len(seen) >= 6:
                    break
        print("CANDIDATE_WORDS")
        # Pull short standalone phrases likely to be answer/password candidates.
        for pat in [
            r"\*\*([^*]{4,80})\*\*",
            r"\[([A-Za-z][A-Za-z0-9 &'/.-]{4,80})\]\(",
            r"\b(?:admin|administrator|root|password|default|stolen|credentials|CyberEssentials|Cyber Essentials|access control|privileged accounts)\b",
        ]:
            vals = []
            for m in re.finditer(pat, text, re.I):
                v = (m.group(1) if m.lastindex else m.group(0)).strip()
                if v not in vals:
                    vals.append(v)
            for v in vals[:80]:
                print(v)


if __name__ == "__main__":
    main()
