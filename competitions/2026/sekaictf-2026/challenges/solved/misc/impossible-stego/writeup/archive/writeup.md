# impossible stego — Misc (500 pts)

**Flag:** `SEKAI{th3y_d1dn7_4ctually_l3t_m3_us3_my7h0s_f0r_7h1s_0n3_s4dly_i_h4d_i7_r3r0ut3d_t0_0pus}`

## Challenge

> i rolled my own stego and made sure to make it wayyyyy too hard for someone to guess how it works...
> er, i mean claude did. i totally read the code tho.

Handout: `misc_impossible-stego.tar.gz` containing two files:

- `flag.png` — the carrier image with the flag embedded
- `messages.log` — an opaque-looking log file

No service, no remote connection. Offline extraction only.

## Recon

Extracting the archive gives `handout/misc_impossible-stego/` with `flag.png` (a PNG image) and
`messages.log`.

**`messages.log`** is the pivotal file. Running `file` reports plain text; `head` shows JSON-looking
lines. Each line is a JSON object — it is NDJSON (newline-delimited JSON). The fields include
`req_body` and `resp_body`, which are base64-encoded strings, and metadata like URLs matching the
Anthropic Messages API (`/v1/messages`). This is a **capture of Claude Code's raw API traffic**.

The challenge description drops the hint: "claude did [roll the stego]". Claude Code was used to
author the stego algorithm, and the operator left the API traffic log in the handout.

Standard stego tools (`zsteg`, `stegsolve`, metadata readers) against `flag.png` yield nothing
useful — the algorithm is custom and cryptographically hardened. That dead end confirms the correct
path is the log file.

## Vulnerability / key insight

**The source code was leaked in the API transcript.**

Claude Code communicates with Anthropic's API by sending the full conversation history — including
every tool result — in each request body. When a developer captures that API traffic, the capture
contains the complete session: every user message, every assistant turn, and every tool call input
and output.

The last `v1/messages` request in `messages.log` encodes (base64) the entire development session
that built the stego package. That session included `Write` tool calls that created each source file
under `/home/claude/projects/impossible-stego/stego/` and `Edit` tool calls that patched them. By
base64-decoding the final request body and iterating over the `tool_use` blocks inside the
`messages` array, you recover the full source tree verbatim.

This is a general pattern: **any offline capture of Claude Code (or any LLM-code-editor) API
traffic is a complete transcript, and the transcript contains every file the model wrote during the
session.** The stego algorithm itself is cryptographically sound (HKDF-derived keys bound to image
geometry, ChaCha20, keyed S-box, positional whitening, HMAC-SHA256 auth, multi-round scatter) and
would be unbreakable without the source — but the source lived in the log.

The flag text confirms this: *"they didn't actually let me use mythos for this one, sadly — I had
it rerouted to opus"* (the `claude-opus` model was used instead of whatever `mythos` would have
been, evidenced by the API traffic).

## Exploitation

### Step 1 — identify the log format

Open `messages.log` and parse each line as JSON. Locate lines where `req_body` is non-null. Base64-
decode the last such body; the resulting JSON is a standard Anthropic `POST /v1/messages` request
object with a `messages` array.

### Step 2 — extract tool calls from the conversation

Iterate over every message in the `messages` array. For `assistant` messages, the `content` field
is a list of blocks; filter for blocks with `"type": "tool_use"`. The `name` and `input` fields
give the tool name and its arguments.

Three tools matter:

| Tool | What to do |
|------|-----------|
| `Write` | Map `file_path` (under `/home/claude/projects/impossible-stego/`) to a local output root; write `content` to that path. |
| `Edit` | Apply the `old_string` → `new_string` patch to the already-written file. |
| `Bash` | If the command contains `rm -f stego.py`, delete that file from the local tree (the conversation dropped an early single-file prototype before building the final package directory). |

Path-traversal guard: only accept paths that start with the known remote root; reject anything with
`../`.

