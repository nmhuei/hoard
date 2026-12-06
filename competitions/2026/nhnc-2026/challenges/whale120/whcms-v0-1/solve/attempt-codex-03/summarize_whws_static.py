#!/usr/bin/env python3
import json
import re
from pathlib import Path


OUT = Path("solve/attempt-codex-03/whws_static")


KEYWORDS = [
    "auth", "message", "process", "upload", "file", "media", "admin", "whale",
    "member", "not allowed", "auth required", "unknown type", "bad request",
    "ready", "ffmpeg", "/readflag", "username", "role", "token", "signature",
    "json", "fork", "exec", "system", "popen", "socket", "accept", "whws.sock",
]


def grep_lines(path: Path, patterns):
    if not path.exists():
        return []
    out = []
    for i, line in enumerate(path.read_text(errors="replace").splitlines(), 1):
        low = line.lower()
        if any(p.lower() in low for p in patterns):
            out.append({"line": i, "text": line[:500]})
    return out


def main() -> None:
    strings_hits = grep_lines(OUT / "strings.txt", KEYWORDS)
    rabin_string_hits = grep_lines(OUT / "rabin-strings.txt", KEYWORDS)
    import_hits = grep_lines(OUT / "rabin-imports.txt", KEYWORDS)
    r2_hits = grep_lines(OUT / "r2-analysis.txt", KEYWORDS)
    funcs = []
    r2 = (OUT / "r2-analysis.txt").read_text(errors="replace") if (OUT / "r2-analysis.txt").exists() else ""
    for line in r2.splitlines():
        if re.search(r"\bfcn\.| sym\.| main\b", line):
            funcs.append(line[:300])
    summary = {
        "file": (OUT / "file.txt").read_text(errors="replace") if (OUT / "file.txt").exists() else "",
        "strings_hit_count": len(strings_hits),
        "rabin_string_hit_count": len(rabin_string_hits),
        "import_hits": import_hits[:200],
        "strings_hits": strings_hits[:300],
        "rabin_string_hits": rabin_string_hits[:300],
        "r2_keyword_hits": r2_hits[:300],
        "function_line_samples": funcs[:300],
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2)[:12000])


if __name__ == "__main__":
    main()
