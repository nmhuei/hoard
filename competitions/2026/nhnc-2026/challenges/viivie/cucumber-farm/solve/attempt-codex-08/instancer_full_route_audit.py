#!/usr/bin/env python3
import hashlib
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "instancer-full-route-audit"
REPO = "Jimmy01240397/CTF-Instancer"
API = f"https://api.github.com/repos/{REPO}"
RAW = f"https://raw.githubusercontent.com/{REPO}"
UA = "codex-cucumber-instancer-full-route-audit/08"


def fetch(url, timeout=14):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/vnd.github+json,text/plain,*/*"})
    start = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return {"status": resp.status, "headers": dict(resp.headers.items()), "body": resp.read(), "elapsed_ms": round((time.time() - start) * 1000, 2)}
    except urllib.error.HTTPError as e:
        return {"status": e.code, "headers": dict(e.headers.items()), "body": e.read(), "elapsed_ms": round((time.time() - start) * 1000, 2)}
    except Exception as e:
        return {"error": repr(e), "body": b"", "elapsed_ms": round((time.time() - start) * 1000, 2)}


def text(b):
    return b.decode("utf-8", "replace")


def main():
    run_dir = OUT / time.strftime("%Y%m%d-%H%M%S")
    raw_dir = run_dir / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)

    meta = fetch(API)
    branch = "master"
    if meta.get("status") == 200:
        try:
            branch = json.loads(text(meta["body"])).get("default_branch") or branch
        except Exception:
            pass
    tree = fetch(f"{API}/git/trees/{urllib.parse.quote(branch)}?recursive=1")
    paths = []
    if tree.get("status") == 200:
        payload = json.loads(text(tree["body"]))
        paths = sorted(
            item["path"]
            for item in payload.get("tree", [])
            if item.get("type") == "blob" and item.get("path", "").endswith(".go")
        )

    fetched = {}
    combined = []
    for rel in paths:
        url = f"{RAW}/{branch}/" + "/".join(urllib.parse.quote(part) for part in rel.split("/"))
        res = fetch(url)
        body = res.get("body", b"")
        item = {
            "status": res.get("status"),
            "error": res.get("error"),
            "size": len(body),
            "sha256": hashlib.sha256(body).hexdigest(),
        }
        if res.get("status") == 200:
            out = raw_dir / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(body)
            src = text(body)
            combined.append((rel, src))
        fetched[rel] = item

    route_regs = []
    route_strings = set()
    middleware_calls = []
    env_vars = set()
    for rel, src in combined:
        for m in re.finditer(r'\b(?:router|backend|[A-Za-z0-9_]+)\.(GET|POST|PUT|PATCH|DELETE|Any|NoRoute|NoMethod)\s*\(\s*"([^"]*)"', src):
            route_regs.append({"file": rel, "method": m.group(1), "path": m.group(2)})
        for m in re.finditer(r'"(/[A-Za-z0-9_./?=&:{},%-]*)"', src):
            val = m.group(1)
            if ".." not in val:
                route_strings.add(val)
        for m in re.finditer(r'\bUse\s*\(([^)\n]+)\)', src):
            middleware_calls.append({"file": rel, "call": m.group(1).strip()})
        for m in re.finditer(r'(?:os\.Getenv|LookupEnv)\("([A-Z0-9_]+)"\)', src):
            env_vars.add(m.group(1))

    interesting = {
        "registered_routes": route_regs,
        "route_strings": sorted(route_strings),
        "middleware_calls": middleware_calls,
        "env_vars": sorted(env_vars),
        "files_with_router_init": [rel for rel, src in combined if "router.Init" in src or "router.GET" in src or "router.POST" in src],
        "files_with_flag": [rel for rel, src in combined if "flag" in src.lower()],
    }
    summary = {
        "started_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "repo": REPO,
        "branch": branch,
        "go_paths": paths,
        "fetched": fetched,
        "audit": interesting,
        "conclusion": "Route audit of public CTF-Instancer source; useful only for the reachable instancer framework layer, not challenge source disclosure.",
    }
    out = run_dir / "summary.json"
    out.write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    print(json.dumps({"summary": str(out.relative_to(ROOT)), "go_file_count": len(paths), "registered_routes": route_regs, "route_strings": sorted(route_strings), "files_with_flag": interesting["files_with_flag"]}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
