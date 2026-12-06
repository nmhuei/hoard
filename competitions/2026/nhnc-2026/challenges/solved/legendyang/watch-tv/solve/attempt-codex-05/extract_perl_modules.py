#!/usr/bin/env python3
import json
import re
from pathlib import Path


ROOT = Path("/work")
ATTEMPT = ROOT / "solve" / "attempt-codex-05"
APP = ATTEMPT / "fingerprint_out" / "extracted" / "watchingtv_binonly" / "tv-app" / "dist" / "tv-app"
OUT = ATTEMPT / "perl_modules_out"

MODULES = [
    "WWW::PipeViewer",
    "WWW::PipeViewer::Itags",
    "WWW::PipeViewer::ParseJSON",
    "WWW::PipeViewer::Utils",
    "WWW::PipeViewer::GetCaption",
    "WWW::PipeViewer::RegularExpressions",
    "WWW::PipeViewer::Search",
    "WWW::PipeViewer::Channel",
]


def clean_source(blob: bytes) -> str:
    # Embedded sources are plain ASCII/UTF-8 with occasional binary tails. Keep printable lines.
    text = blob.decode("utf-8", "replace")
    lines = []
    for line in text.splitlines():
        printable = "".join(ch for ch in line if ch == "\t" or ch == "\r" or ch == "\n" or 32 <= ord(ch) < 127)
        if printable.strip() or line == "":
            lines.append(printable)
    return "\n".join(lines)


def find_module(data: bytes, module: str):
    marker = f"package {module};".encode()
    idx = data.find(marker)
    if idx < 0:
        return None
    # End at the next PipeViewer package marker, cert bundle, or after a conservative max.
    nexts = []
    for m in re.finditer(rb"\npackage WWW::PipeViewer(?:::[A-Za-z0-9_]+)?;", data[idx + 1 : idx + 2_000_000]):
        nexts.append(idx + 1 + m.start())
    for marker2 in [b"\ncertifi/cacert.pem", b"\nui/main.qml", b"\nbackend/yt_api.pl"]:
        j = data.find(marker2, idx + 1, idx + 2_000_000)
        if j >= 0:
            nexts.append(j)
    end = min(nexts) if nexts else min(len(data), idx + 700_000)
    return idx, end, clean_source(data[idx:end])


def summarize_source(name: str, src: str):
    interesting = []
    rx = re.compile(r"(api_host|invidious|uploads|channel|thumbnail|lwp_get|search_for|popular_videos|trending|select_good|config_dir|instance|videoThumbnails|thumbnailUrl|authorId|ucid|browseId|Continuation|youtubei|url|host)", re.I)
    for no, line in enumerate(src.splitlines(), 1):
        if rx.search(line):
            interesting.append({"line": no, "text": line[:500]})
    return {"module": name, "lines": src.count("\n") + 1, "interesting": interesting[:600]}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    data = APP.read_bytes()
    summary = []
    for mod in MODULES:
        found = find_module(data, mod)
        if not found:
            summary.append({"module": mod, "found": False})
            continue
        start, end, src = found
        fname = mod.replace("::", "__") + ".pm"
        (OUT / fname).write_text(src, encoding="utf-8")
        rec = summarize_source(mod, src)
        rec.update({"found": True, "offset": start, "end": end, "file": fname})
        summary.append(rec)
        report = [f"{mod} offset={start} lines={rec['lines']} file={fname}", ""]
        report.extend(f"{x['line']:5}: {x['text']}" for x in rec["interesting"])
        (OUT / (fname + ".interesting.txt")).write_text("\n".join(report) + "\n", encoding="utf-8")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    lines = []
    for rec in summary:
        lines.append(f"{rec['module']}: found={rec.get('found')} lines={rec.get('lines')} file={rec.get('file')}")
    (OUT / "summary.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
