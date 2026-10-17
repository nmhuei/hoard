#!/usr/bin/env python3
"""Verify a solved CyLab challenge folder against NOTE.md artifact rules.

Checks: metadata solved · flag.txt đúng flag · solver/solve.py (không còn TODO
template, ≥400B) · writeup/README.md (≥1000B, có flag, không còn placeholder,
Research Trail có dẫn chứng URL ngoài hoặc tuyên bố không có writeup) ·
script/analysis.md (≥200B) · script/worker-report.json (local_verification=passed).
Optional --replay chạy lại solver/solve.py và đối chiếu flag.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

WS = Path(__file__).resolve().parent.parent

# Placeholder của template workspace — bài nộp phải KHÔNG còn các chuỗi này
SOLVER_TEMPLATE_MARKERS = ("TODO: Solution script", "TODO: Exploit logic here")
WRITEUP_TEMPLATE_MARKERS = ("Document reverse engineering, source code review",)
NO_WRITEUP_MARKERS = ("no public writeup", "no writeup found", "không tìm thấy writeup")
EXT_URL_RE = re.compile(r"https?://[\w.-]+\.[A-Za-z]{2,}")


def expected_flag(meta: dict | None) -> str | None:
    if not meta:
        return None
    fl = ((meta.get("status") or {}).get("flag")) or {}
    val = str(fl.get("value") or "").strip()
    return val or (str(meta.get("submitted_flag") or "").strip() or None)


def check(root: Path, replay: bool = False, timeout: int = 120) -> dict:
    checks: dict[str, bool] = {}
    meta = None
    mp = root / "metadata.json"
    if mp.exists():
        meta = json.loads(mp.read_text())
    checks["metadata_solved"] = bool(meta) and (
        bool(meta.get("solved_by_me"))
        or (meta.get("status") or {}).get("solve") == "solved_by_me"
    )
    exp = expected_flag(meta)

    ft = root / "flag.txt"
    checks["flag_txt"] = bool(exp) and ft.exists() and exp in ft.read_text(errors="ignore")

    sp = root / "solver" / "solve.py"
    sp_ok = sp.exists() and sp.stat().st_size >= 400
    if sp_ok:
        t = sp.read_text(errors="ignore")
        if any(m in t for m in SOLVER_TEMPLATE_MARKERS):
            sp_ok = False
    checks["solver_solve_py"] = sp_ok

    wu = root / "writeup" / "README.md"
    wu_ok = wu.exists() and wu.stat().st_size >= 1000
    if wu_ok:
        t = wu.read_text(errors="ignore")
        low = t.lower()
        if any(m in t for m in WRITEUP_TEMPLATE_MARKERS):
            wu_ok = False
        if exp and exp not in t:
            wu_ok = False
        ext_urls = [u for u in EXT_URL_RE.findall(t) if "cylabacademy" not in u]
        if not ext_urls and not any(m in low for m in NO_WRITEUP_MARKERS):
            wu_ok = False  # Research Trail phải có URL ngoài hoặc tuyên bố không có writeup
    checks["writeup_readme"] = wu_ok

    an = root / "script" / "analysis.md"
    checks["script_analysis_md"] = an.exists() and an.stat().st_size >= 200

    wr = root / "script" / "worker-report.json"
    wr_ok = False
    if wr.exists():
        try:
            wr_ok = json.loads(wr.read_text()).get("local_verification") == "passed"
        except (json.JSONDecodeError, OSError):
            wr_ok = False
    checks["script_worker_report"] = wr_ok

    if replay and sp.exists():
        try:
            cp = subprocess.run([sys.executable, str(sp)], cwd=root,
                                capture_output=True, text=True, timeout=timeout)
            checks["solver_replay"] = bool(exp) and exp in (cp.stdout + cp.stderr)
        except subprocess.TimeoutExpired:
            checks["solver_replay"] = False

    return {"path": str(root), "flag": exp, "checks": checks,
            "ok": all(checks.values())}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("path", nargs="?", help="challenge folder (bỏ trống nếu dùng --all)")
    ap.add_argument("--all", action="store_true", help="verify mọi bài solved trong run_state.json")
    ap.add_argument("--replay", action="store_true", help="chạy lại solver/solve.py để tái tạo flag")
    ap.add_argument("--report", default=str(WS / "verification_report.json"))
    args = ap.parse_args()

    if args.all:
        rs = json.loads((WS / "run_state.json").read_text())
        targets = [Path(c["path"]) for c in rs["queue"] if c.get("status") == "solved"]
        targets += [Path(c["path"]) for c in rs.get("backfill", []) if c.get("status") == "solved"]
        targets += [Path(c["path"]) for c in rs.get("instances", []) if c.get("status") == "solved"]
    elif args.path:
        targets = [Path(args.path).resolve()]
    else:
        ap.error("provide challenge path or --all")

    results = [check(t, replay=args.replay) for t in targets]
    for r in results:
        missing = [k for k, v in r["checks"].items() if not v]
        tag = "PASS" if r["ok"] else "FAIL"
        print(f"[{tag}] {r['path']}" + (f"  missing: {', '.join(missing)}" if missing else ""))
    Path(args.report).write_text(json.dumps(results, indent=2))
    fails = sum(1 for r in results if not r["ok"])
    print(f"total={len(results)} fail={fails} report={args.report}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