### Step 3 — import and run the extractor

After replay, `recovered_source/` contains the reconstructed `stego/` package (an `__init__.py`
that exposes `extract(path: str) -> bytes`, plus supporting modules). Prepend the output directory
to `sys.path`, import `stego`, and call `stego.extract("flag.png")`.

### Final solve script

```python
#!/usr/bin/env python3
"""Solve `impossible stego` from the offline handout.

The API capture in messages.log contains Claude Code's full transcript, including
all Write/Edit tool invocations that created the stego package.  This script
replays those operations to reconstruct the source tree, imports the recovered
extractor, and extracts the hidden message from flag.png.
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
    # .../solve/attempt-gpt-NN/solve.py -> challenge root
    return Path(__file__).resolve().parents[2]


def load_final_request(log_path: Path) -> dict:
    last = None
    for line in log_path.read_text().splitlines():
        rec = json.loads(line)
        if rec.get("req_body"):
            last = rec
    if last is None:
        raise RuntimeError("messages.log did not contain any captured request bodies")
    return json.loads(base64.b64decode(last["req_body"]))


def iter_tool_uses(request: dict):
    for msg in request.get("messages", []):
        content = msg.get("content")
        if not isinstance(content, list):
            continue
        for block in content:
            if isinstance(block, dict) and block.get("type") == "tool_use":
                yield block.get("name"), block.get("input", {})


def mapped_path(remote_path: str, out_root: Path) -> Path | None:
    if not remote_path.startswith(REMOTE_ROOT):
        return None
    rel = remote_path[len(REMOTE_ROOT):]
    if not rel or rel.startswith("../") or "/../" in rel:
        return None
    return out_root / rel


def reconstruct_source(log_path: Path, out_root: Path) -> None:
    if out_root.exists():
        shutil.rmtree(out_root)
    out_root.mkdir(parents=True)
    request = load_final_request(log_path)

    for name, inp in iter_tool_uses(request):
        if name == "Bash":
            # The conversation first creates a single-file prototype, then removes
            # it before building the final package. Mirror that deletion so the
            # package directory is the import target.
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
    attempt_dir = Path(__file__).resolve().parent
    log_path = root / "handout" / "misc_impossible-stego" / "messages.log"
    flag_png = root / "handout" / "misc_impossible-stego" / "flag.png"
    recovered = attempt_dir / "recovered_source"

    reconstruct_source(log_path, recovered)
    sys.path.insert(0, str(recovered))
    stego = importlib.import_module("stego")
    flag = stego.extract(str(flag_png)).decode("utf-8")

    if not FLAG_RE.fullmatch(flag):
        raise RuntimeError(f"extracted text does not match expected SEKAI{{...}} wrapper: {flag!r}")

    print(flag)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

Self-verification: delete `solve/attempt-gpt-01/recovered_source/`, re-run `solve.py` — the
extractor source is rebuilt from scratch and the same flag prints. The extraction is deterministic.

## Flag + lesson

`SEKAI{th3y_d1dn7_4ctually_l3t_m3_us3_my7h0s_f0r_7h1s_0n3_s4dly_i_h4d_i7_r3r0ut3d_t0_0pus}`

The stego algorithm was genuinely unbreakable without its source — the cryptographic design
(HKDF-bound keys, ChaCha20, HMAC auth, scatter with Feistel + Fisher-Yates) eliminates brute-force
and analytical attacks. The puzzle exploited a different attack surface: **the development
environment leaks the source**. Claude Code's API traffic is a verbatim conversation capture; the
last request always contains the full history, including every `Write`/`Edit` that produced the code
being discussed. Capturing that traffic and replaying those tool calls is sufficient to recover any
file the model wrote. The general lesson: if an LLM coding assistant's API traffic is accessible
(corporate proxy, misconfigured logging, a CTF handout), the full source of anything it produced in
that session is recoverable — the ciphertext may be secure, but the key generation code is in the
log.
