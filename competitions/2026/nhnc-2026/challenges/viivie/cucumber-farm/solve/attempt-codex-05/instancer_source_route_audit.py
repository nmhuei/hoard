#!/usr/bin/env python3
import datetime as dt
import json
import re
import urllib.error
import urllib.request
from pathlib import Path


ATTEMPT_DIR = Path(__file__).resolve().parent
API_TREE = "https://api.github.com/repos/Jimmy01240397/CTF-Instancer/git/trees/HEAD?recursive=1"
RAW_BASE = "https://raw.githubusercontent.com/Jimmy01240397/CTF-Instancer/HEAD/"
CONTENTS_BASE = "https://api.github.com/repos/Jimmy01240397/CTF-Instancer/contents/"
KNOWN_DIRS = [
    "models/instance",
    "models/auth",
    "middlewares/token",
    "utils/config",
    "utils/captcha",
    "utils/errutil",
]
KNOWN_PATHS = [
    "main.go",
    "router/router.go",
    "models/auth/auth.go",
    "models/instance/instance.go",
    "middlewares/token/token.go",
    "utils/config/config.go",
    "utils/captcha/captcha.go",
    "template/index.tmpl",
    "README.md",
    "docker-compose.yml",
]


def stamp():
    return dt.datetime.utcnow().strftime("%Y%m%d-%H%M%S")


def fetch(url):
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json,text/plain,*/*",
        "User-Agent": "codex-ctf-instancer-route-audit",
    })
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status, dict(resp.headers.items()), resp.read()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers.items()), e.read()


def interesting_path(path):
    lower = path.lower()
    return (
        lower.endswith(".go")
        or lower.endswith(".tmpl")
        or lower.endswith(".html")
        or lower.endswith(".md")
        or lower.endswith(".yml")
        or lower.endswith(".yaml")
    )


def list_dir_files(dirname):
    status, headers, data = fetch(CONTENTS_BASE + dirname)
    if status != 200:
        return []
    try:
        listing = json.loads(data.decode("utf-8"))
    except Exception:
        return []
    out = []
    for item in listing:
        if item.get("type") == "file" and interesting_path(item.get("path", "")):
            out.append(item["path"])
    return out


def extract_routes(path, text):
    routes = []
    patterns = [
        r"\b([A-Za-z0-9_.*]+)\.(GET|POST|PUT|DELETE|PATCH)\(\s*\"([^\"]+)\"",
        r"\bHandleFunc\(\s*\"([^\"]+)\"",
        r"\bhttp\.(?:HandleFunc|Handle)\(\s*\"([^\"]+)\"",
    ]
    for pat in patterns:
        for m in re.finditer(pat, text):
            if len(m.groups()) == 3:
                routes.append({"file": path, "receiver": m.group(1), "method": m.group(2), "path": m.group(3)})
            else:
                routes.append({"file": path, "receiver": "", "method": "ANY", "path": m.group(1)})
    for m in re.finditer(r"\brouter\.Handle\(\s*\"([A-Z]+)\"\s*,\s*\"([^\"]+)\"", text):
        routes.append({"file": path, "receiver": "router", "method": m.group(1), "path": m.group(2)})
    return routes


def extract_create_flow(path, text):
    snippets = []
    needles = ["Invalid Token", "Internal server error", "instance.Up", "instance.Down", "create", "destroy", "captcha", "token"]
    for needle in needles:
        idx = text.find(needle)
        if idx >= 0:
            start = max(0, idx - 900)
            end = min(len(text), idx + 1600)
            snippets.append({"file": path, "needle": needle, "snippet": text[start:end]})
    return snippets


def main():
    outdir = ATTEMPT_DIR / "instancer-source-audit" / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    status, headers, body = fetch(API_TREE)
    tree_report = {"status": status, "headers": headers}
    (outdir / "tree_response.json").write_text(json.dumps(tree_report, indent=2), encoding="utf-8")
    if status != 200:
        (outdir / "tree_error.txt").write_bytes(body)
        paths = KNOWN_PATHS
    else:
        tree = json.loads(body.decode("utf-8"))
        paths = [item["path"] for item in tree.get("tree", []) if item.get("type") == "blob" and interesting_path(item.get("path", ""))]
    for dirname in KNOWN_DIRS:
        for path in list_dir_files(dirname):
            if path not in paths:
                paths.append(path)
    all_routes = []
    all_snippets = []
    fetched = []
    for path in paths:
        status, headers, data = fetch(RAW_BASE + path)
        if status != 200:
            continue
        text = data.decode("utf-8", "replace")
        local_path = outdir / "source" / path
        local_path.parent.mkdir(parents=True, exist_ok=True)
        local_path.write_text(text, encoding="utf-8")
        fetched.append(path)
        all_routes.extend(extract_routes(path, text))
        all_snippets.extend(extract_create_flow(path, text))
    summary = {
        "repo_tree": API_TREE,
        "fetched_count": len(fetched),
        "fetched": fetched,
        "routes": all_routes,
        "snippets": all_snippets,
    }
    (outdir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
