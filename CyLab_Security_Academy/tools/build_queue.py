#!/usr/bin/env python3
"""Build run queue + difficulty map for CyLab 150-run phase 1 (no-instance)."""
import glob
import json
import os
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

WS = Path(__file__).resolve().parent.parent


def is_solved(meta: dict) -> bool:
    if meta.get("solved_by_me"):
        return True
    return (meta.get("status") or {}).get("solve") == "solved_by_me"


def needs_instance(meta: dict) -> bool:
    ii = meta.get("instance_info") or {}
    return bool(ii.get("is_container")) or bool(ii.get("on_demand"))


def difficulty(points: int) -> str:
    if points <= 100:
        return "easy"
    if points <= 350:
        return "medium"
    return "hard"


def main() -> None:
    queue = []
    for meta_path in sorted(glob.glob(str(WS / "*" / "*" / "metadata.json"))):
        meta = json.loads(Path(meta_path).read_text())
        if is_solved(meta) or needs_instance(meta):
            continue
        queue.append({
            "id": int(meta["id"]),
            "name": meta["name"],
            "category": meta["category"],
            "points": meta["points"],
            "difficulty": difficulty(meta["points"]),
            "path": os.path.dirname(meta_path),
            "status": "queued",
            "flag": None,
            "submit_response": None,
            "writeup_urls": [],
            "session": None,
            "retries": 0,
            "blocker": None,
            "updated_at": None,
        })

    order = {"easy": 0, "medium": 1, "hard": 2}
    queue.sort(key=lambda c: (order[c["difficulty"]], c["points"], c["id"]))

    state = {
        "schema": 1,
        "run": "phase1-no-instance",
        "workspace": str(WS),
        "created_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "pool_size": 10,
        "quota": {"easy": 50, "medium": 50, "hard": 50},
        "queue": queue,
    }
    (WS / "run_state.json").write_text(json.dumps(state, indent=2))

    diff_map = {str(c["id"]): {"name": c["name"], "points": c["points"],
                               "difficulty": c["difficulty"]} for c in queue}
    (WS / "difficulty_map.json").write_text(json.dumps(diff_map, indent=2, sort_keys=True))

    cnt = Counter(c["difficulty"] for c in queue)
    print(f"total queued: {len(queue)}")
    for d in ("easy", "medium", "hard"):
        print(f"  {d}: {cnt[d]}")


if __name__ == "__main__":
    main()
