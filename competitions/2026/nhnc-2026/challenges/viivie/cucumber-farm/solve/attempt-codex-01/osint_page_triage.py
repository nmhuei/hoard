#!/usr/bin/env python3
"""Triage saved profile pages from osint_username_profiles.py."""

from __future__ import annotations

import html
import json
import re
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parent
PAGES = OUT / "osint_profile_pages"

FLAG_RE = re.compile(r"\b(?:NHNC|grey)\{[^}\r\n]{1,160}\}", re.I)
TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.I | re.S)
WORD_RE = re.compile(r"[A-Za-z0-9_./:@+-]{4,80}")
URL_RE = re.compile(r"https?://[^\s\"'<>]+", re.I)

CLUES = [
    "NHNC",
    "grey{",
    "flag",
    "cucumber",
    "mutsumi",
    "wakaba",
    "teagod",
    "secret",
    "redeem",
    "ctf",
    "viivie",
    "itsneversun",
    "stu990450",
    "shin",
    "Bang Dream",
    "Ave Mujica",
    "MyGO",
]

GENERIC_TITLES = [
    "Sign Up - Replit",
    "Twitch",
    "TikTok - Make Your Day",
    "Steam Community :: Error",
    "Bluesky",
    "Link in bio tool:",
    "Page not found",
    "User Not Found",
    "Not Found",
]


def strip_html(raw: str) -> str:
    raw = re.sub(r"(?is)<script.*?</script>|<style.*?</style>", " ", raw)
    raw = re.sub(r"(?s)<[^>]+>", " ", raw)
    raw = html.unescape(raw)
    return re.sub(r"\s+", " ", raw).strip()


def title(raw: str) -> str:
    m = TITLE_RE.search(raw)
    if not m:
        return ""
    return re.sub(r"\s+", " ", html.unescape(m.group(1))).strip()


def context(text: str, needle: str, span: int = 160) -> list[str]:
    out = []
    low = text.lower()
    start = 0
    nlow = needle.lower()
    while len(out) < 5:
        idx = low.find(nlow, start)
        if idx < 0:
            break
        a = max(0, idx - span)
        b = min(len(text), idx + len(needle) + span)
        out.append(text[a:b])
        start = idx + len(needle)
    return out


def main() -> None:
    rows = []
    token_counter: Counter[str] = Counter()
    for path in sorted(PAGES.glob("*.html")):
        raw = path.read_text(encoding="utf-8", errors="replace")
        text = strip_html(raw)
        ttl = title(raw)
        flags = FLAG_RE.findall(text)
        clue_hits = [c for c in CLUES if c.lower() in text.lower()]
        generic = any(g.lower() in ttl.lower() for g in GENERIC_TITLES)
        interesting = bool(flags) or (bool(clue_hits) and not generic)
        if "bahamut-home_stu990450" in path.name or "plurk_stu990450" in path.name:
            interesting = True
        for word in WORD_RE.findall(text[:50_000]):
            lw = word.lower().strip(".,:;!?)(")
            if any(k in lw for k in ("mutsumi", "cucumber", "viivie", "itsneversun", "teagod", "nhnc", "grey", "secret", "flag", "stu990450")):
                token_counter[lw] += 1
        row = {
            "file": str(path.relative_to(OUT)),
            "title": ttl,
            "generic_title": generic,
            "flags": flags,
            "clue_hits": clue_hits,
            "interesting": interesting,
            "urls": sorted(set(URL_RE.findall(raw)))[:25],
            "contexts": {c: context(text, c) for c in clue_hits[:8]},
        }
        rows.append(row)

    (OUT / "osint_page_triage.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# Saved public profile page triage", ""]
    interesting_rows = [r for r in rows if r["interesting"]]
    lines.append(f"Saved pages: {len(rows)}")
    lines.append(f"Interesting after generic-page filtering: {len(interesting_rows)}")
    lines.append("")
    for r in interesting_rows:
        lines.append(f"- `{r['file']}` title={r['title']!r} clues={r['clue_hits']} flags={r['flags']}")
        for clue, ctxs in r["contexts"].items():
            for ctx in ctxs[:2]:
                lines.append(f"  - {clue}: {ctx[:260]}")
        for url in r["urls"][:6]:
            if any(s in url.lower() for s in ("gamer", "plurk", "viivie", "mutsumi", "cucumber", "ctf", "nhnc")):
                lines.append(f"  - url: {url}")
    lines.append("")
    lines.append("## Extracted clue-like tokens")
    for tok, count in token_counter.most_common(200):
        lines.append(f"- `{tok}` x{count}")
    (OUT / "osint_page_triage.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (OUT / "osint_clue_tokens.txt").write_text("\n".join(tok for tok, _ in token_counter.most_common()) + "\n", encoding="utf-8")
    print(f"Wrote {OUT / 'osint_page_triage.json'}")
    print(f"Wrote {OUT / 'osint_page_triage.md'}")
    print(f"Wrote {OUT / 'osint_clue_tokens.txt'}")
    print(f"Interesting rows: {len(interesting_rows)}")
    for r in interesting_rows[:20]:
        print(f"{r['file']}: {r['title']} clues={r['clue_hits']} flags={r['flags']}")


if __name__ == "__main__":
    main()
