#!/usr/bin/env python3
import json
import re
from pathlib import Path


ATTEMPT_DIR = Path(__file__).resolve().parent
CHALLENGE_DIR = ATTEMPT_DIR.parents[1]
SOLVE_DIR = CHALLENGE_DIR / "solve"
FLAG_RE = re.compile(r"NHNC\{[^}\s]{1,300}\}")
URL_RE = re.compile(r"https?://[^\"'\s)]+")
SELFTEST_MARKERS = {
    "NHNC{...}",
    "NHNC{SYNTHETIC_FLAG_DO_NOT_REPORT_123}",
}


def read_text(path, max_bytes=2_000_000):
    try:
        data = path.read_bytes()[:max_bytes]
        return data.decode("utf-8", "replace")
    except OSError:
        return ""


def interesting_files():
    roots = [
        SOLVE_DIR / "attempt-codex-04" / "fresh-host-suite-output",
        SOLVE_DIR / "attempt-codex-04" / "live-rce-exfil-output",
        SOLVE_DIR / "attempt-codex-04" / "full-battery-output",
        SOLVE_DIR / "attempt-codex-04" / "mac-determinism-output",
        SOLVE_DIR / "attempt-codex-04" / "traceback-leak-output",
        SOLVE_DIR / "attempt-codex-05" / "attempt-artifact-flag-host-sweep",
        ATTEMPT_DIR / "state-machine-probe",
    ]
    for root in roots:
        if not root.exists():
            continue
        for path in root.rglob("*"):
            if path.is_file() and path.suffix in {".json", ".jsonl", ".txt", ".body", ".md"}:
                yield path


def classify_base(text):
    bases = set()
    for url in URL_RE.findall(text):
        if "127.0.0.1" in url or "localhost" in url:
            bases.add("local-selftest")
        elif "chal3.teagod.tech" in url:
            bases.add("chal3")
    if "Codex04Matrix/1.0" in text:
        bases.add("local-selftest")
    return sorted(bases)


def main():
    findings = []
    flag_candidates = {}
    base_counts = {}
    for path in interesting_files():
        text = read_text(path)
        if not text:
            continue
        rel = path.relative_to(CHALLENGE_DIR).as_posix()
        flags = sorted(set(FLAG_RE.findall(text)) - SELFTEST_MARKERS)
        bases = classify_base(text)
        for flag in flags:
            flag_candidates.setdefault(flag, []).append(rel)
        for base in bases:
            base_counts[base] = base_counts.get(base, 0) + 1
        if flags or bases:
            findings.append({
                "file": rel,
                "flags": flags,
                "bases": bases,
                "local_selftest": "local-selftest" in bases,
                "has_chal3": "chal3" in bases,
            })
    report = {
        "scanned_files": len(list(interesting_files())),
        "finding_count": len(findings),
        "base_counts": base_counts,
        "flag_candidates": flag_candidates,
        "note": "local-selftest means 127.0.0.1/localhost or Codex04Matrix, not remote challenge evidence",
        "findings": findings[-200:],
    }
    out = ATTEMPT_DIR / "artifact-delta-audit.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps({
        "out": str(out),
        "base_counts": base_counts,
        "flag_candidates": flag_candidates,
        "finding_count": len(findings),
    }, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if flag_candidates else 2


if __name__ == "__main__":
    raise SystemExit(main())
