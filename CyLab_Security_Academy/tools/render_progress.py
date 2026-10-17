#!/usr/bin/env python3
"""Render PROGRESS_150.md dashboard from run_state.json (queue + backfill)."""
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

WS = Path(__file__).resolve().parent.parent

ORDER = {"running": 0, "queued": 1, "failed": 2, "solved": 3}


def fmt_dur(c: dict) -> str:
    dur = c.get("duration_sec")
    if dur is not None:
        return f"{dur // 60}m{dur % 60:02d}s" if dur >= 60 else f"{dur}s"
    if c.get("status") == "running" and c.get("started_at"):
        try:
            st = datetime.fromisoformat(c["started_at"].replace("Z", "+00:00"))
            el = int((datetime.now(timezone.utc) - st).total_seconds())
            return f"đang {el // 60}m"
        except ValueError:
            pass
    return "-"


def sort_key(c: dict):
    return (ORDER.get(c["status"], 4), c["difficulty"], c["points"], c["id"])


def section(lines: list, title: str, items: list, extra_cols: bool = False) -> Counter:
    cnt = Counter(c["status"] for c in items)
    lines += [
        f"## {title}",
        "",
        f"- Tổng: **{len(items)}** | queued: {cnt.get('queued', 0)}"
        f" | running: {cnt.get('running', 0)} | solved: {cnt.get('solved', 0)}"
        f" | failed: {cnt.get('failed', 0)}",
        "",
        "| ID | Bài | Cat | Diff | Pts | Status | Flag | Thời gian | Ghi chú |",
        "| --: | :--- | :--- | :--- | --: | :--- | :--- | :--- | :--- |",
    ]
    for c in sorted(items, key=sort_key):
        note = c.get("blocker") or ""
        if not note and c.get("missing"):
            note = "thiếu: " + ",".join(m.split("/")[-1] for m in c["missing"])
        lines.append(
            f"| {c['id']} | {c['name'][:30]} | {c['category'][:10]} | {c['difficulty']}"
            f" | {c['points']} | {c['status']} | {(c.get('flag') or '')[:26]}"
            f" | {fmt_dur(c)} | {note[:44]} |")
    lines.append("")
    return cnt


def main() -> None:
    state = json.loads((WS / "run_state.json").read_text())
    queue = state["queue"]
    backfill = state.get("backfill", [])
    instances = state.get("instances", [])
    qcnt = Counter(c["status"] for c in queue)
    icnt = Counter(c["status"] for c in instances)
    diff_cnt = Counter(c["difficulty"] for c in queue + instances if c["status"] == "solved")

    lines = [
        "# PROGRESS 150 — CyLab Phase 1",
        "",
        f"- Cập nhật: `{datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%SZ')}`",
        f"- **Queue giải mới (no-instance)**: {len(queue)} bài — solved mới: **{qcnt.get('solved', 0)}**"
        f" (running {qcnt.get('running', 0)} · queued {qcnt.get('queued', 0)}"
        f" · failed {qcnt.get('failed', 0)})",
        f"- **Lane instance (1 agent tuần tự)**: {len(instances)} bài — solved mới: **{icnt.get('solved', 0)}**"
        f" (running {icnt.get('running', 0)} · queued {icnt.get('queued', 0)}"
        f" · failed {icnt.get('failed', 0)})",
        f"- **Backfill (làm lại hoàn thiện artifacts)**: {len(backfill)} bài no-instance",
        "",
        "## Quota 50/50/50 (chỉ tính solve MỚI xác nhận platform)",
        "",
        "| Difficulty | Solved | Quota | Còn thiếu |",
        "| :--- | :-: | :-: | :-: |",
    ]
    for d in ("easy", "medium", "hard"):
        quota = state["quota"][d]
        lines.append(f"| {d} | {diff_cnt.get(d, 0)} | {quota} | {max(0, quota - diff_cnt.get(d, 0))} |")
    lines.append("")
    section(lines, f"Queue giải mới — no-instance ({len(queue)} bài)", queue)
    section(lines, f"Lane instance — tuần tự, 1 instance/lúc ({len(instances)} bài)", instances)
    section(lines, f"Backfill — làm lại hoàn thiện artifacts ({len(backfill)} bài)", backfill)
    (WS / "PROGRESS_150.md").write_text("\n".join(lines) + "\n")
    print(f"wrote PROGRESS_150.md: queue {len(queue)} (solved {qcnt.get('solved', 0)}), "
          f"instances {len(instances)} (solved {icnt.get('solved', 0)}), "
          f"backfill {len(backfill)}")


if __name__ == "__main__":
    main()
