#!/usr/bin/env python3
import json
import re
from pathlib import Path


ROOT = Path("/work")
ATTEMPT = ROOT / "solve" / "attempt-codex-05"
APP = ATTEMPT / "fingerprint_out" / "extracted" / "watchingtv_binonly" / "tv-app" / "dist" / "tv-app"
OUT = ATTEMPT / "nuitka_clusters_out"

NEEDLES = [
    b"Backend.__init__",
    b"fetch_videos",
    b"fetch_video_description",
    b"get_subscriptions_json",
    b"subscriptions_changed",
    b"unsubscribe",
    b"config.yaml.example",
    b"mpv.conf.example",
    b"app_root",
    b"data_root",
    b"_load_codec_config",
    b"_setup_mpv_conf",
    b"backend/yt_api.pl",
    b"VoiceSearchHandler",
    b"GROQ_API_KEY",
    b"groq",
    b"transcribe",
    b"microphone",
    b"audio",
    b"voice",
    b"GamepadHandler",
]


def cstrings(blob: bytes, min_len=2):
    out = []
    for m in re.finditer(rb"[\x20-\x7e]{%d,}" % min_len, blob):
        s = m.group(0).decode("latin1", "replace")
        if len(s) <= 240:
            out.append({"rel": m.start(), "s": s})
    return out


def dump_cluster(data: bytes, idx: int, name: str, radius=9000):
    lo = max(0, idx - radius)
    hi = min(len(data), idx + radius)
    blob = data[lo:hi]
    strings = cstrings(blob)
    # Keep a deduplicated ordered token list for fast human reading.
    seen = set()
    ordered = []
    for item in strings:
        s = item["s"]
        if s not in seen:
            seen.add(s)
            ordered.append(s)
    rec = {
        "needle": name,
        "offset": idx,
        "window_start": lo,
        "window_end": hi,
        "strings": ordered,
    }
    safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", name)[:80]
    (OUT / f"cluster_{idx}_{safe}.json").write_text(json.dumps(rec, indent=2), encoding="utf-8")
    (OUT / f"cluster_{idx}_{safe}.txt").write_text("\n".join(ordered) + "\n", encoding="utf-8")
    return rec


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    data = APP.read_bytes()
    summary = []
    for needle in NEEDLES:
        pos = 0
        count = 0
        while True:
            idx = data.find(needle, pos)
            if idx < 0:
                break
            count += 1
            if count <= 8:
                rec = dump_cluster(data, idx, needle.decode("latin1", "replace"))
                summary.append({"needle": rec["needle"], "offset": rec["offset"], "strings": len(rec["strings"])})
            pos = idx + 1
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    lines = [f"{r['offset']:>12} {r['needle']} strings={r['strings']}" for r in summary]
    (OUT / "summary.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[:120]))


if __name__ == "__main__":
    main()
