#!/usr/bin/env python3
import json
import re
from pathlib import Path


OUT = Path("/work/solve/attempt-codex-06/qemu_syscall_trace_probe")
if not OUT.exists():
    OUT = Path(__file__).resolve().parent / "qemu_syscall_trace_probe"


def main():
    trace = (OUT / "qemu_strace.log").read_text(errors="replace") if (OUT / "qemu_strace.log").exists() else ""
    client = {}
    for p in sorted(OUT.glob("*.client.jsonl")):
        rows = []
        for line in p.read_text(errors="replace").splitlines():
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                rows.append({"kind": "raw", "value": line})
        client[p.name] = rows
    interesting_patterns = [
        r'execve\("?/bin/sh',
        r'execve\("?.*ffmpeg',
        r"clone\(",
        r"vfork\(",
        r"fork\(",
        r'chdir\("?/app/uploads',
        r'mkdir\("?/app/uploads',
        r'openat\(.*"/app/uploads',
        r"TRACEHIT",
    ]
    hits = []
    for line in trace.splitlines():
        if any(re.search(pat, line) for pat in interesting_patterns):
            hits.append(line)
    summary = {
        "trace_line_count": len(trace.splitlines()),
        "interesting_syscall_count": len(hits),
        "interesting_syscalls": hits[:200],
        "client_recv": {
            name: [r.get("value") for r in rows if r.get("kind") == "recv"]
            for name, rows in client.items()
        },
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (OUT / "summary.md").write_text(
        "# QEMU Syscall Trace Probe\n\n"
        f"- trace lines: `{summary['trace_line_count']}`\n"
        f"- interesting syscalls: `{summary['interesting_syscall_count']}`\n\n"
        "## Client Receives\n"
        + "\n".join(f"- `{k}`: `{v}`" for k, v in summary["client_recv"].items())
        + "\n\n## Interesting Syscalls\n"
        + ("\n".join(f"- `{h}`" for h in summary["interesting_syscalls"]) if hits else "- none")
        + "\n"
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
