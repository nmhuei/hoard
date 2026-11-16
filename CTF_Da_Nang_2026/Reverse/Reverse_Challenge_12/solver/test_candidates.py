#!/usr/bin/env python3
import argparse
import json
import re
import subprocess
from pathlib import Path


def load_candidates(path: Path) -> list[str]:
    seen = []
    text = path.read_text(errors="replace")
    for m in re.finditer(r"s=(['\"])(.*?)(?<!\\)\1", text):
        raw = m.group(2)
        try:
            s = bytes(raw, "utf-8").decode("unicode_escape")
        except Exception:
            s = raw
        if len(s) == 16 and all(32 <= ord(ch) <= 126 for ch in s) and s not in seen:
            seen.append(s)
    return seen


def verify(base_url: str, password: str) -> str:
    payload = Path("/tmp/rev12_payload.json")
    payload.write_text(json.dumps({"password": password}))
    return subprocess.check_output([
        "curl", "-k", "-sS", "--max-time", "5",
        "-H", "Content-Type: application/json",
        "--data-binary", f"@{payload}",
        base_url.rstrip("/") + "/api/verify",
    ], text=True).strip()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("base_url", help="fresh LatticeAuth instance URL")
    ap.add_argument("--limit", type=int, default=100)
    ap.add_argument("--candidates", default="continuous_affine_nondegenerate.txt")
    args = ap.parse_args()
    candidates = load_candidates(Path(args.candidates))[: args.limit]
    print(f"loaded {len(candidates)} candidates")
    for i, s in enumerate(candidates, 1):
        out = verify(args.base_url, s)
        print(f"{i:03d} {s!r} -> {out}")
        if "true" in out.lower() or "flag{" in out.lower():
            print(f"HIT {s!r}")
            break


if __name__ == "__main__":
    main()
