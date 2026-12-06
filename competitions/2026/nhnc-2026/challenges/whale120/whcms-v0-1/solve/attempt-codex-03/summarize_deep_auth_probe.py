#!/usr/bin/env python3
import collections
import json
from pathlib import Path


OUT = Path("solve/attempt-codex-03/deep_auth_cookie_probe")


def main() -> None:
    results = json.loads((OUT / "probe_results.json").read_text())
    interesting = json.loads((OUT / "interesting.json").read_text())
    by_status = collections.Counter(item["response"]["status"] for item in results)
    by_event = collections.Counter()
    auth_calls = collections.Counter()
    trace_path = OUT / "trace.jsonl"
    if trace_path.exists():
        for line in trace_path.read_text(errors="replace").splitlines():
            try:
                obj = json.loads(line)
            except Exception:
                continue
            by_event[obj.get("event")] += 1
            if obj.get("event") == "auth.call":
                name = ((obj.get("data") or {}).get("name"))
                auth_calls[name] += 1

    summary = {
        "result_count": len(results),
        "interesting_count": len(interesting),
        "status_counts": dict(sorted(by_status.items())),
        "trace_event_counts": dict(sorted(by_event.items())),
        "auth_call_counts": dict(sorted(auth_calls.items())),
        "interesting_names": [
            {
                "name": item["name"],
                "method": item["response"]["method"],
                "path": item["response"]["path"],
                "status": item["response"]["status"],
                "body_len": item["response"]["body_len"],
            }
            for item in interesting[:50]
        ],
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
