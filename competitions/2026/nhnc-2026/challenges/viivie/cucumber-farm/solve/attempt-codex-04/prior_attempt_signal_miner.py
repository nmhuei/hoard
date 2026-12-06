#!/usr/bin/env python3
"""Mine prior attempt notes for live-service signals, with token/cookie redaction."""
from __future__ import annotations

import json
import re
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOLVE = HERE.parent
OUT = HERE / "prior-attempt-signal-output"
URL_RE = re.compile(r"http://[A-Za-z0-9_.-]*chal3\.teagod\.tech:8001/?")
FLAG_RE = re.compile(r"NHNC\{[^}\r\n]{1,240}\}")
SIGNAL_RE = re.compile(
    r"(/api/load|bad.?digest|digest|pickle|invalid save|invalid token|actiontoken|cc_session|traceback|error|state model|cucumber)",
    re.I,
)
SKIP_PARTS = {
    "b64-differential-output",
    "selected-b64-payloads",
    "selected-rce-variant-payloads",
    "digest-truncation-payloads",
    "outer-hex-differential-payloads",
    "text-outer-normalization-payloads",
    "priority-live-queue-payloads",
    "coverage-guided-queue-payloads",
    "rce-gadget-output",
    "__pycache__",
}


def redact(text: str) -> str:
    text = re.sub(r'("actionToken"\s*:\s*")[^"]+', r'\1[REDACTED]', text, flags=re.I)
    text = re.sub(r"(X-Action-Token[:=]\s*)[A-Za-z0-9_.:-]+", r"\1[REDACTED]", text, flags=re.I)
    text = re.sub(r"(cc_session=)[A-Za-z0-9_.:-]+", r"\1[REDACTED]", text, flags=re.I)
    text = re.sub(r'("cc_session"\s*:\s*")[^"]+', r'\1[REDACTED]', text, flags=re.I)
    return text


def candidate_files() -> list[Path]:
    files = []
    for attempt in sorted(SOLVE.glob("attempt-*")):
        if attempt == HERE:
            continue
        for path in attempt.rglob("*"):
            if not path.is_file():
                continue
            if any(part in SKIP_PARTS for part in path.parts):
                continue
            if path.suffix in {".bak", ".pickle", ".pyc", ".ico", ".png", ".jpg", ".jpeg", ".gif", ".zip"}:
                continue
            try:
                if path.stat().st_size > 2_000_000:
                    continue
            except OSError:
                continue
            files.append(path)
    return files


def extract_json_errors(text: str) -> list[str]:
    out = []
    for m in re.finditer(r'\{[^{}\n]{0,400}"error"[^{}\n]{0,400}\}', text, flags=re.I):
        out.append(redact(m.group(0)))
    return out[:20]


def main() -> int:
    out_dir = OUT / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)
    urls: dict[str, list[str]] = {}
    flags: dict[str, list[str]] = {}
    signals = []
    json_errors = []
    for path in candidate_files():
        rel = str(path.relative_to(SOLVE))
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for url in URL_RE.findall(text):
            urls.setdefault(url.rstrip("/") + "/", []).append(rel)
        for flag in FLAG_RE.findall(text):
            if flag == "NHNC{...}":
                continue
            flags.setdefault(flag, []).append(rel)
        json_errors.extend({"file": rel, "snippet": snippet} for snippet in extract_json_errors(text))
        for lineno, line in enumerate(text.splitlines(), 1):
            if SIGNAL_RE.search(line):
                clean = redact(line.strip())
                if len(clean) > 500:
                    clean = clean[:500] + "..."
                signals.append({"file": rel, "line": lineno, "text": clean})
                if len(signals) >= 300:
                    break

    summary = {
        "file_count": len(candidate_files()),
        "url_count": len(urls),
        "urls": {url: sorted(set(srcs)) for url, srcs in sorted(urls.items())},
        "flag_candidates": {flag: sorted(set(srcs)) for flag, srcs in flags.items()},
        "json_error_snippets": json_errors[:100],
        "signals": signals[:300],
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [
        "# prior_attempt_signal_miner",
        "",
        f"file_count: {summary['file_count']}",
        f"url_count: {summary['url_count']}",
        f"flag_candidate_count: {len(flags)}",
        "",
        "urls:",
    ]
    for url, srcs in summary["urls"].items():
        lines.append(f"- `{url}` sources={srcs[:6]}")
    lines.extend(["", "json_error_snippets:"])
    for item in summary["json_error_snippets"][:40]:
        lines.append(f"- `{item['file']}` {item['snippet']}")
    lines.extend(["", "signals:"])
    for item in summary["signals"][:80]:
        lines.append(f"- `{item['file']}:{item['line']}` {item['text']}")
    (out_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if flags else 1


if __name__ == "__main__":
    raise SystemExit(main())
