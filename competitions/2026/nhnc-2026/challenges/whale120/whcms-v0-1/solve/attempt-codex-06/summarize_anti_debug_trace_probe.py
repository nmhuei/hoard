#!/usr/bin/env python3
import json
from pathlib import Path


OUT = Path("/work/solve/attempt-codex-06/anti_debug_trace_probe")
if not OUT.exists():
    OUT = Path(__file__).resolve().parent / "anti_debug_trace_probe"


def read(name):
    p = OUT / name
    return p.read_text(errors="replace") if p.exists() else ""


def interesting_lines(text):
    needles = [
        "/proc/self/status",
        "/proc/self/maps",
        "TracerPid",
        "exit_group(86)",
        "exited with 86",
        "ptrace",
        "qemu",
    ]
    return [line for line in text.splitlines() if any(n in line for n in needles)]


def main():
    qemu_trace = read("qemu.strace")
    strace_log = read("strace.log")
    summary = {
        "qemu_rc": read("qemu.rc").strip(),
        "strace_rc": read("strace.rc").strip(),
        "qemu_socket_created": (OUT / "qemu.sock").exists(),
        "strace_socket_created": (OUT / "strace.sock").exists(),
        "qemu_interesting": interesting_lines(qemu_trace),
        "strace_interesting": interesting_lines(strace_log),
        "qemu_stdout": read("qemu.stdout")[-1000:],
        "strace_stdout": read("strace.stdout")[-1000:],
        "strace_stderr": read("strace.stderr")[-1000:],
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    md = [
        "# Anti-Debug Trace Probe",
        "",
        f"- qemu rc: `{summary['qemu_rc']}` socket_created: `{summary['qemu_socket_created']}`",
        f"- strace rc: `{summary['strace_rc']}` socket_created: `{summary['strace_socket_created']}`",
        "",
        "## QEMU Interesting Lines",
        *(f"- `{line}`" for line in summary["qemu_interesting"][:40]),
        "",
        "## strace Interesting Lines",
        *(f"- `{line}`" for line in summary["strace_interesting"][:40]),
    ]
    (OUT / "summary.md").write_text("\n".join(md) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
