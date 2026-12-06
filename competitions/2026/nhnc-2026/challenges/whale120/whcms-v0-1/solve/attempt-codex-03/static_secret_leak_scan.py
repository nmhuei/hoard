#!/usr/bin/env python3
import math
import re
from pathlib import Path
import subprocess
import json


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "static_secret_leak_scan"
OUT.mkdir(exist_ok=True)
REPORT = OUT / "report.json"
REPORT_MD = OUT / "report.md"


ROOTS = [
    CHAL / "handout",
    ATTEMPT / "work" / "dist-extract",
]

PATTERNS = {
    "flag": re.compile(r"NHNC\{[^}\s]{0,120}\}"),
    "token_wire": re.compile(r"[A-Za-z0-9_-]{20,}\.[0-9a-fA-F]{80}"),
    "v1_payload": re.compile(r"v1\|username=[^|\s]{1,80}\|role=[^|\s]{1,80}\|exp=\d+"),
    "signer_secret_name": re.compile(r"SIGNER_SECRET|signer_secret|x-whcms-internal", re.I),
    "private_key_name": re.compile(r"PRIVATE_KEY|uov_private|private", re.I),
    "password_words": re.compile(r"password|passwd|readerpw|whalepw|adminpw|default", re.I),
    "hex64": re.compile(r"(?<![0-9a-fA-F])[0-9a-fA-F]{64}(?![0-9a-fA-F])"),
}


def entropy_hex(s: str) -> float:
    counts = {}
    for ch in s.lower():
        counts[ch] = counts.get(ch, 0) + 1
    n = len(s)
    return -sum((c / n) * math.log2(c / n) for c in counts.values())


def strings_for(path: Path) -> str:
    try:
        data = path.read_bytes()
    except OSError:
        return ""
    if b"\x00" not in data and len(data) < 2_000_000:
        return data.decode("utf-8", "replace")
    got = subprocess.run(["strings", "-a", str(path)], text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return got.stdout


def main():
    hits = []
    files_seen = 0
    for root in ROOTS:
        if not root.exists():
            continue
        for path in sorted(p for p in root.rglob("*") if p.is_file()):
            rel = str(path.relative_to(CHAL))
            files_seen += 1
            text = strings_for(path)
            if not text:
                continue
            for name, pat in PATTERNS.items():
                for m in pat.finditer(text):
                    value = m.group(0)
                    if name == "flag" and value == "NHNC{TEST_ME}":
                        continue
                    item = {
                        "pattern": name,
                        "file": rel,
                        "value": value[:240],
                        "offset_text": m.start(),
                    }
                    if name == "hex64":
                        item["hex_entropy"] = entropy_hex(value)
                        if item["hex_entropy"] < 3.2:
                            continue
                    hits.append(item)
                    if len([h for h in hits if h["file"] == rel and h["pattern"] == name]) > 20:
                        break
    interesting = [
        h for h in hits
        if h["pattern"] in {"flag", "token_wire", "v1_payload"}
        or (h["pattern"] == "hex64" and h.get("hex_entropy", 0) > 3.6)
    ]
    report = {
        "roots": [str(r) for r in ROOTS],
        "files_seen": files_seen,
        "hit_count": len(hits),
        "interesting_count": len(interesting),
        "interesting": interesting[:200],
        "all_hits": hits[:1000],
    }
    REPORT.write_text(json.dumps(report, indent=2))
    md = ["# Static secret leak scan", "", f"- files_seen: `{files_seen}`", f"- hit_count: `{len(hits)}`", f"- interesting_count: `{len(interesting)}`", "", "## Interesting"]
    for h in interesting[:200]:
        md.append(f"- `{h['pattern']}` in `{h['file']}`: `{h['value']}`")
    REPORT_MD.write_text("\n".join(md) + "\n")
    print(json.dumps({"files_seen": files_seen, "hit_count": len(hits), "interesting_count": len(interesting), "interesting": interesting[:20]}, indent=2))


if __name__ == "__main__":
    main()
