#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path
import re
import stat


ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "container_glue_audit"
DIST = ATTEMPT / "handout_peek.tCNkO9" / "dist"


def read_text(rel: str) -> str:
    return (DIST / rel).read_text(errors="replace")


def mode_info(path: Path) -> dict:
    st = path.stat()
    return {
        "path": str(path.relative_to(DIST)),
        "mode_octal": oct(stat.S_IMODE(st.st_mode)),
        "is_setuid": bool(st.st_mode & stat.S_ISUID),
        "is_setgid": bool(st.st_mode & stat.S_ISGID),
        "size": st.st_size,
    }


def grep_lines(text: str, patterns: list[str]) -> list[dict]:
    rows = []
    for i, line in enumerate(text.splitlines(), 1):
        if any(re.search(p, line, re.I) for p in patterns):
            rows.append({"line": i, "text": line})
    return rows


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    dockerfile = read_text("Dockerfile")
    entrypoint = read_text("entrypoint.sh")
    compose = read_text("docker-compose.yml")
    readflag = read_text("readflag.c")
    scripts = {
        "Dockerfile": dockerfile,
        "entrypoint.sh": entrypoint,
        "docker-compose.yml": compose,
        "readflag.c": readflag,
    }
    for name, text in scripts.items():
        (OUT / name.replace("/", "_")).write_text(text)
    key_patterns = [
        r"EXPOSE",
        r"PORT",
        r"USER",
        r"chmod",
        r"chown",
        r"setuid",
        r"gosu",
        r"readflag",
        r"flag",
        r"whws",
        r"whcms-web",
        r"whcms-signer",
        r"whcms-init",
        r"socket",
        r"cap",
        r"sudo",
        r"su ",
        r"root",
    ]
    file_modes = [mode_info(p) for p in sorted((DIST / "bin").iterdir()) if p.is_file()]
    report = {
        "dist": str(DIST),
        "file_modes": file_modes,
        "script_hits": {name: grep_lines(text, key_patterns) for name, text in scripts.items()},
        "derived": {
            "compose_ports": re.findall(r"['\"]?(\d+:\d+|\d+)['\"]?", compose),
            "docker_expose": re.findall(r"^\s*EXPOSE\s+(.+)$", dockerfile, flags=re.M),
            "entrypoint_execs": grep_lines(entrypoint, [r"whcms-", r"whws", r"readflag"]),
            "readflag_paths": grep_lines(readflag, [r"flag", r"open", r"read", r"write", r"exec"]),
        },
    }
    summary = {
        "file_modes": file_modes,
        "compose_ports": report["derived"]["compose_ports"],
        "docker_expose": report["derived"]["docker_expose"],
        "entrypoint_execs": report["derived"]["entrypoint_execs"],
        "privilege_lines": {
            name: [row for row in rows if re.search(r"chmod|chown|gosu|USER|root|setuid|readflag|flag", row["text"], re.I)]
            for name, rows in report["script_hits"].items()
        },
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
