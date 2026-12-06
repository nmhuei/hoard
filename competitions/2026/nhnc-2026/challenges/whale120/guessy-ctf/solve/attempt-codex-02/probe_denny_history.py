#!/usr/bin/env python3
"""
Targeted GitHub history probe for deleted/changed public text blobs.

Current-tree scans can miss challenge clues briefly committed and removed. This
walks commit trees for selected Denny repos, fetches text blobs seen in any
snapshot, and highlights paths that no longer exist in HEAD.
"""

from __future__ import annotations

import base64
import json
import re
import subprocess
import time
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "denny_history"
RAW = OUT / "raw"
TEXT = OUT / "text"
for p in (OUT, RAW, TEXT):
    p.mkdir(parents=True, exist_ok=True)

OWNER = "denny200897"
REPOS = [
    "2026-denny.li-new-blog",
    "ctf-competition",
    "denny200897",
    "cyber-blog",
    "meee",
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
    ".svg",
    ".ts",
    ".tsx",
    ".txt",
    ".xml",
    ".yml",
    ".yaml",
}
INTERESTING_PATH_RE = re.compile(
    r"guess|guessy|nhnc|flag|secret|birth|birthday|pass|password|ctf|discord|game|hidden|gift|whale|dkri|denny",
    re.I,
)
CONTENT_RE = re.compile(r"NHNC|Guessy|GUESSY|guessy|birthday|birth|flag|secret|passcode|password|whale|dkri|17yyyyy|200897", re.I)
FLAG_RE = re.compile(r"(?:NHNC|GUESSY|Guessy|FLAG)\{[^}\r\n]{1,160}\}")


def safe(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", value).strip("_")[:180] or "x"


def gh(endpoint: str, name: str) -> object | None:
    proc = subprocess.run(
        ["gh", "api", endpoint],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=45,
        check=False,
    )
    (RAW / f"{safe(name)}.stdout").write_text(proc.stdout, encoding="utf-8")
    (RAW / f"{safe(name)}.stderr").write_text(proc.stderr, encoding="utf-8")
    if proc.returncode != 0 or not proc.stdout.strip():
        return None
    try:
        return json.loads(proc.stdout)
    except json.JSONDecodeError:
        return None


def text_candidate(path: str, size: int) -> bool:
    p = Path(path)
    if p.name in {"package-lock.json", "pnpm-lock.yaml", "yarn.lock"}:
        return False
    if size > 400_000:
        return False
    return p.suffix.lower() in TEXT_EXTS or p.name in {"README", "README.md", "CNAME", "Dockerfile", ".gitignore"}


def fetch_blob(repo: str, sha: str, path: str, reason: str) -> None:
    out_path = TEXT / f"{safe(repo + '__' + sha[:12] + '__' + path)}.txt"
    if out_path.exists():
        return
    data = gh(f"/repos/{OWNER}/{repo}/git/blobs/{sha}", f"blob_{repo}_{sha[:12]}_{path}")
    if not isinstance(data, dict):
        return
    if data.get("encoding") != "base64":
        return
    try:
        raw = base64.b64decode(str(data.get("content", "")))
    except Exception:  # noqa: BLE001
        return
    text = raw.decode("utf-8", "replace")
    out_path.write_text(f"<!-- repo={repo} path={path} sha={sha} reason={reason} -->\n{text}", encoding="utf-8")


def scan_text() -> list[dict[str, object]]:
    hits: list[dict[str, object]] = []
    for path in sorted(TEXT.glob("*.txt")):
        text = path.read_text(encoding="utf-8", errors="replace")
        rel = str(path.relative_to(ROOT))
        for m in FLAG_RE.finditer(text):
            hits.append({"kind": "flag_like", "file": rel, "match": m.group(0)})
        for m in CONTENT_RE.finditer(text):
            snippet = text[max(0, m.start() - 120) : m.end() + 220].replace("\n", "\\n")
            hits.append({"kind": "keyword", "file": rel, "match": m.group(0), "snippet": snippet})
    return hits


def main() -> int:
    summary: dict[str, object] = {"repos": {}, "deleted_paths": {}, "hits": []}
    for repo in REPOS:
        commits = gh(f"/repos/{OWNER}/{repo}/commits?per_page=80", f"commits_{repo}")
        if not isinstance(commits, list):
            summary["repos"][repo] = {"error": "no commits"}
            continue
        path_seen: dict[str, list[dict[str, object]]] = defaultdict(list)
        head_paths: set[str] = set()
        for idx, commit in enumerate(commits):
            if not isinstance(commit, dict):
                continue
            sha = str(commit.get("sha", ""))
            tree_sha = str(commit.get("commit", {}).get("tree", {}).get("sha", ""))
            date = str(commit.get("commit", {}).get("author", {}).get("date", ""))
            msg = str(commit.get("commit", {}).get("message", "")).splitlines()[0]
            tree = gh(f"/repos/{OWNER}/{repo}/git/trees/{tree_sha}?recursive=1", f"tree_{repo}_{sha[:12]}")
            if not isinstance(tree, dict):
                continue
            entries = []
            for ent in tree.get("tree", []):
                if not isinstance(ent, dict) or ent.get("type") != "blob":
                    continue
                path = str(ent.get("path", ""))
                size = int(ent.get("size") or 0)
                bsha = str(ent.get("sha", ""))
                entries.append(path)
                path_seen[path].append({"commit": sha, "date": date, "msg": msg, "sha": bsha, "size": size})
                if idx == 0:
                    head_paths.add(path)
                if text_candidate(path, size) and (idx == 0 or INTERESTING_PATH_RE.search(path)):
                    fetch_blob(repo, bsha, path, "head_or_interesting_path")
            time.sleep(0.1)

        deleted = sorted(p for p in path_seen if p not in head_paths)
        summary["deleted_paths"][repo] = deleted
        # Fetch deleted text blobs even if the path is not keyword-obvious.
        for path in deleted:
            last = path_seen[path][-1]
            size = int(last.get("size") or 0)
            bsha = str(last.get("sha", ""))
            if text_candidate(path, size):
                fetch_blob(repo, bsha, path, "deleted_path")

        summary["repos"][repo] = {
            "commits": len(commits),
            "paths_seen": len(path_seen),
            "head_paths": len(head_paths),
            "deleted_paths": len(deleted),
        }

    hits = scan_text()
    summary["hits"] = hits
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    with (OUT / "hits.txt").open("w", encoding="utf-8") as f:
        for hit in hits:
            f.write(json.dumps(hit, ensure_ascii=False) + "\n")
    print(json.dumps({k: v for k, v in summary.items() if k != "hits"}, indent=2, ensure_ascii=False))
    print(f"hits={len(hits)}")
    for hit in hits[:120]:
        print(json.dumps(hit, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
