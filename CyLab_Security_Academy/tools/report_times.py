#!/usr/bin/env python3
"""Render TIME_STATS.md — bảng thống kê thời gian từng bài từ run_state.json."""
import json
from datetime import datetime, timezone
from pathlib import Path

WS = Path(__file__).resolve().parent.parent
STATE = WS / "run_state.json"
EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)


def parse_ts(s):
    if not s:
        return None
    try:
        return datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return None


def human(sec) -> str:
    if sec is None:
        return "-"
    sec = int(sec)
    if sec < 60:
        return f"{sec}s"
    if sec < 3600:
        return f"{sec // 60}m{sec % 60:02d}s"
    return f"{sec // 3600}h{(sec % 3600) // 60:02d}m"


def fmt(ts) -> str:
    return ts.strftime("%H:%M:%S") if ts else "-"


def main() -> None:
    state = json.loads(STATE.read_text())
    now = datetime.now(timezone.utc)
    rows = []
    for lane in ("queue", "backfill", "instances"):
        for c in state.get(lane, []):
            st = parse_ts(c.get("started_at"))
            ft = parse_ts(c.get("finished_at"))
            dur = c.get("duration_sec")
            running = False
            if dur is None and st and c.get("status") == "running":
                dur = int((now - st).total_seconds())
                running = True
            if st is None and c.get("status") == "queued":
                continue
            rows.append((lane, c, st, ft, dur, running))

    rows.sort(key=lambda r: r[2] or EPOCH)

    lines = [
        "# TIME STATS — CyLab run",
        "",
        f"- Cập nhật: `{now.strftime('%Y-%m-%d %H:%M:%SZ')}`",
        f"- Tổng số bài đã bắt đầu: **{len(rows)}**",
        "",
        "| ID | Bài | Lane | Diff | Pts | Status | Lần | Bắt đầu (UTC) | Kết thúc (UTC) | Thời lượng |",
        "| --: | :--- | :--- | :--- | --: | :--- | --: | :--- | :--- | :--- |",
    ]
    for lane, c, st, ft, dur, running in rows:
        lines.append(
            f"| {c['id']} | {c['name'][:32]} | {lane} | {c['difficulty']} | {c['points']}"
            f" | {c['status']} | {c.get('attempts') or '-'} | {fmt(st)}"
            f" | {fmt(ft) if not running else '…'}"
            f" | {human(dur)}{' (đang chạy)' if running else ''} |")

    lines += ["", "## Tổng hợp theo lane", "",
              "| Lane | Xong | Tổng thời gian | TB/bài | Max | Min |",
              "| :--- | :-: | :--- | :--- | :--- | :--- |"]
    for lane in ("queue", "backfill", "instances"):
        durs = [c.get("duration_sec") for c in state.get(lane, [])
                if c.get("status") in ("solved", "failed") and c.get("duration_sec") is not None]
        n = len(durs)
        lines.append(
            f"| {lane} | {n} | {human(sum(durs)) if n else '-'} | {human(sum(durs) // n) if n else '-'}"
            f" | {human(max(durs)) if n else '-'} | {human(min(durs)) if n else '-'} |")
    (WS / "TIME_STATS.md").write_text("\n".join(lines) + "\n")
    print(f"wrote TIME_STATS.md: {len(rows)} bài có mốc thời gian")


if __name__ == "__main__":
    main()
