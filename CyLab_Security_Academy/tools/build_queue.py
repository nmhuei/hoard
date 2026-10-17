#!/usr/bin/env python3
"""Build run queue + backfill list + difficulty map for CyLab 150-run phase 1.

- queue:    unsolved, no-instance challenges (kind=new) — cần giải mới.
- backfill: đã solved nhưng thiếu artifact bắt buộc (kind=backfill) — phải làm
            lại để hoàn thiện flag.txt / solver/solve.py / writeup/README.md /
            script/analysis.md / script/worker-report.json.
"""
import glob
import json
import os
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

WS = Path(__file__).resolve().parent.parent

REQUIRED_ARTIFACTS = [
    "flag.txt",
    "solver/solve.py",
    "writeup/README.md",
    "script/analysis.md",
    "script/worker-report.json",
]


def is_solved(meta: dict) -> bool:
    return bool(meta.get("solved_by_me")) or (meta.get("status") or {}).get("solve") == "solved_by_me"


def stored_flag(meta: dict) -> str | None:
    fl = ((meta.get("status") or {}).get("flag")) or {}
    return str(fl.get("value") or "").strip() or None


def needs_instance(meta: dict) -> bool:
    ii = meta.get("instance_info") or {}
    return bool(ii.get("is_container")) or bool(ii.get("on_demand"))


def difficulty(points: int) -> str:
    if points <= 100:
        return "easy"
    if points <= 350:
        return "medium"
    return "hard"


def base_entry(meta: dict, meta_path: str, kind: str) -> dict:
    return {
        "id": int(meta["id"]),
        "name": meta["name"],
        "category": meta["category"],
        "points": meta["points"],
        "difficulty": difficulty(meta["points"]),
        "path": os.path.dirname(meta_path),
        "kind": kind,
        "status": "queued",
        "flag": None,
        "submit_response": None,
        "writeup_urls": [],
        "session": None,
        "retries": 0,
        "blocker": None,
        "updated_at": None,
    }


def missing_artifacts(root: Path) -> list[str]:
    return [rel for rel in REQUIRED_ARTIFACTS if not (root / rel).exists()]


def main() -> None:
    queue: list[dict] = []
    backfill: list[dict] = []
    bf_instance = 0
    for meta_path in sorted(glob.glob(str(WS / "*" / "*" / "metadata.json"))):
        meta = json.loads(Path(meta_path).read_text())
        if is_solved(meta):
            root = Path(meta_path).parent
            miss = missing_artifacts(root)
            if miss:
                entry = base_entry(meta, meta_path, "backfill")
                entry["missing"] = miss
                entry["flag"] = stored_flag(meta)
                entry["submit_response"] = "previously submitted_correct"
                backfill.append(entry)
                if needs_instance(meta):
                    bf_instance += 1
            continue
        if needs_instance(meta):
            continue
        queue.append(base_entry(meta, meta_path, "new"))

    order = {"easy": 0, "medium": 1, "hard": 2}

    def key(c: dict):
        return (order[c["difficulty"]], c["points"], c["id"])

    queue.sort(key=key)
    backfill.sort(key=key)

    state = {
        "schema": 2,
        "run": "phase1-no-instance",
        "workspace": str(WS),
        "created_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "pool_size": 10,
        "backfill_slots_max": 3,
        "quota": {"easy": 50, "medium": 50, "hard": 50},
        "queue": queue,
        "backfill": backfill,
    }
    (WS / "run_state.json").write_text(json.dumps(state, indent=2))

    diff_map = {str(c["id"]): {"name": c["name"], "points": c["points"],
                               "difficulty": c["difficulty"], "kind": c["kind"]}
                for c in queue + backfill}
    (WS / "difficulty_map.json").write_text(json.dumps(diff_map, indent=2, sort_keys=True))

    cnt = Counter(c["difficulty"] for c in queue)
    miss_cnt: Counter = Counter()
    for b in backfill:
        for rel in b["missing"]:
            miss_cnt[rel] += 1
    print(f"queue (new solves): {len(queue)}")
    for d in ("easy", "medium", "hard"):
        print(f"  {d}: {cnt[d]}")
    print(f"backfill (solved thiếu artifacts): {len(backfill)} (cần instance: {bf_instance})")
    for rel in REQUIRED_ARTIFACTS:
        if miss_cnt[rel]:
            print(f"  thiếu {rel}: {miss_cnt[rel]}")


if __name__ == "__main__":
    main()
