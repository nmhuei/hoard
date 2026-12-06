#!/usr/bin/env python3
from __future__ import annotations

import importlib.util
import json
import os
from pathlib import Path
import subprocess
import time


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "whws_branch_fault_localizer"
BASE_PATH = ATTEMPT / "ws_failed_auth_state_overwrite_probe.py"
PDFJ = ATTEMPT / "whws_system_dominator_audit" / "pdfj_0x4150.json"
INNER = CHAL / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"
PROCESS_NAME = "branchloc;printf BRANCHLOC_HIT>&4;.png"


def load_base():
    spec = importlib.util.spec_from_file_location("state_overwrite_base_for_branchloc", BASE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load base harness")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def docker_env() -> dict[str, str]:
    env = os.environ.copy()
    env.setdefault("DOCKER_HOST", f"unix://{Path.home()}/.colima/default/docker.sock")
    return env


def run(cmd: list[str], timeout: int = 60) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=docker_env(), timeout=timeout)


def read_ops() -> list[dict]:
    return json.loads(PDFJ.read_text())["ops"]


def branch_ops() -> dict[int, dict]:
    return {op["addr"]: op for op in read_ops() if op.get("type") == "cjmp"}


def nop_branch(data: bytearray, op: dict) -> dict:
    off = int(op["addr"])
    size = int(op["size"])
    original = bytes(data[off : off + size])
    data[off : off + size] = b"\x90" * size
    return {"addr": off, "mode": "nop", "original": original.hex(), "patched": bytes(data[off : off + size]).hex(), "disasm": op.get("disasm")}


def force_jump(data: bytearray, op: dict) -> dict:
    off = int(op["addr"])
    original = bytes(data[off : off + int(op["size"])])
    if original.startswith(b"\x0f") and int(op["size"]) == 6:
        # near jcc rel32 -> jmp rel32; the rel32 starts at byte 2 for jcc, byte 1 for jmp.
        rel = int(op["jump"]) - (off + 5)
        patched = b"\xe9" + int(rel).to_bytes(4, "little", signed=True) + b"\x90"
    elif int(op["size"]) == 2:
        rel = int(op["jump"]) - (off + 2)
        if not -128 <= rel <= 127:
            raise ValueError(f"short jump target out of range at {off:#x}")
        patched = b"\xeb" + int(rel).to_bytes(1, "little", signed=True)
    else:
        raise ValueError(f"unsupported branch at {off:#x}: {original.hex()} size={op['size']}")
    data[off : off + len(patched)] = patched
    return {"addr": off, "mode": "force_jump", "original": original.hex(), "patched": patched.hex(), "disasm": op.get("disasm"), "jump": op.get("jump")}


def build_patch_sets(ops_by_addr: dict[int, dict]) -> dict[str, list[tuple[str, int]]]:
    deny_targets = {0x4830, 0x5265, 0x5CD2, 0x5CDA}
    mid_deny = [
        op["addr"]
        for op in ops_by_addr.values()
        if 0x4D90 <= op["addr"] <= 0x52F0 and (op.get("jump") in deny_targets or op.get("fail") in deny_targets)
    ]
    broad_deny = [
        op["addr"]
        for op in ops_by_addr.values()
        if 0x4A20 <= op["addr"] <= 0x52F0 and (op.get("jump") in deny_targets or op.get("fail") in deny_targets)
    ]
    early_deny = [
        op["addr"]
        for op in ops_by_addr.values()
        if 0x4600 <= op["addr"] <= 0x4830 and (op.get("jump") in deny_targets or op.get("fail") in deny_targets)
    ]
    all_deny = [
        op["addr"]
        for op in ops_by_addr.values()
        if 0x4150 <= op["addr"] <= 0x5E10 and (op.get("jump") in deny_targets or op.get("fail") in deny_targets)
    ]
    late_checks = [
        op["addr"]
        for op in ops_by_addr.values()
        if 0x5330 <= op["addr"] <= 0x5460
    ]
    return {
        "nop_early_deny_gates": [("nop", a) for a in early_deny],
        "nop_mid_deny_gates": [("nop", a) for a in mid_deny],
        "nop_broad_deny_gates": [("nop", a) for a in broad_deny],
        "nop_all_deny_gates": [("nop", a) for a in all_deny],
        "force_system_entry_branch": [("force", 0x5346)],
        "nop_late_process_checks": [("nop", a) for a in late_checks],
        "combined_all_plus_system": [("nop", a) for a in all_deny] + [("force", 0x5346)],
        "combined_broad_plus_system": [("nop", a) for a in broad_deny] + [("force", 0x5346)],
    }


