#!/usr/bin/env python3
"""Build run queues + difficulty map for CyLab 150-run phase 1.

Ba lane trong run_state.json:
- queue:     unsolved, KHÔNG cần instance (kind=new) — pool 10 agent.
- backfill:  solved nhưng thiếu artifact bắt buộc, KHÔNG cần instance
             (kind=backfill) — pool 10 agent làm lại hoàn thiện.
- instances: mọi bài cần instance (kind=new: unsolved; kind=backfill: solved
             thiếu artifact) — 1 agent riêng chạy tuần tự (platform giới hạn
             1 instance/lúc).

Merge với run_state.json cũ: giữ status/timing/flag/session của entry đã có,
và giữ lại entry solved/failed (kể cả khi metadata đã hết thiếu sót) để phục vụ
bảng thống kê thời gian.

Artifact bắt buộc (theo challenge/NOTE.md): flag.txt · solver/solve.py ·
writeup/README.md · script/analysis.md · script/worker-report.json.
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

KEEP_FIELDS = ("status", "flag", "submit_response", "writeup_urls", "session", "retries",
               "blocker", "started_at", "last_started_at", "finished_at",
               "duration_sec", "attempts", "updated_at")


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
        "started_at": None,
        "last_started_at": None,
        "finished_at": None,
        "duration_sec": None,
        "attempts": 0,
        "updated_at": None,
    }


def missing_artifacts(root: Path) -> list[str]:
    return [rel for rel in REQUIRED_ARTIFACTS if not (root / rel).exists()]


def main() -> None:
    prev: dict[int, tuple[str, dict]] = {}
    if (WS / "run_state.json").exists():
        try:
            prev_state = json.loads((WS / "run_state.json").read_text())
            for arr in ("queue", "backfill", "instances"):
                for c in prev_state.get(arr, []) or []:
                    prev[int(c["id"])] = (arr, c)
        except (json.JSONDecodeError, KeyError, ValueError):
            prev = {}

    queue: list[dict] = []
    backfill: list[dict] = []
    instances: list[dict] = []
    scanned: dict[int, dict] = {}
    for meta_path in sorted(glob.glob(str(WS / "*" / "*" / "metadata.json"))):
        meta = json.loads(Path(meta_path).read_text())
        inst = needs_instance(meta)
        solved = is_solved(meta)
        miss = missing_artifacts(Path(meta_path).parent) if solved else []
        scanned[int(meta["id"])] = {"meta": meta, "solved": solved, "missing": miss}
        if solved:
            if not miss:
                continue
            entry = base_entry(meta, meta_path, "backfill")
            entry["missing"] = miss
            entry["flag"] = stored_flag(meta)
            entry["submit_response"] = "previously submitted_correct"
            (instances if inst else backfill).append(entry)
            continue
        (instances if inst else queue).append(base_entry(meta, meta_path, "new"))

    lists = {"queue": queue, "backfill": backfill, "instances": instances}

    # 1) merge trạng thái/timing cũ vào entry mới sinh
    for c in queue + backfill + instances:
        p = prev.get(c["id"])
        if p:
            for k in KEEP_FIELDS:
                if k in p[1]:
                    c[k] = p[1][k]

    # 2) giữ lại entry không còn được sinh lại (đã solved + đủ artifact, kể cả khi
    #    orchestrator chưa kịp chuyển status sang solved)
    seen = {c["id"] for c in queue + backfill + instances}
    kept = 0
    for cid, (arr, old) in prev.items():
        if cid in seen:
            continue
        info = scanned.get(cid)
        if info and info["solved"] and not info["missing"]:
            old["status"] = "solved"
            if not old.get("flag"):
                old["flag"] = stored_flag(info["meta"])
            if not old.get("submit_response"):
                old["submit_response"] = "metadata: submitted_correct"
            lists[arr].append(old)
            kept += 1
        elif old.get("status") in ("solved", "failed"):
            lists[arr].append(old)
            kept += 1

    order = {"easy": 0, "medium": 1, "hard": 2}

    def key(c: dict):
        return (order[c["difficulty"]], c["points"], c["id"])

    for arr in lists.values():
        arr.sort(key=key)

    state = {
        "schema": 4,
        "run": "phase1",
        "workspace": str(WS),
        "created_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "pool_size": 10,
        "backfill_slots_max": 3,
        "instance_lane": 1,
        "quota": {"easy": 50, "medium": 50, "hard": 50},
        "queue": queue,
        "backfill": backfill,
        "instances": instances,
    }
    (WS / "run_state.json").write_text(json.dumps(state, indent=2))

    diff_map = {str(c["id"]): {"name": c["name"], "points": c["points"],
                               "difficulty": c["difficulty"], "kind": c["kind"],
                               "lane": "instance" if c in instances else "local"}
                for c in queue + backfill + instances}
    (WS / "difficulty_map.json").write_text(json.dumps(diff_map, indent=2, sort_keys=True))

    def summary(name: str, arr: list[dict]) -> None:
        cnt = Counter(c["difficulty"] for c in arr if c["status"] in ("queued", "running"))
        kinds = Counter(c["kind"] for c in arr if c["status"] in ("queued", "running"))
        print(f"{name}: {len(arr)} tổng — còn phải làm {sum(cnt.values())}"
              f" (new {kinds.get('new', 0)} · backfill {kinds.get('backfill', 0)})")
        for d in ("easy", "medium", "hard"):
            print(f"  {d}: {cnt[d]}")

    summary("queue (no-instance)", queue)
    summary("backfill (no-instance)", backfill)
    summary("instances (1 agent tuần tự)", instances)
    if kept:
        print(f"giữ lại lịch sử solved/failed: {kept}")


if __name__ == "__main__":
    main()
