#!/usr/bin/env python3
from __future__ import annotations

import json
import subprocess
import time
from pathlib import Path


OUT = Path(__file__).resolve().parent / "denny_network_probe"
RAW = OUT / "raw"
TEXT = OUT / "text"

ENDPOINTS = {
    "user": "/users/denny200897",
    "followers": "/users/denny200897/followers?per_page=100",
    "following": "/users/denny200897/following?per_page=100",
    "orgs": "/users/denny200897/orgs?per_page=100",
    "events": "/users/denny200897/events/public?per_page=100",
    "received_events": "/users/denny200897/received_events/public?per_page=100",
    "gists": "/users/denny200897/gists?per_page=100",
    "starred": "/users/denny200897/starred?per_page=100",
}

CODE_QUERIES = [
    '"denny.lin.33344" user:denny200897',
    '"denny.lin" user:denny200897',
    '"33344" user:denny200897',
    '"200897" user:denny200897',
    '"20080907" user:denny200897',
    '"2008-09-07" user:denny200897',
    '"09/07" user:denny200897',
    '"0907" user:denny200897',
    '"9月7" user:denny200897',
    '"生日" user:denny200897',
    '"birthday" user:denny200897',
    '"birth" user:denny200897',
    '"NHNC" user:denny200897',
    '"Guessy" user:denny200897',
    '"guessy" user:denny200897',
    '"whale" user:denny200897',
    '"yhw.tw/site" user:denny200897',
    '"before he kicks me out" user:denny200897',
    '"Harvard" user:denny200897',
    '"建國" user:denny200897',
]


def run_gh(args: list[str]) -> tuple[int, str, str]:
    proc = subprocess.run(["gh", *args], text=True, capture_output=True, timeout=30)
    return proc.returncode, proc.stdout, proc.stderr


def write_json_or_text(name: str, stdout: str, stderr: str, rc: int) -> object:
    (RAW / f"{name}.stdout").write_text(stdout, encoding="utf-8")
    (RAW / f"{name}.stderr").write_text(stderr, encoding="utf-8")
    (RAW / f"{name}.rc").write_text(str(rc), encoding="utf-8")
    try:
        data = json.loads(stdout)
    except Exception:
        data = {"raw": stdout}
    (TEXT / f"{name}.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return data


def main() -> int:
    RAW.mkdir(parents=True, exist_ok=True)
    TEXT.mkdir(parents=True, exist_ok=True)
    summary: dict[str, object] = {"endpoints": {}, "code_search": []}

    for name, endpoint in ENDPOINTS.items():
        rc, out, err = run_gh(["api", endpoint])
        data = write_json_or_text(f"endpoint_{name}", out, err, rc)
        if isinstance(data, list):
            summary["endpoints"][name] = {"rc": rc, "count": len(data)}
        elif isinstance(data, dict):
            summary["endpoints"][name] = {
                "rc": rc,
                "keys": sorted(data.keys())[:30],
                "message": data.get("message"),
            }
        else:
            summary["endpoints"][name] = {"rc": rc, "type": type(data).__name__}
        time.sleep(0.3)

    for i, query in enumerate(CODE_QUERIES):
        safe = f"code_{i:02d}"
        rc, out, err = run_gh(["api", "-X", "GET", "search/code", "-f", f"q={query}", "-f", "per_page=10"])
        data = write_json_or_text(safe, out, err, rc)
        item = {"query": query, "rc": rc, "stderr": err.strip()}
        if isinstance(data, dict):
            item["total_count"] = data.get("total_count")
            item["message"] = data.get("message")
            item["items"] = [
                {
                    "name": it.get("name"),
                    "path": it.get("path"),
                    "repo": (it.get("repository") or {}).get("full_name"),
                    "html_url": it.get("html_url"),
                }
                for it in data.get("items", [])[:10]
            ]
        summary["code_search"].append(item)
        time.sleep(1.1)

    # Condense public events into a readable timeline.
    events = json.loads((RAW / "endpoint_events.stdout").read_text(encoding="utf-8") or "[]")
    timeline = []
    if isinstance(events, list):
        for ev in events[:100]:
            timeline.append(
                {
                    "created_at": ev.get("created_at"),
                    "type": ev.get("type"),
                    "repo": (ev.get("repo") or {}).get("name"),
                    "actor": (ev.get("actor") or {}).get("login"),
                    "payload_keys": sorted((ev.get("payload") or {}).keys()),
                }
            )
    summary["public_event_timeline"] = timeline

    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