def make_patched(label: str, patch_spec: list[tuple[str, int]], ops_by_addr: dict[int, dict], out_dir: Path) -> tuple[Path, list[dict]]:
    data = bytearray(INNER.read_bytes())
    patches = []
    for mode, addr in patch_spec:
        op = ops_by_addr[addr]
        if mode == "nop":
            patches.append(nop_branch(data, op))
        elif mode == "force":
            patches.append(force_jump(data, op))
        else:
            raise ValueError(mode)
    patched = out_dir / f"{label}.elf"
    patched.write_bytes(data)
    os.chmod(patched, 0o755)
    return patched, patches


def recv_payloads(test: dict) -> list[str]:
    return [ev.get("value", "") for ev in test.get("events", []) if ev.get("kind") == "recv"]


def run_variant(base, label: str, patch_spec: list[tuple[str, int]], ops_by_addr: dict[int, dict]) -> dict:
    variant_out = OUT / label
    base.OUT = variant_out
    base.RUNTIME = variant_out / "runtime"
    base.SOCKDIR = variant_out / "sock"
    base.SOCK = base.SOCKDIR / "whws.sock"
    base.NAME = f"whcms-codex09-branchloc-{label[:24]}-{os.getpid()}"
    base.PROCESS_NAME = PROCESS_NAME
    base.reset_runtime()
    patched, patches = make_patched(label, patch_spec, ops_by_addr, variant_out)
    base.INNER = patched
    proc = None
    result = {"label": label, "patches": patches, "tests": []}
    try:
        proc = base.start_container()
        tests = {
            "unauth_process": [base.j({"type": "process", "name": PROCESS_NAME})],
            "unauth_message": [base.j({"type": "message", "text": label})],
            "bad_auth_then_process": [base.j({"type": "auth", "token": ""}), base.j({"type": "process", "name": PROCESS_NAME})],
        }
        for tlabel, frames in tests.items():
            result["tests"].append(base.ws_raw(tlabel, frames))
        result["inner_stdout_tail"] = (variant_out / "inner.stdout").read_text(errors="replace")[-3000:] if (variant_out / "inner.stdout").exists() else ""
        result["inner_stderr_tail"] = (variant_out / "inner.stderr").read_text(errors="replace")[-3000:] if (variant_out / "inner.stderr").exists() else ""
    except Exception as exc:
        result["error"] = repr(exc)
        for log_name in ["docker.stderr", "docker.stdout", "inner.stderr", "inner.stdout"]:
            p = variant_out / log_name
            if p.exists():
                result[log_name] = p.read_text(errors="replace")[-2000:]
    finally:
        run(["docker", "rm", "-f", base.NAME], timeout=20)
        if proc and proc.poll() is None:
            proc.kill()
    result["recv_by_test"] = {t["label"]: recv_payloads(t) for t in result.get("tests", [])}
    result["has_process_ok"] = any('"process","ok":true' in p or '"process", "ok": true' in p for vals in result["recv_by_test"].values() for p in vals)
    result["has_marker"] = any("BRANCHLOC_HIT" in p or "NHNC{" in p for vals in result["recv_by_test"].values() for p in vals)
    return result


def main() -> int:
    if OUT.exists():
        import shutil
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True, exist_ok=True)
    ops_by_addr = branch_ops()
    patch_sets = build_patch_sets(ops_by_addr)
    base = load_base()
    results = []
    for label, spec in patch_sets.items():
        results.append(run_variant(base, label, spec, ops_by_addr))
    summary = {
        "variants": [
            {
                "label": r["label"],
                "patch_count": len(r.get("patches", [])),
                "error": r.get("error"),
                "has_process_ok": r.get("has_process_ok"),
                "has_marker": r.get("has_marker"),
                "recv_by_test": r.get("recv_by_test", {}),
            }
            for r in results
        ],
        "process_ok_variants": [r["label"] for r in results if r.get("has_process_ok")],
        "marker_variants": [r["label"] for r in results if r.get("has_marker")],
    }
    (OUT / "report.json").write_text(json.dumps({"summary": summary, "results": results}, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
