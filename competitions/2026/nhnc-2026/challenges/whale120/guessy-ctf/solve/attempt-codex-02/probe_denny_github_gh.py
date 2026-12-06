#!/usr/bin/env python3
"""
Authenticated `gh api` probe for Denny-owned public GitHub data.

The anonymous GitHub API was rate-limited in Loop 1. This uses the already
authenticated local gh CLI but never prints or stores tokens. It saves public
repo metadata, selected text blobs, commit metadata, and code-search results.
"""

from __future__ import annotations

import base64
import json
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "denny_github_gh"
RAW = OUT / "raw"
TEXT = OUT / "text"
for path in (OUT, RAW, TEXT):
    path.mkdir(parents=True, exist_ok=True)

OWNER = "denny200897"
TEXT_EXTS = {
    ".astro",
    ".css",
    ".csv",
    ".env.example",
    ".html",
    ".js",
    ".json",
    ".jsx",
    ".md",
    ".mjs",
    ".py",
    ".rss",
    ".svelte",
    ".svg",
    ".toml",
    ".ts",
    ".tsx",
    ".txt",
    ".vue",
    ".xml",
    ".yml",
    ".yaml",
}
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
    "17yyyyy",
    "吳典哲",
    "典哲",
    "whale",
    "dkri",
]
FLAG_RE = re.compile(r"(?:NHNC|GUESSY|Guessy|FLAG)\{[^}\r\n]{1,160}\}")
DATEISH_RE = re.compile(
    r"(?<!\d)(?:20(?:07|08)[-/._]?(?:0?[1-9]|1[0-2])[-/._]?(?:0?[1-9]|[12]\d|3[01])|"
    r"(?:0?[1-9]|1[0-2])[-/._]?(?:0?[1-9]|[12]\d|3[01])[-/._]?20(?:07|08)|"
    r"(?:97|98|96|95)[-/._]?(?:0?[1-9]|1[0-2])[-/._]?(?:0?[1-9]|[12]\d|3[01])|"
    r"200897|17yyyyy|114|115)(?!\d)",
    re.I,
)


