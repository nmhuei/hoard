#!/usr/bin/env python3
"""Bounded public username/profile enumeration for cucumber-farm.

This is intentionally read-only and small. It checks public profile URLs for
handles derived from the prompt/Bahamut source and records only summaries plus
candidate pages that look like real profiles.
"""

from __future__ import annotations

import html
import json
import re
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

OUT = Path(__file__).resolve().parent
PAGES = OUT / "osint_profile_pages"
PAGES.mkdir(exist_ok=True)

USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
)

HANDLES = [
    "viivie",
    "viivieshark",
    "viivie_shark",
    "viivie-shark",
    "itsneversun",
    "its-never-sun",
    "its_never_sun",
    "stu990450",
    "stu990450shin",
    "shin990450",
    "wakabamutsumi",
    "wakaba_mutsumi",
    "mutsumiwakaba",
    "mutsumi_wakaba",
]

TEMPLATES = [
    ("hackmd", "https://hackmd.io/@{u}"),
    ("medium", "https://medium.com/@{u}"),
    ("devto", "https://dev.to/{u}"),
    ("zenn", "https://zenn.dev/{u}"),
    ("qiita", "https://qiita.com/{u}"),
    ("speakerdeck", "https://speakerdeck.com/{u}"),
    ("slides", "https://slides.com/{u}"),
    ("gist", "https://gist.github.com/{u}"),
    ("codepen", "https://codepen.io/{u}"),
    ("replit", "https://replit.com/@{u}"),
    ("itch", "https://{u}.itch.io/"),
    ("linktree", "https://linktr.ee/{u}"),
    ("aboutme", "https://about.me/{u}"),
    ("bento", "https://bento.me/{u}"),
    ("kofi", "https://ko-fi.com/{u}"),
    ("buymeacoffee", "https://www.buymeacoffee.com/{u}"),
    ("plurk", "https://www.plurk.com/{u}"),
    ("bahamut-home", "https://home.gamer.com.tw/homeindex.php?owner={u}"),
    ("youtube-handle", "https://www.youtube.com/@{u}"),
    ("twitch", "https://www.twitch.tv/{u}"),
    ("tiktok", "https://www.tiktok.com/@{u}"),
    ("steam", "https://steamcommunity.com/id/{u}"),
    ("osu", "https://osu.ppy.sh/users/{u}"),
    ("soundcloud", "https://soundcloud.com/{u}"),
    ("vimeo", "https://vimeo.com/{u}"),
    ("bsky", "https://bsky.app/profile/{u}.bsky.social"),
    ("mastodon", "https://mastodon.social/@{u}"),
]

FLAG_RE = re.compile(r"\b(?:NHNC|grey)\{[^}\r\n]{1,160}\}")
TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.I | re.S)
LINK_RE = re.compile(r'href=["\']([^"\']+)["\']', re.I)
WORD_RE = re.compile(r"[A-Za-z0-9_./:@+-]{4,80}")

KEYWORDS = [
    "cucumber",
    "mutsumi",
    "wakaba",
    "mygo",
    "ave mujica",
    "bang dream",
    "bangdream",
    "nhnc",
    "no hack",
    "teagod",
    "ctf",
    "flag",
    "secret",
    "redeem",
    "itsneversun",
    "viivie",
]

NOT_FOUND_MARKERS = [
    "not found",
    "page not found",
    "profile not found",
    "user not found",
    "404",
    "doesn't exist",
    "does not exist",
    "couldn't find",
    "this account is private",
    "this account doesn't exist",
]


