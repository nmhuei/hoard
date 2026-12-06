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
CHAL = ROOT.parents[1]
HANDOUT = CHAL / "handout/captured-live"
OUT = ROOT / "client-derived-route-probe"
UA = "codex-cucumber-client-derived-route/08"
FLAG_RE = re.compile(r"NHNC\{[^}\r\n]{1,220}\}")

# Source/data disclosure lanes are explicitly dead. This probe only uses client-exposed
# application/API paths, not traversal or server-source filenames.
DEAD_PREFIXES = ("/data", "/game", "/static")
DEAD_NAMES = {"/app.py", "/main.py", "/config.py", "/server.py"}


def redact(text):
    if text is None:
        return text
    text = str(text)
    text = FLAG_RE.sub("<redacted-flag-like>", text)
    text = re.sub(r"(ctfd_)[0-9a-f]{48,}", r"\1<redacted>", text)
    return re.sub(r"([A-Za-z0-9_.=-]{48,})", lambda m: f"<redacted:{len(m.group(1))}>", text)


def mine_paths():
    paths = set()
    sources = {}
    for path in sorted(HANDOUT.glob("*")):
        if not path.is_file() or path.suffix.lower() not in {".js", ".html", ".css", ".json", ".txt"}:
            continue
        text = path.read_text(errors="replace")
        for match in re.finditer(r"['\"`](/[^'\"`<>\s]{1,120})['\"`]", text):
            candidate = match.group(1)
            paths.add(candidate)
            sources.setdefault(candidate, set()).add(path.name)
        for match in re.finditer(r"(?<![A-Za-z0-9])(/api/[A-Za-z0-9_./?=&%-]{1,120})", text):
            candidate = match.group(1).rstrip(".,;)\\")
            paths.add(candidate)
            sources.setdefault(candidate, set()).add(path.name)

    # Add client asset paths and safe app endpoints explicitly, in case minification hid quotes.
    paths.update(("/", "/robots.txt", "/.history", "/game.js", "/styles.css", "/Mutsumi.ico"))
    for p in list(paths):
        sources.setdefault(p, set()).add("explicit")

    filtered = []
    for p in sorted(paths):
        if not p.startswith("/"):
            continue
        bare = p.split("?", 1)[0]
        if bare in DEAD_NAMES or any(bare == x or bare.startswith(x + "/") for x in DEAD_PREFIXES):
            continue
        if ".." in p or "%2e" in p.lower() or "\\" in p:
            continue
        filtered.append(p)
    return filtered, {p: sorted(sources.get(p, [])) for p in filtered}


def known_hosts():
    hosts = {
        "chal3.teagod.tech:8001",
        "0581bf3c71cb4601a2010860c8e3ba490.chal3.teagod.tech:8001",
        "3fde99a1e0bf4be8ba3de33d3a6265e50.chal3.teagod.tech:8001",
        "9f3700970a214334be8045de7253c5b40.chal3.teagod.tech:8001",
        "b722f3b52ca342aabdb6a6ba9c2ebe490.chal3.teagod.tech:8001",
    }
    for summary in ROOT.glob("*/*summary*.json"):
        try:
            text = summary.read_text(errors="replace")
        except OSError:
            continue
        for host in re.findall(r"https?://([a-z0-9.-]+\.chal3\.teagod\.tech:8001)", text):
            hosts.add(host)
    return sorted(hosts)


def request(host, path):
    url = "http://" + host + path
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json,text/html,*/*"}, method="GET")
    start = time.time()
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            raw = resp.read(120000)
            status = resp.status
            hdrs = dict(resp.headers.items())
    except urllib.error.HTTPError as e:
        raw = e.read(120000)
        status = e.code
        hdrs = dict(e.headers.items())
    except Exception as e:
        return {"host": host, "path": path, "error": repr(e), "elapsed_ms": round((time.time() - start) * 1000, 2)}
    text = raw.decode("utf-8", "replace")
    return {
        "host": host,
        "path": path,
        "status": status,
        "elapsed_ms": round((time.time() - start) * 1000, 2),
        "content_type": hdrs.get("Content-Type", ""),
        "body_len": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "headers": {k: redact(v) for k, v in hdrs.items() if k.lower() in ("content-type", "server", "set-cookie", "location")},
        "flags": [redact(x) for x in FLAG_RE.findall(text)],
        "markers": [m for m in ("CTF-Instancer", "action_token", "cucumbers", "flag-cucumber", "SimpleHTTPRequest", "Error response", "Internal server error") if m.lower() in text.lower()],
        "preview": redact(text[:500]),
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    paths, sources = mine_paths()
    hosts = known_hosts()
    rows = []
    # Keep this bounded: exact client-derived paths across known hosts only.
    for host in hosts:
        for path in paths:
            rows.append(request(host, path))
    interesting = [
        r for r in rows
        if r.get("flags")
        or "action_token" in (r.get("markers") or [])
        or "cucumbers" in (r.get("markers") or [])
        or "flag-cucumber" in (r.get("markers") or [])
        or (r.get("status") not in (200, 404) and not (r.get("status") == 301))
        or (r.get("status") == 200 and "CTF-Instancer" not in (r.get("markers") or []) and r.get("path") not in ("/",))
    ]
    summary = {
        "started_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "paths": paths,
        "sources": sources,
        "hosts": hosts,
        "rows": rows,
        "interesting": interesting,
    }
    out = OUT / ("summary-" + time.strftime("%Y%m%d-%H%M%S") + ".json")
    out.write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    print(json.dumps({"summary": str(out.relative_to(ROOT)), "path_count": len(paths), "host_count": len(hosts), "interesting": interesting[:40]}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