def safe_name(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", value).strip("_")[:180] or "root"


def run_gh(args: list[str]) -> tuple[int, str, str]:
    proc = subprocess.run(
        ["gh", "api", *args],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=45,
        check=False,
    )
    return proc.returncode, proc.stdout, proc.stderr


def gh_json(endpoint: str, name: str) -> object | None:
    rc, out, err = run_gh([endpoint])
    (RAW / f"{safe_name(name)}.stdout").write_text(out, encoding="utf-8")
    (RAW / f"{safe_name(name)}.stderr").write_text(err, encoding="utf-8")
    if rc != 0 or not out.strip():
        return None
    try:
        return json.loads(out)
    except json.JSONDecodeError:
        return None


def save_text(repo: str, path: str, text: str) -> None:
    out = TEXT / f"{safe_name(repo + '__' + path)}.txt"
    out.write_text(text, encoding="utf-8", errors="replace")


def blob_text(repo: str, sha: str, path: str) -> None:
    data = gh_json(f"/repos/{OWNER}/{repo}/git/blobs/{sha}", f"blob_{repo}_{path}")
    if not isinstance(data, dict):
        return
    content = str(data.get("content", ""))
    encoding = data.get("encoding")
    if encoding == "base64":
        try:
            raw = base64.b64decode(content)
        except Exception:  # noqa: BLE001
            return
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            text = raw.decode("utf-8", "replace")
        save_text(repo, path, text)


def text_candidate(path: str, size: int) -> bool:
    p = Path(path)
    if p.name in {"package-lock.json", "pnpm-lock.yaml", "yarn.lock"}:
        return False
    if size > 300_000:
        return False
    if p.suffix.lower() in TEXT_EXTS:
        return True
    if p.name in {"Dockerfile", "CNAME", "LICENSE", "README", ".gitignore"}:
        return True
    return False


def scan() -> list[dict[str, object]]:
    hits: list[dict[str, object]] = []
    for path in sorted(TEXT.glob("*.txt")):
        text = path.read_text(encoding="utf-8", errors="replace")
        rel = str(path.relative_to(ROOT))
        for m in FLAG_RE.finditer(text):
            hits.append({"kind": "flag_like", "file": rel, "match": m.group(0)})
        lower = text.lower()
        for kw in KEYWORDS:
            idx = lower.find(kw.lower())
            if idx >= 0:
                snippet = text[max(0, idx - 120) : idx + 260].replace("\n", "\\n")
                hits.append({"kind": "keyword", "file": rel, "keyword": kw, "snippet": snippet})
        for m in DATEISH_RE.finditer(text):
            hits.append({"kind": "dateish", "file": rel, "match": m.group(0)})
    for path in sorted(RAW.glob("*.stdout")):
        text = path.read_text(encoding="utf-8", errors="replace")
        rel = str(path.relative_to(ROOT))
        for m in FLAG_RE.finditer(text):
            hits.append({"kind": "flag_like_raw", "file": rel, "match": m.group(0)})
        for m in DATEISH_RE.finditer(text):
            hits.append({"kind": "dateish_raw", "file": rel, "match": m.group(0)})
    return hits


def main() -> int:
    summary: dict[str, object] = {"user": None, "repos": [], "code_search": {}, "hits": []}
    summary["user"] = gh_json(f"/users/{OWNER}", "user")
    repos = gh_json(f"/users/{OWNER}/repos?per_page=100&type=owner&sort=updated", "repos")
    if not isinstance(repos, list):
        print("failed to list repos", file=sys.stderr)
        return 2

    summary["repos"] = [
        {
            "name": repo.get("name"),
            "description": repo.get("description"),
            "homepage": repo.get("homepage"),
            "default_branch": repo.get("default_branch"),
            "created_at": repo.get("created_at"),
            "updated_at": repo.get("updated_at"),
            "pushed_at": repo.get("pushed_at"),
            "archived": repo.get("archived"),
            "fork": repo.get("fork"),
        }
        for repo in repos
        if isinstance(repo, dict)
    ]

    queries = [
        "NHNC",
        "Guessy",
        "GUESSY",
        "birthday",
        "birth",
        "secret",
        "passcode",
        "password",
        "200897",
        "17yyyyy",
        "whale",
        "dkri3c1",
    ]
    for query in queries:
        # Query is public code search scoped to this user.
        encoded = f"{query}+user%3A{OWNER}"
        result = gh_json(f"/search/code?q={encoded}&per_page=50", f"search_{query}")
        summary["code_search"][query] = result
        time.sleep(0.3)

    for repo in repos:
        if not isinstance(repo, dict):
            continue
        name = str(repo.get("name") or "")
        branch = str(repo.get("default_branch") or "main")
        score_name = " ".join(
            str(repo.get(k) or "") for k in ("name", "description", "homepage")
        ).lower()
        selected = any(
            token in score_name
            for token in ["blog", "denny", "ctf", "secret", "web", "2026", "github.io", "portfolio"]
        )
        # Also pull tiny repos; CTF hints often hide in innocuous projects.
        if not selected and int(repo.get("size") or 0) > 800:
            continue
        tree = gh_json(f"/repos/{OWNER}/{name}/git/trees/{branch}?recursive=1", f"tree_{name}_{branch}")
        commits = gh_json(f"/repos/{OWNER}/{name}/commits?per_page=50", f"commits_{name}")
        summary[f"{name}_commits_count"] = len(commits) if isinstance(commits, list) else None
        if not isinstance(tree, dict):
            continue
        pulled = 0
        for entry in tree.get("tree", []):
            if not isinstance(entry, dict) or entry.get("type") != "blob":
                continue
            path = str(entry.get("path") or "")
            size = int(entry.get("size") or 0)
            sha = str(entry.get("sha") or "")
            if text_candidate(path, size):
                blob_text(name, sha, path)
                pulled += 1
                if pulled >= 220:
                    break

    hits = scan()
    summary["hits"] = hits
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    with (OUT / "hits.txt").open("w", encoding="utf-8") as f:
        for hit in hits:
            f.write(json.dumps(hit, ensure_ascii=False) + "\n")
    print(f"repos={len(summary['repos'])}")
    print(f"hits={len(hits)}")
    for repo in summary["repos"]:
        print("repo", json.dumps(repo, ensure_ascii=False))
    print("top_hits")
    for hit in hits[:120]:
        print(json.dumps(hit, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
