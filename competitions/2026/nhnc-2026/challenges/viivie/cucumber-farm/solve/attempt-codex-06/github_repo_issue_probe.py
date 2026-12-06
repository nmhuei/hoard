#!/usr/bin/env python3
import json
import os
import re
import subprocess
import time
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "github-repo-issue-probe" / time.strftime("%Y%m%d-%H%M%S")
FLAG_RE = re.compile(r"NHNC\{[^}\r\n]{0,200}\}")


QUERIES = [
    '"cucumber farm" NHNC',
    '"cucumber farm" CTF',
    '"flag-cucumber"',
    '"chal3.teagod.tech"',
    '"No Hack No CTF" "cucumber"',
    '"NHNC 2026" "viivie"',
    '"nhnc2026" "cucumber"',
    '"itsneversun" "cucumber"',
    '"金色小黃瓜"',
    '"神秘功能的金色小黃瓜"',
]


def run_gh(args, name):
    raw_path = OUT / f"{name}.json"
    err_path = OUT / f"{name}.stderr.txt"
    try:
        proc = subprocess.run(
            ["gh", *args],
            cwd=str(ATTEMPT),
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=45,
        )
        raw_path.write_text(proc.stdout, encoding="utf-8", errors="replace")
        err_path.write_text(proc.stderr, encoding="utf-8", errors="replace")
        try:
            parsed = json.loads(proc.stdout) if proc.stdout.strip() else None
        except json.JSONDecodeError:
            parsed = None
        return {
            "returncode": proc.returncode,
            "stdout_file": raw_path.name,
            "stderr_file": err_path.name,
            "stdout_preview": proc.stdout[:600],
            "stderr_preview": proc.stderr[:600],
            "parsed": parsed,
        }
    except Exception as exc:
        return {"exception": repr(exc)}


def simplify(kind, parsed):
    hits = []
    if not isinstance(parsed, dict):
        return hits
    for item in parsed.get("items") or []:
        if kind == "repositories":
            hits.append({
                "name": item.get("full_name"),
                "url": item.get("html_url"),
                "description": item.get("description"),
                "updated_at": item.get("updated_at"),
                "stars": item.get("stargazers_count"),
            })
        elif kind == "issues":
            hits.append({
                "title": item.get("title"),
                "url": item.get("html_url"),
                "state": item.get("state"),
                "repo": (item.get("repository_url") or "").rsplit("/", 1)[-1],
                "created_at": item.get("created_at"),
                "body": (item.get("body") or "")[:300],
            })
        elif kind == "commits":
            commit = item.get("commit") or {}
            hits.append({
                "sha": item.get("sha"),
                "url": item.get("html_url"),
                "message": (commit.get("message") or "")[:300],
                "author_date": ((commit.get("author") or {}).get("date")),
                "repo": (((item.get("repository") or {}).get("full_name"))),
            })
    return hits


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    results = []
    flags = []
    for i, query in enumerate(QUERIES):
        for kind, endpoint, extra in [
            ("repositories", "search/repositories", []),
            ("issues", "search/issues", []),
            ("commits", "search/commits", ["-H", "Accept: application/vnd.github.cloak-preview"]),
        ]:
            name = f"{i:02d}_{kind}"
            args = [
                "api",
                *extra,
                "--method", "GET",
                endpoint,
                "-f", f"q={query} is:public",
                "-f", "per_page=20",
            ]
            record = run_gh(args, name)
            parsed = record.get("parsed")
            text = json.dumps(parsed, ensure_ascii=False) if parsed is not None else record.get("stdout_preview", "")
            flags.extend(FLAG_RE.findall(text))
            results.append({
                "query": query,
                "kind": kind,
                "record": {k: v for k, v in record.items() if k != "parsed"},
                "total_count": parsed.get("total_count") if isinstance(parsed, dict) else None,
                "items": simplify(kind, parsed)[:10],
            })

    summary = {
        "queries": QUERIES,
        "flags": sorted(set(flags)),
        "results": results,
    }
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "summary": str(OUT / "summary.json"),
        "flag_count": len(summary["flags"]),
        "nonzero_result_sets": sum(1 for r in results if (r.get("total_count") or 0) > 0),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
