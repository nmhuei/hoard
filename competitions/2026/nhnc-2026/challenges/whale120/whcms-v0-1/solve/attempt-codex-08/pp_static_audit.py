#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import json
import re
import subprocess


ATTEMPT = Path(__file__).resolve().parent
WORK = ATTEMPT / "work"
DIST = WORK / "dist-extract" / "dist"
OUT = ATTEMPT / "pp_static_audit"
BIN_NAMES = ["whcms-web", "whcms-init", "whcms-signer", "whws"]

NEEDLES = [
    "__proto__",
    "constructor",
    "prototype",
    "Object.assign",
    "Object.create",
    "setPrototypeOf",
    "defineProperty",
    "hasOwnProperty",
    "bodyParser",
    "express.json",
    "urlencoded",
    "multer",
    "JSON.parse",
    "role",
    "authenticated",
    "isAdmin",
    "username",
    "child_process",
    "spawn",
    "exec",
    "shell",
    "NODE_OPTIONS",
    "env",
    "ffmpeg",
]


def run(cmd):
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def strings(path: Path, min_len: int = 4) -> list[str]:
    got = run(["strings", "-a", "-n", str(min_len), str(path)])
    if got.returncode != 0:
        return []
    return got.stdout.splitlines()


def around(lines: list[str], idx: int, radius: int = 2) -> list[str]:
    lo = max(0, idx - radius)
    hi = min(len(lines), idx + radius + 1)
    return lines[lo:hi]


def scan_text_file(path: Path) -> dict:
    try:
        txt = path.read_text(errors="replace")
    except Exception as e:
        return {"path": str(path), "error": str(e)}
    lines = txt.splitlines()
    hits = []
    for i, line in enumerate(lines, 1):
        low = line.lower()
        for n in NEEDLES:
            if n.lower() in low:
                hits.append({"line": i, "needle": n, "context": around(lines, i - 1)})
                break
    return {"path": str(path), "hits": hits}


def scan_binary(path: Path) -> dict:
    ss = strings(path)
    hits = []
    for i, line in enumerate(ss):
        low = line.lower()
        for n in NEEDLES:
            if n.lower() in low:
                hits.append({"needle": n, "context": around(ss, i, 3)})
                break
    return {"path": str(path), "string_count": len(ss), "hits": hits[:300]}


def pkg_vfs_summary(path: Path) -> dict:
    data = path.read_bytes()
    markers = [
        b"(function(process, require, console, EXECPATH_FD",
        b"// /////////////////////////////////////////////////////////////////\n// ENTRYPOINT",
        b'{"0/1/2/3/4"',
    ]
    result = {"path": str(path), "markers": {}}
    for m in markers:
        result["markers"][m.decode("latin1", "replace")[:60]] = data.find(m)
    vfs_start = data.find(b'{"0/1/2/3/4"')
    if vfs_start < 0:
        return result
    raw = data[vfs_start:]
    level = 0
    in_str = False
    esc = False
    end = None
    for i, c in enumerate(raw):
        ch = chr(c)
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
        else:
            if ch == '"':
                in_str = True
            elif ch == "{":
                level += 1
            elif ch == "}":
                level -= 1
                if level == 0:
                    end = i + 1
                    break
    if end is None:
        result["vfs_error"] = "could not find VFS JSON end"
        return result
    try:
        vfs = json.loads(raw[:end])
    except Exception as e:
        result["vfs_error"] = str(e)
        return result
    text = data[vfs_start:].decode("latin1", "replace")
    dec = json.JSONDecoder()
    _, idx = dec.raw_decode(text)

    def nextval(i):
        while i < len(text) and text[i] in " \t\r\n,":
            i += 1
        return dec.raw_decode(text, i)

    try:
        entry, idx = nextval(idx)
        symlinks, idx = nextval(idx)
        dictmap, idx = nextval(idx)
        docomp, idx = nextval(idx)
    except Exception as e:
        result["tail_error"] = str(e)
        return result
    rev = {v: k for k, v in dictmap.items()}

    def decpath(p: str) -> str:
        return "/" + "/".join(rev.get(x, f"?{x}") for x in p.split("/"))

    decoded = []
    interesting = []
    for codepath, entries in vfs.items():
        p = decpath(codepath)
        decoded.append(p)
        if re.search(r"/(src|views|public|package\.json)|express|body-parser|multer|ws|cookie", p):
            interesting.append({"path": p, "entries": entries})
    result.update({
        "entry": entry,
        "docomp": docomp,
        "vfs_entries": len(vfs),
        "interesting_paths": interesting[:500],
    })
    return result


def main():
    OUT.mkdir(exist_ok=True)
    report = {"text": [], "binary": [], "pkg_vfs": []}
    for p in sorted(DIST.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(DIST)
        if p.stat().st_size < 2_000_000 and rel.suffix in {".js", ".json", ".html", ".css", ".sh", ".yml", ".c", ".dockerignore", ".gitignore"}:
            report["text"].append(scan_text_file(p))
    for name in BIN_NAMES:
        p = DIST / "bin" / name
        if p.exists():
            report["binary"].append(scan_binary(p))
            report["pkg_vfs"].append(pkg_vfs_summary(p))

    concise = {
        "text_hit_files": [
            {"path": r["path"], "hits": len(r.get("hits", []))}
            for r in report["text"]
            if r.get("hits")
        ],
        "binary_hit_counts": [
            {"path": r["path"], "hits": len(r.get("hits", [])), "strings": r.get("string_count")}
            for r in report["binary"]
        ],
        "pkg_vfs": [
            {"path": r["path"], "vfs_entries": r.get("vfs_entries"), "interesting_paths": len(r.get("interesting_paths", [])), "markers": r.get("markers")}
            for r in report["pkg_vfs"]
        ],
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2))
    (OUT / "summary.json").write_text(json.dumps(concise, indent=2))
    print(json.dumps(concise, indent=2))


if __name__ == "__main__":
    main()
