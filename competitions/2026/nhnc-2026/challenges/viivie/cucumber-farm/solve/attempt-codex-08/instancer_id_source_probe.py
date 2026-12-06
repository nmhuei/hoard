#!/usr/bin/env python3
import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "instancer-id-source-probe"
REPO = "Jimmy01240397/CTF-Instancer"
API = f"https://api.github.com/repos/{REPO}"
RAW = f"https://raw.githubusercontent.com/{REPO}"
UA = "codex-cucumber-instancer-id-source-probe/08"
KEYWORDS = [
    "genid",
    "id",
    "instance",
    "proxy",
    "docker",
    "compose",
    "create",
    "destroy",
    "map",
    "route",
    "auth",
]


def now_tag():
    return time.strftime("%Y%m%d-%H%M%S")


def request(url, timeout=12):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/vnd.github+json,text/plain,*/*"})
    started = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = resp.read()
            return {
                "url": url,
                "status": resp.status,
                "headers": dict(resp.headers.items()),
                "body": data,
                "elapsed_ms": round((time.time() - started) * 1000, 2),
            }
    except urllib.error.HTTPError as e:
        return {
            "url": url,
            "status": e.code,
            "headers": dict(e.headers.items()),
            "body": e.read(),
            "elapsed_ms": round((time.time() - started) * 1000, 2),
        }
    except Exception as e:
        return {"url": url, "error": repr(e), "elapsed_ms": round((time.time() - started) * 1000, 2), "body": b""}


def save_bytes(base, rel, data):
    path = base / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return str(path.relative_to(ROOT))


def text(data):
    return data.decode("utf-8", "replace")


def get_default_branch(run_dir):
    meta = request(API)
    save_bytes(run_dir, "repo_meta.json", meta.get("body", b""))
    if meta.get("status") == 200:
        try:
            return json.loads(text(meta["body"])).get("default_branch") or "main"
        except Exception:
            pass
    return "main"


def get_tree(run_dir, branch):
    tree_url = f"{API}/git/trees/{urllib.parse.quote(branch)}?recursive=1"
    res = request(tree_url)
    save_bytes(run_dir, "tree.json", res.get("body", b""))
    paths = []
    if res.get("status") == 200:
        try:
            payload = json.loads(text(res["body"]))
            for item in payload.get("tree", []):
                p = item.get("path", "")
                if item.get("type") == "blob" and p:
                    paths.append(p)
        except Exception:
            pass
    return sorted(set(paths)), res


def fallback_paths():
    # Bounded candidate list for the source files previous attempts did not fully recover.
    roots = [
        "main.go",
        "go.mod",
        "go.sum",
        "models/instance/instance.go",
        "middlewares/proxy/proxy.go",
        "utils/config/config.go",
        "utils/id/id.go",
        "utils/id/genid.go",
        "utils/random/random.go",
        "utils/auth/auth.go",
        "models/user/user.go",
        "models/instance/map.go",
        "models/instance/id.go",
        "controllers/instance.go",
        "routes/route.go",
        "templates/index.html",
        "views/index.html",
        "README.md",
    ]
    return roots


def interesting_paths(paths):
    out = []
    for p in paths:
        lower = p.lower()
        if not lower.endswith((".go", ".mod", ".sum", ".html", ".tmpl", ".tpl", ".yaml", ".yml", ".md")):
            continue
        if any(k in lower for k in KEYWORDS):
            out.append(p)
    for p in fallback_paths():
        if p not in out:
            out.append(p)
    return out[:160]


def fetch_sources(run_dir, branch, paths):
    fetched = {}
    for p in paths:
        url = f"{RAW}/{urllib.parse.quote(branch, safe='')}/{urllib.parse.quote(p)}"
        # raw.githubusercontent wants literal slashes in path segments.
        url = f"{RAW}/{branch}/" + "/".join(urllib.parse.quote(part) for part in p.split("/"))
        res = request(url)
        status = res.get("status")
        if status == 200:
            rel = "raw/" + p
            saved = save_bytes(run_dir, rel, res["body"])
            fetched[p] = {
                "status": status,
                "saved": saved,
                "sha256": hashlib.sha256(res["body"]).hexdigest(),
                "size": len(res["body"]),
                "text": text(res["body"]),
            }
        else:
            fetched[p] = {"status": status, "error": res.get("error"), "size": len(res.get("body", b""))}
    return fetched


def snippets(s, patterns, radius=260):
    hits = []
    low = s.lower()
    for pat in patterns:
        idx = low.find(pat.lower())
        while idx != -1 and len(hits) < 30:
            start = max(0, idx - radius)
            end = min(len(s), idx + len(pat) + radius)
            hits.append({"pattern": pat, "snippet": s[start:end]})
            idx = low.find(pat.lower(), idx + len(pat))
    return hits


def analyze(fetched):
    combined = "\n\n".join(f"// FILE: {p}\n{v.get('text','')}" for p, v in fetched.items() if v.get("text"))
    genid_snips = snippets(combined, ["genid", "rand.", "crypto/rand", "math/rand", "uuid", "time.Now", "GetIDMap", "SetIDMap", "Delete", "docker compose", "cmd.Run", "Up("])
    lower = combined.lower()
    facts = {
        "has_crypto_rand": "crypto/rand" in lower or "rand.reader" in lower,
        "has_math_rand": "math/rand" in lower,
        "has_uuid": "uuid" in lower,
        "has_delete_on_failure": bool(re.search(r"(delete|del|remove).{0,120}(id|instance|map)", combined, re.I)),
        "has_docker_compose": "docker compose" in lower or "compose" in lower,
        "has_in_memory_id_map": "getidmap" in lower or "idmap" in lower,
    }
    conclusion = []
    if facts["has_crypto_rand"] or facts["has_uuid"]:
        conclusion.append("ID generation appears cryptographic/non-enumerable from public source.")
    elif facts["has_math_rand"]:
        conclusion.append("math/rand appears in source; inspect snippets for possible time-seeded host prediction.")
    else:
        conclusion.append("No concrete deterministic ID generator recovered from fetched files.")
    if facts["has_delete_on_failure"]:
        conclusion.append("Fetched source suggests failed create may delete/cleanup registered instance state.")
    if facts["has_in_memory_id_map"]:
        conclusion.append("Routing appears tied to an in-memory ID map, so stale DNS labels do not imply live instances.")
    return {"facts": facts, "snippets": genid_snips, "conclusion": conclusion}


def main():
    run_dir = OUT / now_tag()
    run_dir.mkdir(parents=True, exist_ok=True)
    branch = get_default_branch(run_dir)
    paths, tree_res = get_tree(run_dir, branch)
    selected = interesting_paths(paths) if paths else fallback_paths()
    fetched = fetch_sources(run_dir, branch, selected)
    analysis = analyze(fetched)
    summary = {
        "repo": REPO,
        "branch": branch,
        "tree_status": tree_res.get("status"),
        "tree_error": tree_res.get("error"),
        "tree_paths": len(paths),
        "selected_paths": selected,
        "fetched": {p: {k: v for k, v in meta.items() if k != "text"} for p, meta in fetched.items()},
        "analysis": analysis,
    }
    out = run_dir / "summary.json"
    out.write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    compact = {
        "summary": str(out.relative_to(ROOT)),
        "branch": branch,
        "tree_status": tree_res.get("status"),
        "tree_paths": len(paths),
        "fetched_ok": [p for p, v in fetched.items() if v.get("status") == 200],
        "facts": analysis["facts"],
        "conclusion": analysis["conclusion"],
        "snippets": analysis["snippets"][:8],
    }
    print(json.dumps(compact, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
