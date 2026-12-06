#!/usr/bin/env python3
"""Solve `impossible stego` from the offline handout.

The API capture in messages.log contains Claude Code's full transcript, including
all Write/Edit tool invocations that created the stego package.  This script
replays those operations to reconstruct the source tree, imports the recovered
extractor, and extracts the hidden message from flag.png.

Usage (from the challenge root or from this directory):
    python3 solve.py

Expects:
    handout/misc_impossible-stego/messages.log
    handout/misc_impossible-stego/flag.png

Writes:
    <this-dir>/recovered_source/   (the reconstructed stego package)

Prints the flag on stdout.  Re-runnable: deleting recovered_source/ and
re-running produces the same flag (deterministic extraction).
"""
from __future__ import annotations

import base64
import importlib
import json
import re
import shutil
import sys
from pathlib import Path

REMOTE_ROOT = "/home/claude/projects/impossible-stego/"
FLAG_RE = re.compile(r"^SEKAI\{[ -~]+\}$")


def challenge_root() -> Path:
    # writeup/submission/solve/solve.py -> challenge root (3 parents up)
    return Path(__file__).resolve().parents[3]


def load_final_request(log_path: Path) -> dict:
    """Return the decoded JSON body of the last captured API request."""
    last = None
    for line in log_path.read_text().splitlines():
        rec = json.loads(line)
        if rec.get("req_body"):
            last = rec
    if last is None:
        raise RuntimeError("messages.log did not contain any captured request bodies")
    return json.loads(base64.b64decode(last["req_body"]))


def iter_tool_uses(request: dict):
    """Yield (tool_name, input_dict) for every tool_use block in the conversation."""
    for msg in request.get("messages", []):
        content = msg.get("content")
        if not isinstance(content, list):
            continue
        for block in content:
            if isinstance(block, dict) and block.get("type") == "tool_use":
                yield block.get("name"), block.get("input", {})


def mapped_path(remote_path: str, out_root: Path) -> Path | None:
    """Map a remote absolute path inside REMOTE_ROOT to a local path under out_root."""
    if not remote_path.startswith(REMOTE_ROOT):
        return None
    rel = remote_path[len(REMOTE_ROOT):]
    if not rel or rel.startswith("../") or "/../" in rel:
        return None
    return out_root / rel


def reconstruct_source(log_path: Path, out_root: Path) -> None:
    """Replay Write/Edit tool calls from the captured transcript into out_root."""
    if out_root.exists():
        shutil.rmtree(out_root)
    out_root.mkdir(parents=True)
    request = load_final_request(log_path)

    for name, inp in iter_tool_uses(request):
        if name == "Bash":
            # The conversation first creates a single-file prototype (stego.py),
            # then removes it before building the final package directory.
            # Mirror that deletion so the package directory is the import target.
            if "rm -f stego.py" in inp.get("command", ""):
                (out_root / "stego.py").unlink(missing_ok=True)
            continue

        if name == "Write":
            path = mapped_path(inp.get("file_path", ""), out_root)
            if path is None:
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(inp.get("content", ""))
            continue

        if name == "Edit":
            path = mapped_path(inp.get("file_path", ""), out_root)
            if path is None:
                continue
            old = inp["old_string"]
            new = inp["new_string"]
            data = path.read_text()
            if old not in data:
                raise RuntimeError(f"could not replay Edit; target not found in {path}")
            data = data.replace(old, new) if inp.get("replace_all") else data.replace(old, new, 1)
            path.write_text(data)


def main() -> int:
    root = challenge_root()
    solve_dir = Path(__file__).resolve().parent
    log_path = root / "handout" / "misc_impossible-stego" / "messages.log"
    flag_png = root / "handout" / "misc_impossible-stego" / "flag.png"
    recovered = solve_dir / "recovered_source"

    print(f"[*] Reconstructing stego source from {log_path} ...", file=sys.stderr)
    reconstruct_source(log_path, recovered)
    print(f"[*] Source written to {recovered}", file=sys.stderr)

    sys.path.insert(0, str(recovered))
    stego = importlib.import_module("stego")

    print(f"[*] Extracting from {flag_png} ...", file=sys.stderr)
    flag = stego.extract(str(flag_png)).decode("utf-8")

    if not FLAG_RE.fullmatch(flag):
        raise RuntimeError(f"extracted text does not match SEKAI{{...}} wrapper: {flag!r}")

    print(flag)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
