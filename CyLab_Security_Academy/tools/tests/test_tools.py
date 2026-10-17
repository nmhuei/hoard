#!/usr/bin/env python3
"""Stdlib checks for CyLab run tooling. Run: python3 tools/tests/test_tools.py"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent
WS = TOOLS.parent


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, *args], cwd=WS, capture_output=True, text=True)


def test_build_queue() -> None:
    r = run(str(TOOLS / "build_queue.py"))
    assert r.returncode == 0, r.stderr
    state = json.loads((WS / "run_state.json").read_text())
    queue, backfill, instances = state["queue"], state["backfill"], state["instances"]

    assert 150 <= len(queue) <= 180, f"queue size bất thường: {len(queue)}"
    assert 70 <= len(backfill) <= 100, f"backfill size bất thường: {len(backfill)}"
    assert 250 <= len(instances) <= 285, f"instances size bất thường: {len(instances)}"

    qids = {c["id"] for c in queue}
    assert 14 not in qids, "droids1 đã solved, phải bị loại khỏi queue"
    assert 2 not in qids, "b00tl3gRSA2 cần instance, không được nằm queue"
    assert 44 in qids, "Glory of the Garden phải có trong queue"
    assert 58 not in qids and 79 not in qids, "đã solved thật, không được nằm queue"

    iids = {c["id"] for c in instances}
    assert 2 in iids, "b00tl3gRSA2 (instance) phải nằm trong instances"
    assert 88 in iids, "Web Gauntlet (instance) phải nằm trong instances"

    assert all(c["status"] == "queued" for c in queue + backfill + instances)
    assert all(c["kind"] == "new" for c in queue)
    assert all(c["kind"] == "backfill" and c["missing"] for c in backfill)
    assert {c["difficulty"] for c in queue} == {"easy", "medium", "hard"}
    print(f"test_build_queue OK: queue {len(queue)} | backfill {len(backfill)} | instances {len(instances)}")


def test_update_and_render() -> None:
    assert run(str(TOOLS / "update_state.py"), "--id", "44", "--status", "running",
               "--session", "test-session").returncode == 0
    e = next(c for c in json.loads((WS / "run_state.json").read_text())["queue"] if c["id"] == 44)
    assert e["status"] == "running" and e["session"] == "test-session"
    assert run(str(TOOLS / "update_state.py"), "--id", "44", "--status", "queued").returncode == 0

    # backfill entry
    assert run(str(TOOLS / "update_state.py"), "--id", "91", "--status", "running").returncode == 0
    b = next(c for c in json.loads((WS / "run_state.json").read_text())["backfill"] if c["id"] == 91)
    assert b["status"] == "running" and b["kind"] == "backfill"
    assert run(str(TOOLS / "update_state.py"), "--id", "91", "--status", "queued").returncode == 0

    # instance entry
    assert run(str(TOOLS / "update_state.py"), "--id", "88", "--status", "running").returncode == 0
    i = next(c for c in json.loads((WS / "run_state.json").read_text())["instances"] if c["id"] == 88)
    assert i["status"] == "running"
    assert run(str(TOOLS / "update_state.py"), "--id", "88", "--status", "queued").returncode == 0

    r = run(str(TOOLS / "render_progress.py"))
    assert r.returncode == 0, r.stderr
    text = (WS / "PROGRESS_150.md").read_text()
    assert "## Quota 50/50/50" in text and "Lane instance" in text
    print("test_update_and_render OK")


def test_verify_fixture() -> None:
    d = Path(tempfile.mkdtemp(prefix="cylab_verify_test_"))
    for sub in ("solver", "script", "writeup"):
        (d / sub).mkdir()
    flag = "academy{fixture_ok}"
    (d / "metadata.json").write_text(json.dumps({
        "id": "999", "name": "fixture", "solved_by_me": True,
        "status": {"solve": "solved_by_me", "flag": {"value": flag}}}))
    (d / "flag.txt").write_text(flag)
    (d / "solver" / "solve.py").write_text(f"print('{flag}')\n")
    (d / "script" / "analysis.md").write_text("fixture\n")
    (d / "script" / "worker-report.json").write_text(
        json.dumps({"local_verification": "passed", "summary": "fixture"}))
    (d / "writeup" / "README.md").write_text("w " * 120 + flag + "\n")
    rep = d / "rep.json"
    r = run(str(TOOLS / "verify_challenge.py"), str(d), "--report", str(rep))
    assert r.returncode == 0 and "[PASS]" in r.stdout, r.stdout + r.stderr
    (d / "script" / "worker-report.json").unlink()
    r2 = run(str(TOOLS / "verify_challenge.py"), str(d), "--report", str(rep))
    assert r2.returncode == 1 and "script_worker_report" in r2.stdout
    print("test_verify_fixture OK")


if __name__ == "__main__":
    test_build_queue()
    test_update_and_render()
    test_verify_fixture()
    print("ALL TESTS OK")
