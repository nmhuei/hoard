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
SOLVE_DIR = CHALLENGE_DIR / "solve"
MAX_FILE_BYTES = 2_000_000
MAX_HITS_PER_FILE = 20
TEXT_SUFFIXES = {
    ".md",
    ".txt",
    ".json",
    ".jsonl",
    ".log",
    ".out",
    ".html",
    ".js",
    ".css",
    ".py",
    ".sh",
}
SKIP_NAMES = {"__pycache__"}
SKIP_DIRS = {"__pycache__", "attempt-artifact-flag-host-sweep"}
IGNORE_FLAG_SUBSTRINGS = {"SYNTHETIC_FLAG_DO_NOT_REPORT"}
FLAG_RE = re.compile(r"\b(?:NHNC|grey)\{[^}\r\n]{1,200}\}")
HOST_RE = re.compile(r"\b(?:https?://)?[0-9a-f]{16,64}[0-9]?\.chal3\.teagod\.tech(?::8001)?/?")
BASE_RE = re.compile(r"https?://chal3\.teagod\.tech(?::[0-9]+)?/?")


def stamp() -> str:
    return dt.datetime.utcnow().strftime("%Y%m%d-%H%M%S")


def rel(path: Path) -> str:
    return str(path.relative_to(CHALLENGE_DIR))


def is_text_candidate(path: Path) -> bool:
    if path.name in SKIP_NAMES or path.suffix == ".pyc":
        return False
    if path.suffix.lower() not in TEXT_SUFFIXES:
        return False
    try:
        return path.stat().st_size <= MAX_FILE_BYTES
    except OSError:
        return False


def normalize_host(raw: str) -> str:
    raw = raw.strip()
    if not raw.startswith("http"):
        raw = "http://" + raw
    if ":" not in raw.split("//", 1)[1]:
        raw = raw.rstrip("/") + ":8001/"
    return raw.rstrip("/") + "/"


def live_state(base: str) -> dict:
    url = base.rstrip("/") + "/api/state"
    try:
        req = urllib.request.Request(url, headers={"Accept": "application/json,*/*", "User-Agent": "codex-artifact-host-sweep/1.0"})
        with urllib.request.urlopen(req, timeout=6) as resp:
            body = resp.read(800).decode("utf-8", "replace")
            return {"base": base, "status": resp.status, "body_preview": body[:300].replace("\n", "\\n"), "live": "cucumbers" in body}
    except urllib.error.HTTPError as e:
        body = e.read(800).decode("utf-8", "replace")
        return {"base": base, "status": e.code, "body_preview": body[:300].replace("\n", "\\n"), "live": False}
    except Exception as e:
        return {"base": base, "status": 0, "error": f"{type(e).__name__}:{e}", "body_preview": "", "live": False}


def scan_file(path: Path) -> tuple[list[str], list[str], list[dict]]:
    text = path.read_text(encoding="utf-8", errors="replace")
    flags = sorted(set(m.group(0) for m in FLAG_RE.finditer(text)))
    flags = [f for f in flags if "..." not in f and ".*" not in f]
    flags = [f for f in flags if not any(marker in f for marker in IGNORE_FLAG_SUBSTRINGS)]
    hosts = set(normalize_host(m.group(0)) for m in HOST_RE.finditer(text))
    hosts.update(m.group(0).rstrip("/") + "/" for m in BASE_RE.finditer(text))
    line_hits = []
    for idx, line in enumerate(text.splitlines(), 1):
        if FLAG_RE.search(line) or "chal3.teagod.tech" in line:
            compact = re.sub(r"\s+", " ", line.strip())
            compact = re.sub(r"([A-Za-z0-9_-]{32,})", lambda m: f"<redacted:{len(m.group(1))} chars>", compact)
            line_hits.append({"line": idx, "text": compact[:400]})
            if len(line_hits) >= MAX_HITS_PER_FILE:
                break
    return flags, sorted(hosts), line_hits


def main() -> int:
    outdir = ATTEMPT_DIR / "attempt-artifact-flag-host-sweep" / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    records = []
    all_flags = set()
    all_hosts = set()
    for root, dirs, files in os.walk(SOLVE_DIR):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            path = Path(root) / name
            if not is_text_candidate(path):
                continue
            try:
                flags, hosts, line_hits = scan_file(path)
            except OSError:
                continue
            if not flags and not hosts and not line_hits:
                continue
            all_flags.update(flags)
            all_hosts.update(hosts)
            records.append({
                "path": rel(path),
                "flags": flags,
                "hosts": hosts,
                "line_hits": line_hits,
            })
    probes = [live_state(host) for host in sorted(all_hosts) if "example." not in host][:30]
    host_source_samples = [
        {
            "path": record["path"],
            "hosts": record["hosts"][:8],
            "line_hits": record["line_hits"][:5],
        }
        for record in sorted(records, key=lambda r: r["path"])
        if record["hosts"]
    ][:40]
    flag_records = [
        {
            "path": record["path"],
            "flags": record["flags"],
            "line_hits": record["line_hits"][:5],
        }
        for record in sorted(records, key=lambda r: r["path"])
        if record["flags"]
    ]
    summary = {
        "approach": "bounded cross-attempt artifact sweep for missed candidate flags and live chal3 hosts",
        "record_count": len(records),
        "flags": sorted(all_flags),
        "hosts": sorted(all_hosts),
        "probes": probes,
        "live": [probe for probe in probes if probe.get("live")],
        "flag_records": flag_records,
        "host_source_sample_count": len(host_source_samples),
        "host_source_samples": host_source_samples,
    }
    (outdir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if summary["flags"] or summary["live"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
