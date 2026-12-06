#!/usr/bin/env python3
import json
import shutil
import subprocess
from pathlib import Path


BASE = Path("/work/solve/attempt-codex-06")
if not BASE.exists():
    BASE = Path(__file__).resolve().parent
OUT = BASE / "anti_analysis_path_sweep"
INNER = BASE / "whws_inner.elf"
PUB = Path("/work/solve/attempt-codex-03/docker_runtime_samples/run-0/config/uov_public.bin")
if not PUB.exists():
    PUB = BASE.parents[1] / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-0" / "config" / "uov_public.bin"


WORDS = [
    "clean",
    "trace",
    "qemu",
    "gdb",
    "lldb",
    "ghidra",
    "r2",
    "radare2",
    "binwalk",
    "xxd",
    "strings",
    "strace",
    "ltrace",
    "frida",
    "valgrind",
    "STOP_ANALYSIS_NOW",
    "analysis_stopped",
]


def run_case(word):
    exe = Path("/tmp") / f"codex06-path-{word}-whws"
    sock = OUT / f"{word}.sock"
    trace = OUT / f"{word}.strace"
    stdout = OUT / f"{word}.stdout"
    shutil.copy2(INNER, exe)
    exe.chmod(0o755)
    cmd = [
        "timeout",
        "1.5s",
        "qemu-x86_64",
        "-strace",
        str(exe),
    ]
    env = {
        "PUBLIC_KEY_PATH": str(PUB),
        "WS_SOCKET_PATH": str(sock),
    }
    got = subprocess.run(cmd, stdout=stdout.open("wb"), stderr=trace.open("wb"), env=env)
    text = trace.read_text(errors="replace")
    interesting = [
        line
        for line in text.splitlines()
        if "/proc/self/" in line or "exit_group" in line or "bind(" in line or "listen(" in line
    ]
    return {
        "word": word,
        "rc": got.returncode,
        "socket_created": sock.exists(),
        "stdout": stdout.read_text(errors="replace"),
        "interesting": interesting[-20:],
        "exit86": "exit_group(86)" in text,
    }


def main():
    OUT.mkdir(exist_ok=True)
    results = [run_case(w) for w in WORDS]
    report = {
        "results": results,
        "early_exit_words": [r["word"] for r in results if r["exit86"] or (not r["socket_created"] and r["rc"] != 124)],
        "listening_words": [r["word"] for r in results if r["socket_created"]],
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    md = [
        "# Anti-Analysis Path Sweep",
        "",
        f"- early-exit words: `{report['early_exit_words']}`",
        f"- listening words: `{report['listening_words']}`",
        "",
        "## Cases",
    ]
    for r in results:
        md.append(f"- `{r['word']}` rc `{r['rc']}` socket `{r['socket_created']}` exit86 `{r['exit86']}`")
    (OUT / "summary.md").write_text("\n".join(md) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
