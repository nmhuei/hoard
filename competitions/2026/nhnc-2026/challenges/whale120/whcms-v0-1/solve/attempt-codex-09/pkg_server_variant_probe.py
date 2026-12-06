#!/usr/bin/env python3
from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess

import server_upgrade_event_probe as upgrade_probe


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "pkg_server_variant_probe"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex03-init:latest")
DOCKER_HOST = os.environ.get("DOCKER_HOST") or f"unix://{Path.home()}/.colima/default/docker.sock"
BUNDLES = ["whcms-init", "whcms-web", "whcms-signer"]
FULL_WEB_MANIFEST = CHAL / "solve" / "attempt-codex-04" / "pkg_vfs_extract_all" / "whcms-web" / "manifest.json"
PARTIAL_ROOT = CHAL / "solve" / "attempt-codex-04" / "pkg_vfs_extract"


def generated_for(bundle: str) -> Path:
    return OUT / f"generated_{bundle}.js"


def make_merged_manifest(bundle: str) -> Path:
    with FULL_WEB_MANIFEST.open() as f:
        full = json.load(f)
    with (PARTIAL_ROOT / bundle / "manifest.json").open() as f:
        partial = json.load(f)
    partial_by_key = {(r["path"], r["type"]): r for r in partial["files"] if r["path"].startswith("/snapshot/chal/src")}
    merged = []
    for row in full["files"]:
        key = (row["path"], row["type"])
        merged.append(partial_by_key.get(key, row))
    out_dir = OUT / f"merged_{bundle}"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "manifest.json").write_text(json.dumps({"files": merged}, indent=2) + "\n")
    return out_dir


def make_generated(bundle: str) -> Path:
    upgrade_probe.make_generated()
    merged_dir = make_merged_manifest(bundle)
    src = upgrade_probe.GENERATED.read_text()
    src = src.replace(
        "const attempt = path.resolve(__dirname, '../../attempt-codex-04');\nconst probeAttempt = __dirname;",
        f"const attempt = path.resolve(__dirname, '../../attempt-codex-04');\nconst probeAttempt = path.join(__dirname, {json.dumps(bundle)});",
        1,
    )
    src = src.replace(
        "path.join(attempt, 'pkg_vfs_extract_all', 'whcms-web')",
        f"path.resolve(__dirname, {json.dumps(merged_dir.name)})",
        1,
    )
    OUT.mkdir(parents=True, exist_ok=True)
    path = generated_for(bundle)
    path.write_text(src)
    return path


def run_bundle(bundle: str) -> dict:
    gen = make_generated(bundle)
    env = os.environ.copy()
    env["DOCKER_HOST"] = DOCKER_HOST
    gen_in_work = Path("/work") / gen.relative_to(CHAL)
    proc = subprocess.run(
        [
            "docker",
            "run",
            "--rm",
            "--platform",
            "linux/amd64",
            "-v",
            f"{CHAL}:/work",
            "-w",
            "/work",
            "-e",
            "PKG_EXECPATH=PKG_INVOKE_NODEJS",
            "--entrypoint",
            "/app/bin/whcms-web",
            IMAGE,
            str(gen_in_work),
        ],
        cwd=str(CHAL),
        env=env,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=120,
    )
    bundle_out = OUT / bundle
    bundle_out.mkdir(parents=True, exist_ok=True)
    (bundle_out / "stdout.txt").write_text(proc.stdout)
    (bundle_out / "stderr.txt").write_text(proc.stderr)
    report_path = bundle_out / "report.json"
    report = json.loads(report_path.read_text()) if report_path.exists() else {}
    # The generated harness writes report.json to probeAttempt, which is OUT/bundle.
    corpus = (proc.stdout + proc.stderr + json.dumps(report, sort_keys=True)).lower()
    return {
        "bundle": bundle,
        "returncode": proc.returncode,
        "stderr_tail": proc.stderr[-2000:],
        "loadError": report.get("loadError"),
        "routeSummary": report.get("routeSummary"),
        "serverEventLog": report.get("serverEventLog"),
        "capturedServers": report.get("capturedServers"),
        "upgradeNetEvents": [
            {"label": r.get("spec", {}).get("label"), "url": r.get("spec", {}).get("url"), "netEvents": r.get("netEvents"), "socketEvents": r.get("socketEvents")}
            for r in report.get("upgradeRuns", [])
        ],
        "term_hits": {
            term: corpus.count(term)
            for term in ["readflag", "flag.txt", "child_process", "exec", "spawn", "/debug", "/sign-token", "/ws", "whws.sock"]
        },
    }


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    rows = [run_bundle(bundle) for bundle in BUNDLES]
    summary = {
        "rows": rows,
        "routeSummariesEqual": len({json.dumps(r.get("routeSummary"), sort_keys=True) for r in rows}) == 1,
        "serverEventLogsEqual": len({json.dumps(r.get("serverEventLog"), sort_keys=True) for r in rows}) == 1,
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
