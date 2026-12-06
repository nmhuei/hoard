#!/usr/bin/env python3
"""
Public OSINT probe for the Denny lead.

This script only fetches public text/metadata from likely Denny-controlled
sites and GitHub API endpoints. It does not execute downloaded code.
"""

from __future__ import annotations

import base64
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "denny_probe"
RAW = OUT / "raw"
TEXT = OUT / "text"
for path in (OUT, RAW, TEXT):
    path.mkdir(parents=True, exist_ok=True)

UA = "Mozilla/5.0 guessy-ctf-osint/attempt-codex-02"
TIMEOUT = 15
KEYWORDS = [
    "NHNC",
    "Guessy",
    "GUESSY",
    "guess",
    "flag",
    "birthday",
    "birth",
    "secret",
    "passcode",
    "password",
    "denny",
    "200897",
    "2008",
    "17yyyyy",
    "吳典哲",
    "典哲",
]
TEXT_EXTS = {
    ".astro",
    ".css",
    ".csv",
    ".html",
    ".js",
    ".json",
    ".jsx",
    ".md",
    ".mjs",
    ".py",
    ".rss",
    ".svg",
    ".ts",
    ".tsx",
    ".txt",
    ".xml",
    ".yml",
    ".yaml",
}
FLAG_RE = re.compile(r"(?:NHNC|GUESSY|Guessy|FLAG)\{[^}\r\n]{1,160}\}")
DATEISH_RE = re.compile(
    r"(?<!\d)(?:20(?:07|08)[-/._]?(?:0?[1-9]|1[0-2])[-/._]?(?:0?[1-9]|[12]\d|3[01])|"
    r"(?:0?[1-9]|1[0-2])[-/._]?(?:0?[1-9]|[12]\d|3[01])[-/._]?20(?:07|08)|"
    r"(?:97|96|95)[-/._]?(?:0?[1-9]|1[0-2])[-/._]?(?:0?[1-9]|[12]\d|3[01])|"
    r"200897|17yyyyy)(?!\d)",
    re.I,
)


def safe_name(value: str) -> str:
    value = value.replace("https://", "https_").replace("http://", "http_")
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", value).strip("_")[:180] or "root"


def fetch(url: str, *, accept: str = "*/*") -> tuple[int | None, bytes, dict[str, str], str | None]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": UA,
            "Accept": accept,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            return r.status, r.read(), dict(r.headers), None
    except urllib.error.HTTPError as e:
        body = e.read()[:200_000]
        return e.code, body, dict(e.headers), None
    except Exception as e:  # noqa: BLE001 - record probe failures
        return None, b"", {}, repr(e)


def save_fetch(url: str, body: bytes, meta: dict[str, object]) -> Path:
    stem = safe_name(url)
    raw_path = RAW / f"{stem}.bin"
    meta_path = RAW / f"{stem}.meta.json"
    raw_path.write_bytes(body)
    meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    ctype = str(meta.get("content_type", ""))
    if body and (
        "text/" in ctype
        or "json" in ctype
        or "xml" in ctype
        or url.endswith((".js", ".css", ".html", ".txt", ".xml", ".json", ".md"))
    ):
        try:
            text = body.decode("utf-8")
        except UnicodeDecodeError:
            text = body.decode("utf-8", "replace")
        (TEXT / f"{stem}.txt").write_text(text, encoding="utf-8")
    return raw_path


def fetch_and_save(url: str) -> dict[str, object]:
    status, body, headers, error = fetch(url)
    meta = {
        "url": url,
        "status": status,
        "error": error,
        "content_type": headers.get("Content-Type", ""),
        "location": headers.get("Location", ""),
        "length": len(body),
    }
    save_fetch(url, body, meta)
    time.sleep(0.25)
    return {"meta": meta, "body": body}


def as_text(body: bytes) -> str:
    try:
        return body.decode("utf-8")
    except UnicodeDecodeError:
        return body.decode("utf-8", "replace")


def extract_links(base: str, text: str) -> set[str]:
    found: set[str] = set()
    for m in re.finditer(r"""(?:href|src)=["']([^"'#]+)["']""", text, re.I):
        found.add(urllib.parse.urljoin(base, m.group(1)))
    for m in re.finditer(r"""["'](/[^"'<>\\ ]+\.(?:js|css|json|xml|txt|html|png|jpg|jpeg|webp|svg))["']""", text, re.I):
        found.add(urllib.parse.urljoin(base, m.group(1)))
    for m in re.finditer(r"""https?://[A-Za-z0-9._~:/?#\[\]@!$&'()*+,;=%-]+""", text):
        found.add(m.group(0).rstrip(").,;\"'"))
    return found


def gh(path: str) -> dict[str, object] | list[object] | None:
    url = f"https://api.github.com{path}"
    status, body, headers, error = fetch(url, accept="application/vnd.github+json")
    meta = {
        "url": url,
        "status": status,
        "error": error,
        "content_type": headers.get("Content-Type", ""),
        "remaining": headers.get("X-RateLimit-Remaining", ""),
        "length": len(body),
    }
    save_fetch(url, body, meta)
    if status and 200 <= status < 300 and body:
        return json.loads(as_text(body))
    return None


