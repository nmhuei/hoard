#!/usr/bin/env python3
import datetime as dt
import json
import re
import urllib.error
import urllib.request
from pathlib import Path


ATTEMPT_DIR = Path(__file__).resolve().parent
RAW_BASE = "https://raw.githubusercontent.com/Jimmy01240397/CTF-Instancer/HEAD/"
PATHS = [
    "models/auth/auth.go",
    "models/instance/map.go",
    "models/instance/port.go",
    "models/instance/subnet.go",
    "models/instance/id.go",
    "models/instance/random.go",
    "models/instance/instance.go",
    "middlewares/proxy/proxy.go",
    "utils/config/env.go",
    "utils/config/config.go",
    "utils/errutil/err.go",
    "utils/errutil/error.go",
    "go.mod",
]


def stamp() -> str:
    return dt.datetime.utcnow().strftime("%Y%m%d-%H%M%S")


def fetch(path: str) -> tuple[int, dict, str]:
    req = urllib.request.Request(RAW_BASE + path, headers={"User-Agent": "codex-instancer-complete-fetch/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status, dict(resp.headers.items()), resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers.items()), e.read().decode("utf-8", "replace")
    except Exception as e:
        return 0, {}, f"{type(e).__name__}:{e}"


def extract_symbols(text: str) -> dict:
    return {
        "functions": re.findall(r"func\s+(?:\([^)]*\)\s*)?([A-Za-z_][A-Za-z0-9_]*)\s*\(", text),
        "vars": re.findall(r"\bvar\s+([A-Za-z_][A-Za-z0-9_]*)", text),
        "mentions": sorted(set(m.group(0) for m in re.finditer(r"\b(?:Auth|Up|Down|GetInstance|genid|usermap|idmap|cf_clearance|Content-Type|Authorization|Token)\b", text))),
    }


def main() -> int:
    outdir = ATTEMPT_DIR / "instancer-source-complete-fetch" / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    records = []
    for path in PATHS:
        status, headers, text = fetch(path)
        rec = {"path": path, "status": status, "content_type": headers.get("Content-Type", ""), "symbols": extract_symbols(text), "preview": text[:1200]}
        if status == 200:
            dest = outdir / "source" / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(text, encoding="utf-8")
            rec["saved"] = str(dest.relative_to(outdir))
        records.append(rec)
    summary = {
        "approach": "fetch missing CTF-Instancer helper source files by raw-path guesses",
        "records": records,
        "fetched": [r["path"] for r in records if r["status"] == 200],
    }
    (outdir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if summary["fetched"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