def safe_name(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", s)[:120]


def clean_text(raw: bytes) -> str:
    text = raw[:250_000].decode("utf-8", "replace")
    text = re.sub(r"(?is)<script.*?</script>|<style.*?</style>", " ", text)
    text = re.sub(r"(?s)<[^>]+>", " ", text)
    text = html.unescape(text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def fetch(url: str) -> tuple[int | None, str, bytes, str]:
    req = Request(url, headers={"User-Agent": USER_AGENT, "Accept": "text/html,*/*"})
    try:
        with urlopen(req, timeout=10) as resp:
            body = resp.read(300_000)
            return resp.status, resp.geturl(), body, ""
    except HTTPError as exc:
        body = exc.read(80_000)
        return exc.code, exc.geturl(), body, ""
    except (URLError, TimeoutError, OSError) as exc:
        return None, url, b"", repr(exc)


def title_of(body: bytes) -> str:
    m = TITLE_RE.search(body.decode("utf-8", "replace")[:80_000])
    if not m:
        return ""
    return re.sub(r"\s+", " ", html.unescape(m.group(1))).strip()


def likely_profile(status: int | None, title: str, text: str, handle: str) -> bool:
    if status is None or status >= 500:
        return False
    hay = f"{title}\n{text[:5000]}".lower()
    if status == 404:
        return False
    if any(marker in hay for marker in NOT_FOUND_MARKERS):
        # Some real profiles mention 404 in links, so require no handle mention too.
        if handle.lower() not in hay:
            return False
    if status in (401, 403):
        # Keep blocked pages only if the platform reflects the exact handle.
        return handle.lower() in hay
    return status < 400


def extract_links(body: bytes) -> list[str]:
    text = body.decode("utf-8", "replace")[:160_000]
    links = []
    for m in LINK_RE.finditer(text):
        link = html.unescape(m.group(1))
        if any(s in link.lower() for s in ("viivie", "itsneversun", "stu990450", "mutsumi", "cucumber", "nhnc", "ctf")):
            links.append(link)
    return sorted(set(links))[:30]


def main() -> None:
    results = []
    corpus_words: set[str] = set()
    for handle in HANDLES:
        for site, tmpl in TEMPLATES:
            url = tmpl.format(u=quote(handle, safe=""))
            status, final_url, body, err = fetch(url)
            title = title_of(body)
            text = clean_text(body)
            lower = text.lower()
            flags = FLAG_RE.findall(text)
            keywords = [k for k in KEYWORDS if k in lower]
            exists = likely_profile(status, title, text, handle)
            entry = {
                "handle": handle,
                "site": site,
                "url": url,
                "status": status,
                "final_url": final_url,
                "title": title,
                "likely_profile": exists,
                "keywords": keywords,
                "flags": flags,
                "links": extract_links(body) if exists or flags or keywords else [],
                "error": err,
            }
            if exists or flags or keywords:
                page_name = safe_name(f"{site}_{handle}.html")
                (PAGES / page_name).write_bytes(body)
                entry["saved_page"] = str(PAGES.name + "/" + page_name)
                for word in WORD_RE.findall(clean_text(body)[:25_000]):
                    if any(k in word.lower() for k in ("viivie", "mutsumi", "cucumber", "secret", "flag", "nhnc", "grey", "teagod", "itsneversun")):
                        corpus_words.add(word)
            results.append(entry)
            print(
                f"{site:14s} {handle:16s} status={str(status):>4s} "
                f"exists={exists!s:5s} kw={','.join(keywords)[:40]} title={title[:70]}"
            )
            time.sleep(0.18)

    out_json = OUT / "osint_username_profiles.json"
    out_md = OUT / "osint_username_profiles_summary.md"
    out_corpus = OUT / "osint_identity_corpus.txt"
    out_json.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    interesting = [r for r in results if r["likely_profile"] or r["flags"] or r["keywords"]]
    lines = [
        "# OSINT username/profile enumeration summary",
        "",
        f"Checked {len(results)} profile URLs across {len(HANDLES)} handles and {len(TEMPLATES)} public surfaces.",
        f"Interesting/profile-like rows: {len(interesting)}.",
        "",
    ]
    for r in interesting:
        lines.append(
            f"- `{r['site']}` `{r['handle']}` status={r['status']} profile={r['likely_profile']} "
            f"title={r['title']!r} keywords={r['keywords']} flags={r['flags']} url={r['final_url']}"
        )
        if r.get("links"):
            for link in r["links"][:8]:
                lines.append(f"  - link: {link}")
        if r.get("saved_page"):
            lines.append(f"  - saved: `{r['saved_page']}`")
    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    out_corpus.write_text("\n".join(sorted(corpus_words)) + "\n", encoding="utf-8")
    print(f"\nWrote {out_json}")
    print(f"Wrote {out_md}")
    print(f"Wrote {out_corpus} with {len(corpus_words)} words")


if __name__ == "__main__":
    main()