def save_text_from_github(owner: str, repo: str, branch: str, path: str) -> None:
    raw_url = f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{urllib.parse.quote(path)}"
    status, body, headers, error = fetch(raw_url)
    meta = {
        "url": raw_url,
        "status": status,
        "error": error,
        "content_type": headers.get("Content-Type", ""),
        "length": len(body),
        "repo": repo,
        "path": path,
    }
    save_fetch(raw_url, body[:1_000_000], meta)


def scan_text_files() -> list[dict[str, object]]:
    hits: list[dict[str, object]] = []
    for path in sorted(TEXT.glob("*.txt")):
        text = path.read_text(encoding="utf-8", errors="replace")
        rel = str(path.relative_to(ROOT))
        for m in FLAG_RE.finditer(text):
            hits.append({"kind": "flag_like", "file": rel, "match": m.group(0)})
        for kw in KEYWORDS:
            idx = text.lower().find(kw.lower())
            if idx != -1:
                snippet = text[max(0, idx - 120) : idx + 240].replace("\n", "\\n")
                hits.append({"kind": "keyword", "file": rel, "keyword": kw, "snippet": snippet})
        for m in DATEISH_RE.finditer(text):
            hits.append({"kind": "dateish", "file": rel, "match": m.group(0)})
    return hits


def main() -> int:
    summary: dict[str, object] = {"site_fetches": [], "github": {}, "wayback": {}, "hits": []}

    seed_urls = [
        "https://denny.li/",
        "https://denny.li/about",
        "https://denny.li/about/",
        "https://denny.li/robots.txt",
        "https://denny.li/sitemap.xml",
        "https://denny.li/feed.xml",
        "https://denny.li/rss.xml",
        "https://denny.li/atom.xml",
        "https://denny.li/search.xml",
        "https://denny.li/content.json",
        "https://denny.li/guess",
        "https://denny.li/guessy",
        "https://denny.li/secret",
        "https://denny.li/birthday",
        "https://denny.li/NHNC",
        "https://denny.li/nhnc",
        "https://denny.li/ctf",
        "https://denny200897.github.io/",
        "https://denny200897.github.io/robots.txt",
        "https://denny200897.github.io/sitemap.xml",
    ]

    queue = list(dict.fromkeys(seed_urls))
    seen: set[str] = set()
    for url in queue:
        if url in seen:
            continue
        seen.add(url)
        result = fetch_and_save(url)
        summary["site_fetches"].append(result["meta"])
        body = result["body"]
        ctype = str(result["meta"].get("content_type", ""))
        if body and ("text" in ctype or "html" in ctype or "javascript" in ctype or "xml" in ctype or "json" in ctype):
            text = as_text(body)
            for link in sorted(extract_links(url, text)):
                parsed = urllib.parse.urlparse(link)
                if parsed.netloc in {"denny.li", "www.denny.li", "denny200897.github.io"}:
                    if len(seen) + len(queue) < 220:
                        queue.append(link)

    user = gh("/users/denny200897")
    repos = gh("/users/denny200897/repos?per_page=100&type=owner&sort=updated")
    summary["github"]["user"] = user
    summary["github"]["repos_seen"] = []
    if isinstance(repos, list):
        for repo in repos:
            if not isinstance(repo, dict):
                continue
            name = str(repo.get("name", ""))
            summary["github"]["repos_seen"].append(
                {
                    "name": name,
                    "description": repo.get("description"),
                    "homepage": repo.get("homepage"),
                    "updated_at": repo.get("updated_at"),
                    "pushed_at": repo.get("pushed_at"),
                    "default_branch": repo.get("default_branch"),
                }
            )
            if any(token in name.lower() for token in ["blog", "denny", "ctf", "secret", "web", "2026"]):
                branch = str(repo.get("default_branch") or "main")
                tree = gh(f"/repos/denny200897/{name}/git/trees/{branch}?recursive=1")
                commits = gh(f"/repos/denny200897/{name}/commits?per_page=30")
                summary["github"][f"{name}_commits"] = commits if isinstance(commits, list) else []
                if isinstance(tree, dict):
                    entries = tree.get("tree", [])
                    pulled = 0
                    for entry in entries:
                        if not isinstance(entry, dict) or entry.get("type") != "blob":
                            continue
                        path = str(entry.get("path", ""))
                        ext = Path(path).suffix.lower()
                        size = int(entry.get("size") or 0)
                        if ext in TEXT_EXTS and size <= 250_000:
                            save_text_from_github("denny200897", name, branch, path)
                            pulled += 1
                            if pulled >= 160:
                                break

    wayback_urls = [
        "https://web.archive.org/cdx?url=denny.li/*&output=json&fl=timestamp,original,statuscode,mimetype,digest&filter=statuscode:200&collapse=digest&limit=200",
        "https://web.archive.org/cdx?url=denny200897.github.io/*&output=json&fl=timestamp,original,statuscode,mimetype,digest&filter=statuscode:200&collapse=digest&limit=200",
    ]
    for url in wayback_urls:
        result = fetch_and_save(url)
        summary["wayback"][url] = result["meta"]

    hits = scan_text_files()
    summary["hits"] = hits
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    with (OUT / "hits.txt").open("w", encoding="utf-8") as f:
        for hit in hits:
            f.write(json.dumps(hit, ensure_ascii=False) + "\n")

    print(f"site_fetches={len(summary['site_fetches'])}")
    print(f"repos_seen={len(summary['github'].get('repos_seen', []))}")
    print(f"hits={len(hits)}")
    for hit in hits[:80]:
        print(json.dumps(hit, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
