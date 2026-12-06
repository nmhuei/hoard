#!/usr/bin/env python3
import base64
import json
import re
import zipfile
from pathlib import Path


ATT = Path(__file__).resolve().parent
CHAL = ATT.parents[1]
OUT = ATT / "exposed_token_hunt"
OUT.mkdir(exist_ok=True)

TOKEN_RE = re.compile(rb"([A-Za-z0-9_-]{20,300})\.([0-9a-fA-F]{80})")
HEX_SIG_RE = re.compile(rb"\b[0-9a-fA-F]{80}\b")
RAW_ADMIN = b"v1|username=whale|role=admin|exp="
RAW_MEMBER = b"v1|username=reader|role=member|exp="


def b64url_decode(s: bytes):
    try:
        return base64.urlsafe_b64decode(s + b"=" * ((4 - len(s) % 4) % 4))
    except Exception:
        return None


def iter_sources():
    zpath = CHAL / "handout" / "dist.zip"
    if zpath.exists():
        with zipfile.ZipFile(zpath) as zf:
            for name in zf.namelist():
                if name.endswith("/"):
                    continue
                try:
                    data = zf.read(name)
                except Exception:
                    continue
                yield f"zip:{name}", data

    roots = [
        CHAL / "solve" / "attempt-codex-04" / "pkg_vfs_extract_all",
        CHAL / "solve" / "attempt-codex-04" / "bytecode_inputs_complete",
        CHAL / "solve" / "attempt-codex-03" / "docker_runtime_samples",
        CHAL / "solve" / "attempt-codex-03" / "module_dump",
    ]
    for root in roots:
        if not root.exists():
            continue
        for p in root.rglob("*"):
            if not p.is_file():
                continue
            try:
                if p.stat().st_size > 80 * 1024 * 1024:
                    continue
                yield str(p.relative_to(CHAL)), p.read_bytes()
            except Exception:
                continue


def around(data: bytes, pos: int, n=80):
    lo = max(0, pos - n)
    hi = min(len(data), pos + n)
    return data[lo:hi].decode("utf-8", "replace")


def main():
    token_hits = []
    raw_hits = []
    sig_hits = []
    decoded_admin_like = []

    for name, data in iter_sources():
        for needle, label in [(RAW_ADMIN, "raw_admin_payload"), (RAW_MEMBER, "raw_member_payload")]:
            start = 0
            while True:
                idx = data.find(needle, start)
                if idx < 0:
                    break
                raw_hits.append({"source": name, "label": label, "offset": idx, "context": around(data, idx)})
                start = idx + 1

        for m in TOKEN_RE.finditer(data):
            left, sig = m.group(1), m.group(2)
            decoded = b64url_decode(left)
            rec = {
                "source": name,
                "offset": m.start(),
                "left": left.decode("ascii", "replace")[:300],
                "sig": sig.decode("ascii"),
                "decoded": decoded.decode("utf-8", "replace")[:500] if decoded else None,
                "context": around(data, m.start()),
            }
            token_hits.append(rec)
            if decoded and b"username=whale" in decoded and b"role=admin" in decoded:
                decoded_admin_like.append(rec)

        # Keep only a small sample of loose 80-hex values per file so SQLite/build hashes do not dominate.
        per_file = 0
        for m in HEX_SIG_RE.finditer(data):
            if per_file >= 5:
                break
            sig_hits.append({"source": name, "offset": m.start(), "hex": m.group(0).decode("ascii"), "context": around(data, m.start(), 48)})
            per_file += 1

    report = {
        "token_hit_count": len(token_hits),
        "decoded_admin_like_count": len(decoded_admin_like),
        "raw_hit_count": len(raw_hits),
        "loose_80hex_sample_count": len(sig_hits),
        "decoded_admin_like": decoded_admin_like,
        "raw_hits": raw_hits[:200],
        "token_hits_sample": token_hits[:200],
        "loose_80hex_samples": sig_hits[:200],
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps({
        "token_hit_count": report["token_hit_count"],
        "decoded_admin_like_count": report["decoded_admin_like_count"],
        "raw_hit_count": report["raw_hit_count"],
        "loose_80hex_sample_count": report["loose_80hex_sample_count"],
        "admin_sources": sorted({x["source"] for x in decoded_admin_like}),
        "raw_sources": sorted({x["source"] for x in raw_hits}),
    }, indent=2) + "\n")
    print((OUT / "summary.json").read_text())


if __name__ == "__main__":
    main()
