#!/usr/bin/env python3
import json
import re
import subprocess
from pathlib import Path


ROOT = Path("/work")
ATTEMPT = ROOT / "solve" / "attempt-codex-03"
EXTRACT = ATTEMPT / "work" / "dist-extract"
OUT = ATTEMPT / "deploy_decoded"
REPORT = ATTEMPT / "deploy_decoded_report.txt"
OCTAL_RE = re.compile(r"\\([0-7]{3})")


def decode_octal_escapes(text: str) -> str:
    return OCTAL_RE.sub(lambda m: chr(int(m.group(1), 8)), text)


def read_text(path: Path) -> str:
    return path.read_text(errors="replace")


def shell_trace(path: Path) -> str:
    script = f"set -eu\n. {str(path)}\n"
    proc = subprocess.run(
        ["bash", "-n", str(path)],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=10,
    )
    return proc.stdout


def interesting_paths() -> list[Path]:
    inv = json.loads((ATTEMPT / "deploy_inventory.json").read_text())
    paths = []
    for item in inv:
        p = EXTRACT / item["path"]
        if item["kind"] != "text_hit" or item["terms"]:
            paths.append(p)
    return sorted(set(paths))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    chunks = []
    for path in interesting_paths():
        rel = path.relative_to(EXTRACT)
        text = read_text(path)
        decoded = decode_octal_escapes(text)
        out_path = OUT / (str(rel).replace("/", "__") + ".decoded.txt")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(decoded)
        chunks.append(f"## {rel}\n")
        chunks.append(f"decoded_copy: {out_path.relative_to(ATTEMPT)}\n")
        for needle in [
            "SIGNER_SECRET_PATH",
            "PRIVATE_KEY_PATH",
            "PUBLIC_KEY_PATH",
            "signer_secret",
            "instance_id",
            "randomBytes",
            "openssl rand",
            "sha256",
            "process.env",
            "whcms-init",
        ]:
            low = decoded.lower()
            idx = low.find(needle.lower())
            while idx >= 0:
                start = max(0, idx - 180)
                end = min(len(decoded), idx + 260)
                snippet = decoded[start:end].replace("\n", "\\n")
                chunks.append(f"- {needle} @ {idx}: {snippet}\n")
                idx = low.find(needle.lower(), idx + 1)
        if path.name.endswith(".sh") or "entrypoint" in path.name:
            chunks.append("bash -n:\n")
            chunks.append(shell_trace(path) or "ok\n")
        chunks.append("\n")
    REPORT.write_text("".join(chunks))
    print(REPORT.read_text())


if __name__ == "__main__":
    main()
