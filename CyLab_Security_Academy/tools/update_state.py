#!/usr/bin/env python3
"""Update one challenge entry in run_state.json (orchestrator bookkeeping).

Tìm entry trong cả `queue` (giải mới) lẫn `backfill` (làm lại hoàn thiện artifact).
"""
import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

STATE = Path(__file__).resolve().parent.parent / "run_state.json"


def find_entry(state: dict, cid: int):
    for arr in ("queue", "backfill", "instances"):
        for c in state.get(arr, []):
            if c["id"] == cid:
                return c
    return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--id", type=int, required=True)
    ap.add_argument("--status", choices=["queued", "running", "solved", "failed"])
    ap.add_argument("--flag")
    ap.add_argument("--submit", help="platform submit response snippet")
    ap.add_argument("--writeup", action="append", default=[], help="writeup URL (lặp lại được)")
    ap.add_argument("--session")
    ap.add_argument("--blocker")
    ap.add_argument("--retries", type=int)
    args = ap.parse_args()

    state = json.loads(STATE.read_text())
    entry = find_entry(state, args.id)
    if entry is None:
        print(f"id {args.id} not in queue/backfill")
        return 2
    if args.status:
        entry["status"] = args.status
    if args.flag is not None:
        entry["flag"] = args.flag
    if args.submit is not None:
        entry["submit_response"] = args.submit
    if args.writeup:
        entry["writeup_urls"] = args.writeup
    if args.session:
        entry["session"] = args.session
    if args.blocker is not None:
        entry["blocker"] = args.blocker
    if args.retries is not None:
        entry["retries"] = args.retries
    entry["updated_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    STATE.write_text(json.dumps(state, indent=2))
    print(f"updated #{args.id} [{entry['kind']}]: status={entry['status']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
