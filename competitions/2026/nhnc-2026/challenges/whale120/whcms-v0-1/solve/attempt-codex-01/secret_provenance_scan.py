#!/usr/bin/env python3
import argparse
import json
import re
from pathlib import Path


PATTERNS = [
    b"SIGNER_SECRET_PATH",
    b"signer_secret",
    b"x-whcms-internal",
    b"/sign-token",
    b"SIGNER_URL",
    b"SIGNER_PORT",
    b"PRIVATE_KEY_PATH",
    b"PUBLIC_KEY_PATH",
    b"DB_PATH",
    b"SESSION",
    b"session",
    b"sid",
    b"cookie",
    b"randomBytes",
    b"random",
    b"createHash",
    b"sha256",
    b"readFileSync",
    b"writeFileSync",
    b"fetch",
    b"axios",
    b"http://",
    b"https://",
    b"127.0.0.1",
    b"9100",
    b"admin",
    b"whale",
    b"reader",
    b"member",
]

SUSPECT_SECRET_RE = re.compile(rb"(?i)(secret|token|key|internal|signer|password|admin|whale)")
ASCII_RE = re.compile(rb"[ -~]{4,}")


def rel(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


def printable_context(data: bytes, off: int, radius: int = 160) -> str:
    chunk = data[max(0, off - radius) : min(len(data), off + radius)]
    return "".join(chr(b) if b in b"\r\n\t" or 32 <= b <= 126 else "." for b in chunk)


def strings_near(data: bytes, off: int, radius: int = 2048) -> list[str]:
    chunk = data[max(0, off - radius) : min(len(data), off + radius)]
    out = []
    for m in ASCII_RE.finditer(chunk):
        s = m.group(0)
        if SUSPECT_SECRET_RE.search(s) or len(s) >= 12:
            out.append(s.decode("latin1", "replace"))
    return out[:60]


def iter_files(root: Path, attempt: Path):
    bases = [
        attempt / "visual_lsb_work" / "extract" / "dist",
        root / "solve" / "attempt-gpt-05" / "work" / "pkg-extract-web",
        root / "solve" / "attempt-gpt-05" / "work",
    ]
    seen = set()
    for base in bases:
        if not base.exists():
            continue
        for p in base.rglob("*"):
            if not p.is_file():
                continue
            if p.name.endswith((".png", ".jpg", ".pgm")):
                continue
            key = str(p.resolve())
            if key in seen:
                continue
            seen.add(key)
            yield p


def scan_file(path: Path, root: Path):
    data = path.read_bytes()
    matches = []
    low = data.lower()
    for pat in PATTERNS:
        start = 0
        pat_low = pat.lower()
        while True:
            off = low.find(pat_low, start)
            if off < 0:
                break
            matches.append(
                {
                    "pattern": pat.decode("latin1"),
                    "offset": off,
                    "context": printable_context(data, off),
                    "near_strings": strings_near(data, off),
                }
            )
            start = off + 1
            if len([m for m in matches if m["pattern"] == pat.decode("latin1")]) >= 20:
                break
    return {
        "path": rel(path, root),
        "size": len(data),
        "matches": matches,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--attempt", required=True)
    args = ap.parse_args()
    root = Path(args.root).resolve()
    attempt = (root / args.attempt).resolve()
    outdir = attempt / "secret_provenance"
    outdir.mkdir(parents=True, exist_ok=True)

    results = []
    for p in iter_files(root, attempt):
        try:
            r = scan_file(p, root)
        except Exception as e:
            r = {"path": rel(p, root), "error": str(e), "matches": []}
        if r.get("matches"):
            results.append(r)

    (outdir / "matches.json").write_text(json.dumps(results, indent=2, sort_keys=True))
    with open(outdir / "matches.txt", "w") as f:
        for r in results:
            f.write(f"## {r['path']} size={r.get('size')}\n")
            for m in r["matches"]:
                f.write(f"- {m['pattern']} @ {m['offset']}\n")
                f.write(f"  context: {m['context']}\n")
                if m["near_strings"]:
                    f.write("  near:\n")
                    for s in m["near_strings"][:12]:
                        f.write(f"    {s!r}\n")
            f.write("\n")

    print(f"[+] files with matches: {len(results)}")
    total = sum(len(r["matches"]) for r in results)
    print(f"[+] total matches: {total}")
    for r in results[:40]:
        print(f"## {r['path']} size={r.get('size')}")
        for m in r["matches"][:12]:
            print(f"  - {m['pattern']} @ {m['offset']}: {m['context'][:220]}")


if __name__ == "__main__":
    main()
