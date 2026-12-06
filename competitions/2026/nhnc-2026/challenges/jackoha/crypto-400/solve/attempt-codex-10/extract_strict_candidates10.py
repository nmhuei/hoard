#!/usr/bin/env python3
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ATTEMPTS = ROOT / "solve"
PAT = re.compile(r"NHNC\{[^}\r\n]{1,220}\}")
STRICT_BODY = re.compile(r"^[A-Za-z0-9_!?:.,+\-/=]+$")


def is_strict(flag):
    body = flag[5:-1]
    return bool(STRICT_BODY.match(body))


def main():
    seen = {}
    for path in sorted(ATTEMPTS.glob("attempt-*/*")):
        if not path.is_file():
            continue
        if path.name == "session.log":
            continue
        if path.name.startswith("strict_candidates10"):
            continue
        if path.suffix.lower() in {".png", ".json"}:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for m in PAT.finditer(text):
            flag = m.group(0)
            rec = seen.setdefault(flag, {"count": 0, "paths": set(), "strict": is_strict(flag)})
            rec["count"] += 1
            rec["paths"].add(str(path.relative_to(ROOT)))

    print("STRICT10_TOTAL", len(seen))
    strict = [(flag, rec) for flag, rec in seen.items() if rec["strict"]]
    print("STRICT10_STRICT_COUNT", len(strict))
    for flag, rec in sorted(strict, key=lambda kv: (-kv[1]["count"], kv[0])):
        paths = ",".join(sorted(rec["paths"])[:4])
        print("STRICT10_CANDIDATE", len(flag), rec["count"], flag, "PATHS", paths)


if __name__ == "__main__":
    main()
