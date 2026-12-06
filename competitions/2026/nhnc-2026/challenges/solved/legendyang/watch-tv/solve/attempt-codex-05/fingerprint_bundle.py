#!/usr/bin/env python3
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import zipfile
from pathlib import Path


ROOT = Path("/work")
ATTEMPT = ROOT / "solve" / "attempt-codex-05"
ZIP_PATH = ROOT / "handout" / "watchingtv_binonly.zip"
OUT = ATTEMPT / "fingerprint_out"
EXTRACT = OUT / "extracted"


KEYWORDS = [
    b"PipeViewer",
    b"WWW::PipeViewer",
    b"api_host",
    b"prefer_invidious",
    b"invidious_instance",
    b"config.yaml",
    b"subscriptions",
    b"get_subscriptions_json",
    b"subscribe",
    b"QProcess",
    b"subprocess",
    b"fetch_videos",
    b"videoThumbnails",
    b"thumbnail",
    b"inv.nadeko.net",
    b"yt-dlp",
    b"Nuitka",
    b"PySide",
    b"Qt",
]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def ascii_strings(data: bytes, min_len: int = 5):
    return [m.group(0).decode("latin1", "replace") for m in re.finditer(rb"[\x20-\x7e]{%d,}" % min_len, data)]


def utf16le_strings(data: bytes, min_len: int = 5):
    pat = rb"(?:[\x20-\x7e]\x00){%d,}" % min_len
    return [m.group(0).decode("utf-16le", "replace") for m in re.finditer(pat, data)]


def windows_around(data: bytes, needle: bytes, radius: int = 320):
    starts = []
    pos = 0
    while True:
        idx = data.find(needle, pos)
        if idx < 0:
            break
        starts.append(idx)
        pos = idx + 1
    chunks = []
    for idx in starts[:80]:
        lo = max(0, idx - radius)
        hi = min(len(data), idx + len(needle) + radius)
        raw = data[lo:hi]
        text = raw.decode("latin1", "replace")
        chunks.append({"offset": idx, "needle": needle.decode("latin1", "replace"), "text": text})
    return chunks


def run_tool(args):
    try:
        cp = subprocess.run(args, cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30)
        return cp.stdout
    except Exception as e:
        return f"ERROR: {e}\n"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    if EXTRACT.exists():
        shutil.rmtree(EXTRACT)
    EXTRACT.mkdir(parents=True)

    with zipfile.ZipFile(ZIP_PATH) as zf:
        members = zf.infolist()
        zf.extractall(EXTRACT)

    app = EXTRACT / "watchingtv_binonly" / "tv-app" / "dist" / "tv-app"
    panel = EXTRACT / "watchingtv_binonly" / "chal-panel" / "server.py"
    compose = EXTRACT / "watchingtv_binonly" / "docker-compose.yml"
    start = EXTRACT / "watchingtv_binonly" / "tv-app" / "start.sh"
    dockerfile = EXTRACT / "watchingtv_binonly" / "tv-app" / "Dockerfile"

    data = app.read_bytes()
    strings = ascii_strings(data)
    u16 = utf16le_strings(data)

    version_hits = []
    version_rx = re.compile(r"(?i)(nuitka|pyside6?|qt|python|perl|www::pipeviewer|pipeviewer|yt-dlp|json::xs|lwp::useragent|pyinstaller|glibc|libstdc\+\+)[^\n\r\x00]{0,90}")
    for s in strings + u16:
        if version_rx.search(s):
            version_hits.append(s)
    version_hits = sorted(set(version_hits))[:1000]

    py_symbols = sorted(set(s for s in strings if any(k in s for k in [
        "fetch_videos", "fetch_video_description", "get_subscriptions_json", "subscribe",
        "subprocess.run", "QProcess", "backend/yt_api.pl", "config.yaml", "subscriptions.json",
        "playback_active", "videos_loaded", "video_description_loaded"
    ])))

    windows = []
    for kw in KEYWORDS:
        windows.extend(windows_around(data, kw))

    file_cmds = {
        "file_tv_app": run_tool(["file", str(app.relative_to(ROOT))]),
        "ldd_tv_app": run_tool(["bash", "-lc", f"ldd {app.relative_to(ROOT)} || true"]),
        "readelf_notes": run_tool(["bash", "-lc", f"readelf -n {app.relative_to(ROOT)} 2>/dev/null | sed -n '1,120p' || true"]),
        "strings_versions": "\n".join(version_hits[:250]) + "\n",
    }

    extracted_text = {
        "chal-panel/server.py": panel.read_text("utf-8", "replace") if panel.exists() else "",
        "docker-compose.yml": compose.read_text("utf-8", "replace") if compose.exists() else "",
        "tv-app/start.sh": start.read_text("utf-8", "replace") if start.exists() else "",
        "tv-app/Dockerfile": dockerfile.read_text("utf-8", "replace") if dockerfile.exists() else "",
    }

    manifest = {
        "zip_sha256": sha256(ZIP_PATH),
        "tv_app_sha256": sha256(app),
        "tv_app_size": app.stat().st_size,
        "tv_app_mode": oct(stat.S_IMODE(app.stat().st_mode)),
        "zip_members": [{"name": m.filename, "size": m.file_size} for m in members],
        "ascii_string_count": len(strings),
        "utf16le_string_count": len(u16),
        "version_hit_count": len(version_hits),
        "py_symbol_count": len(py_symbols),
        "window_count": len(windows),
    }

    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    (OUT / "version_hits.txt").write_text("\n".join(version_hits) + "\n", encoding="utf-8")
    (OUT / "python_wrapper_symbols.txt").write_text("\n".join(py_symbols) + "\n", encoding="utf-8")
    (OUT / "keyword_windows.jsonl").write_text(
        "".join(json.dumps(w, ensure_ascii=False) + "\n" for w in windows),
        encoding="utf-8",
    )
    for name, text in file_cmds.items():
        (OUT / f"{name}.txt").write_text(text, encoding="utf-8")
    for name, text in extracted_text.items():
        out_name = name.replace("/", "__")
        (OUT / out_name).write_text(text, encoding="utf-8")

    summary = [
        f"zip_sha256={manifest['zip_sha256']}",
        f"tv_app_sha256={manifest['tv_app_sha256']}",
        f"tv_app_size={manifest['tv_app_size']}",
        f"ascii_strings={len(strings)} utf16le_strings={len(u16)}",
        f"version_hits={len(version_hits)} py_symbols={len(py_symbols)} windows={len(windows)}",
        "top_version_hits:",
        *version_hits[:80],
        "python_wrapper_symbols:",
        *py_symbols[:120],
    ]
    (OUT / "summary.txt").write_text("\n".join(summary) + "\n", encoding="utf-8")
    print("\n".join(summary[:40]))


if __name__ == "__main__":
    main()
