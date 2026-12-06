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


def load_state() -> dict:
    return json.loads((WS / "run_state.json").read_text())


def test_build_queue() -> None:
    r = run(str(TOOLS / "build_queue.py"))
    assert r.returncode == 0, r.stderr
    state = load_state()
    queue, backfill, instances = state["queue"], state["backfill"], state["instances"]

    active_q = [c for c in queue if c["status"] in ("queued", "running")]
    assert 150 <= len(active_q) <= 180, f"queue active size bất thường: {len(active_q)}"
    assert 70 <= len(backfill) <= 100, f"backfill size bất thường: {len(backfill)}"
    assert 250 <= len(instances) <= 285, f"instances size bất thường: {len(instances)}"

    # merge: #44 đã solved + đủ artifacts → phải được giữ lại trong lịch sử (queue lane)
    q44 = next((c for c in queue if c["id"] == 44), None)
    assert q44 is not None and q44["status"] == "solved", "#44 solved phải được preserve trong run_state"

    qids = {c["id"] for c in active_q}
    assert 14 not in qids and 2 not in qids and 44 not in qids
    assert 68 in qids, "The Numbers (68) phải có trong active queue"
    iids = {c["id"] for c in instances}
    assert 2 in iids and 88 in iids

    assert all(c["kind"] == "new" for c in queue if c["id"] not in (44,))
    assert all(c["kind"] == "backfill" and c["missing"] for c in backfill)
    assert all("started_at" in c and "attempts" in c for c in queue + backfill + instances)
    print(f"test_build_queue OK: queue active {len(active_q)} | backfill {len(backfill)} "
          f"| instances {len(instances)}")


def test_update_and_render() -> None:
    # timing tự động
    assert run(str(TOOLS / "update_state.py"), "--id", "68", "--status", "running",
               "--session", "test-session").returncode == 0
    e = next(c for c in load_state()["queue"] if c["id"] == 68)
    assert e["status"] == "running" and e["session"] == "test-session"
    assert e["started_at"] and e["last_started_at"] and int(e["attempts"]) >= 1
    assert run(str(TOOLS / "update_state.py"), "--id", "68", "--status", "queued").returncode == 0
    e = next(c for c in load_state()["queue"] if c["id"] == 68)
    assert e["started_at"], "started_at phải giữ lại sau khi reset status"

    # backfill entry
    assert run(str(TOOLS / "update_state.py"), "--id", "91", "--status", "running").returncode == 0
    b = next(c for c in load_state()["backfill"] if c["id"] == 91)
    assert b["status"] == "running" and b["kind"] == "backfill"
    assert run(str(TOOLS / "update_state.py"), "--id", "91", "--status", "queued").returncode == 0

    # instance entry
    assert run(str(TOOLS / "update_state.py"), "--id", "2", "--status", "running").returncode == 0
    i = next(c for c in load_state()["instances"] if c["id"] == 2)
    assert i["status"] == "running"
    assert run(str(TOOLS / "update_state.py"), "--id", "2", "--status", "queued").returncode == 0

    # dọn sạch timing do test tạo ra (id này chưa từng chạy thật)
    state = load_state()
    for cid in (68, 91, 2):
        e = next(c for lane in ("queue", "backfill", "instances")
                 for c in state[lane] if c["id"] == cid)
        for k in ("started_at", "last_started_at", "finished_at", "duration_sec"):
            e[k] = None
        e["attempts"] = 0
        e["updated_at"] = None
    (WS / "run_state.json").write_text(json.dumps(state, indent=2))

    r = run(str(TOOLS / "render_progress.py"))
    assert r.returncode == 0, r.stderr
    text = (WS / "PROGRESS_150.md").read_text()
    assert "## Quota 50/50/50" in text and "Lane instance" in text and "Thời gian" in text

    r2 = run(str(TOOLS / "report_times.py"))
    assert r2.returncode == 0, r2.stderr
    assert "TIME STATS" in (WS / "TIME_STATS.md").read_text()
    print("test_update_and_render OK (timing + dashboard + TIME_STATS)")


def make_fixture(d: Path):
    for sub in ("solver", "script", "writeup"):
        (d / sub).mkdir()
    flag = "academy{fixture_ok}"
    (d / "metadata.json").write_text(json.dumps({
        "id": "999", "name": "fixture", "solved_by_me": True,
        "status": {"solve": "solved_by_me", "flag": {"value": flag}}}))
    (d / "flag.txt").write_text(flag)
    (d / "script" / "analysis.md").write_text("fixture analysis\n" * 30)
    (d / "script" / "worker-report.json").write_text(
        json.dumps({"local_verification": "passed", "summary": "fixture"}))
    (d / "writeup" / "README.md").write_text(
        "# fixture\n" + "nội dung writeup " * 120 + "\n"
        "Tham khảo: https://example.com/picoctf-fixture-writeup\n"
        f"Flag: `{flag}`\n")
    (d / "solver" / "solve.py").write_text(
        "#!/usr/bin/env python3\n# fixture solver\n"
        + "x = 1\n" * 120 + f"print('{flag}')\n")
    return flag


def test_verify_fixture() -> None:
    d = Path(tempfile.mkdtemp(prefix="cylab_verify_test_"))
    flag = make_fixture(d)
    rep = d / "rep.json"
    r = run(str(TOOLS / "verify_challenge.py"), str(d), "--report", str(rep))
    assert r.returncode == 0 and "[PASS]" in r.stdout, r.stdout + r.stderr

    # template solver TODO → FAIL
    sf = d / "solver" / "solve.py"
    bak = sf.read_text()
    sf.write_text(bak + "\n# TODO: Solution script\n")
    r2 = run(str(TOOLS / "verify_challenge.py"), str(d), "--report", str(rep))
    assert r2.returncode == 1 and "solver_solve_py" in r2.stdout, r2.stdout
    sf.write_text(bak)

    # writeup còn placeholder template → FAIL
    wf = d / "writeup" / "README.md"
    wbak = wf.read_text()
    wf.write_text(wbak + "\n*(Document reverse engineering, source code review, or protocol analysis here)*\n")
    r3 = run(str(TOOLS / "verify_challenge.py"), str(d), "--report", str(rep))
    assert r3.returncode == 1 and "writeup_readme" in r3.stdout, r3.stdout
    wf.write_text(wbak)

    # thiếu worker-report → FAIL
    (d / "script" / "worker-report.json").unlink()
    r4 = run(str(TOOLS / "verify_challenge.py"), str(d), "--report", str(rep))
    assert r4.returncode == 1 and "script_worker_report" in r4.stdout
    print("test_verify_fixture OK (pass + 3 anti-template case)")


if __name__ == "__main__":
    test_build_queue()
    test_update_and_render()
    test_verify_fixture()
    print("ALL TESTS OK")
