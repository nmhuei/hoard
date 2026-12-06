#!/usr/bin/env python3
import datetime as dt
import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path


ATTEMPT_DIR = Path(__file__).resolve().parent
CHALLENGE_DIR = ATTEMPT_DIR.parents[1]
COMP_DIR = ATTEMPT_DIR.parents[4]

TEXT_EXTS = {
    ".md",
    ".txt",
    ".json",
    ".yml",
    ".yaml",
    ".csv",
    ".html",
    ".log",
    ".out",
}
SKIP_DIR_NAMES = {
    ".git",
    "__pycache__",
    "node_modules",
    ".venv",
    "venv",
    "handout",
    "solve",
    "writeup",
}
MAX_FILE_BYTES = 2_000_000
UA = "codex-cucumber-farm-intake-cache-probe/1.0"


def stamp() -> str:
    return dt.datetime.utcnow().strftime("%Y%m%d-%H%M%S")


def rel(path: Path) -> str:
    return str(path.relative_to(COMP_DIR))


def extract_urls(text: str) -> list[str]:
    urls = set(re.findall(r"https?://[A-Za-z0-9_.:-]*chal3\.teagod\.tech(?::8001)?/?", text))
    hosts = re.findall(r"\b[0-9a-f]{16,64}\.chal3\.teagod\.tech(?::8001)?\b", text)
    for host in hosts:
        if ":" not in host:
            host += ":8001"
        urls.add("http://" + host.rstrip("/") + "/")
    return sorted(url.rstrip("/") + "/" for url in urls)


def interesting_text(text: str) -> bool:
    low = text.lower()
    return (
        "cucumber" in low
        or "viivie" in low
        or "chal3.teagod.tech" in low
        or "flag-cucumber" in low
    )


def read_candidate(path: Path) -> str | None:
    try:
        st = path.stat()
    except OSError:
        return None
    if st.st_size > MAX_FILE_BYTES:
        return None
    if path.suffix.lower() not in TEXT_EXTS and path.name not in {"README", "STATUS"}:
        return None
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None


def should_skip_dir(path: Path) -> bool:
    if path.name in SKIP_DIR_NAMES:
        return True
    # This probe is for intake/cache metadata, not previous solve scratch.
    if path.parts[-2:] == ("challenges", "solved"):
        return False
    return False


def collect_hits() -> tuple[list[dict], list[str]]:
    hits: list[dict] = []
    urls: set[str] = set()
    for root, dirs, files in os.walk(COMP_DIR):
        root_path = Path(root)
        dirs[:] = [d for d in dirs if not should_skip_dir(root_path / d)]
        for name in files:
            path = root_path / name
            text = read_candidate(path)
            if text is None or not interesting_text(text):
                continue
            found_urls = extract_urls(text)
            urls.update(found_urls)
            line_hits = []
            for idx, line in enumerate(text.splitlines(), 1):
                if interesting_text(line):
                    compact = re.sub(r"\s+", " ", line.strip())
                    compact = re.sub(r"([A-Za-z0-9_-]{20,})", lambda m: f"<redacted:{len(m.group(1))} chars>", compact)
                    line_hits.append({"line": idx, "text": compact[:300]})
                if len(line_hits) >= 12:
                    break
            hits.append({
                "path": rel(path),
                "size": path.stat().st_size,
                "chal3_urls": found_urls,
                "line_hits": line_hits,
            })
    return sorted(hits, key=lambda h: h["path"]), sorted(urls)


def fetch_state(base: str) -> dict:
    url = base.rstrip("/") + "/api/state"
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json,*/*"})
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            body = resp.read(800)
            return {
                "base": base,
                "url": url,
                "status": resp.status,
                "content_type": resp.headers.get("Content-Type", ""),
                "body_preview": body.decode("utf-8", "replace").replace("\n", "\\n")[:500],
            }
    except urllib.error.HTTPError as e:
        body = e.read(800)
        return {
            "base": base,
            "url": url,
            "status": e.code,
            "content_type": e.headers.get("Content-Type", ""),
            "body_preview": body.decode("utf-8", "replace").replace("\n", "\\n")[:500],
            "error": f"HTTPError:{e.code}",
        }
    except Exception as e:
        return {
            "base": base,
            "url": url,
            "status": 0,
            "content_type": "",
            "body_preview": "",
            "error": f"{type(e).__name__}:{e}",
        }


def main() -> int:
    outdir = ATTEMPT_DIR / "local-intake-cache-probe" / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    hits, urls = collect_hits()
    probes = [fetch_state(url) for url in urls[:20]]
    summary = {
        "approach": "bounded local NHNC intake/cache scrape excluding solve and handout trees",
        "comp_dir": str(COMP_DIR),
        "hit_count": len(hits),
        "chal3_urls": urls,
        "probe_count": len(probes),
        "probes": probes,
        "hits": hits,
    }
    (outdir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    live = [p for p in probes if p.get("status") == 200 and "cucumbers" in p.get("body_preview", "")]
    return 0 if live else 2


if __name__ == "__main__":
    raise SystemExit(main())
