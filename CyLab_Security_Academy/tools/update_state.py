#!/usr/bin/env python3
"""Update one challenge entry in run_state.json (orchestrator bookkeeping).

Tìm entry trong queue/backfill/instances. Tự ghi mốc thời gian:
- --status running       → started_at (lần đầu), last_started_at, attempts += 1
- --status solved|failed → finished_at (nếu chưa có), duration_sec
Backfill bằng --started-at/--finished-at/--attempts (ISO UTC).
"""
import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

STATE = Path(__file__).resolve().parent.parent / "run_state.json"
ARRAYS = ("queue", "backfill", "instances")


def now_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_ts(s):
    if not s:
        return None
    try:
        return datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return None


def find_entry(state: dict, cid: int):
    for arr in ARRAYS:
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
    ap.add_argument("--started-at", help="ISO UTC (backfill thủ công)")
    ap.add_argument("--finished-at", help="ISO UTC (backfill thủ công)")
    ap.add_argument("--attempts", type=int)
    args = ap.parse_args()

    state = json.loads(STATE.read_text())
    entry = find_entry(state, args.id)
    if entry is None:
        print(f"id {args.id} not in queue/backfill/instances")
        return 2

    now = now_utc()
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
    if args.started_at:
        entry["started_at"] = args.started_at
    if args.finished_at:
        entry["finished_at"] = args.finished_at
    if args.attempts is not None:
        entry["attempts"] = args.attempts

    if args.status == "running":
        if not entry.get("started_at"):
            entry["started_at"] = now
        entry["last_started_at"] = now
        entry["attempts"] = int(entry.get("attempts") or 0) + 1
    if args.status in ("solved", "failed") and not entry.get("finished_at"):
        entry["finished_at"] = now

    st = parse_ts(entry.get("started_at"))
    ft = parse_ts(entry.get("finished_at"))
    if st and ft:
        entry["duration_sec"] = max(0, int((ft - st).total_seconds()))

    entry["updated_at"] = now
    STATE.write_text(json.dumps(state, indent=2))
    extra = f" | dur={entry['duration_sec']}s" if entry.get("duration_sec") is not None else ""
    print(f"updated #{args.id} [{entry.get('kind')}]: status={entry['status']}{extra}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
