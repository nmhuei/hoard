#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
MIDDLEWARE = ATTEMPT / "denny_github_gh/text/cyber-blog__blog_middleware.py.txt"
URLS = ATTEMPT / "denny_github_gh/text/cyber-blog__myblog_urls.py.txt"


def roc_to_gregorian(roc_yy: int, month: int, day: int) -> str:
    return f"{roc_yy + 1911:04d}{month:02d}{day:02d}"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--nonce", default="")
    args = parser.parse_args()

    evidence = "\n".join([MIDDLEWARE.read_text(encoding="utf-8"), URLS.read_text(encoding="utf-8")])
    matches = sorted(set(re.findall(r"denny(\d{6})", evidence)))
    if not matches:
        raise SystemExit("no dennyYYMMDD token found")

    # Denny is publicly 17 in 2026, so a ROC year 97 date means 2008-09-22.
    birthday_roc = matches[0]
    yy, mm, dd = int(birthday_roc[:2]), int(birthday_roc[2:4]), int(birthday_roc[4:6])
    birthday_gregorian = roc_to_gregorian(yy, mm, dd)

    candidates = [
        f"NHNC{{{birthday_roc}}}",
        f"NHNC{{{birthday_gregorian}}}",
        f"NHNC{{{birthday_gregorian[:4]}-{birthday_gregorian[4:6]}-{birthday_gregorian[6:]}}}",
        f"NHNC{{{birthday_roc[2:]}}}",
        f"NHNC{{denny{birthday_roc}}}",
    ]

    print("evidence: cyber-blog middleware/admin path contains /denny970922/")
    print(f"birthday_roc={birthday_roc}")
    print(f"birthday_gregorian={birthday_gregorian}")
    print("candidate_ranked:")
    for cand in candidates:
        print(cand)
    print(f"top_candidate={candidates[0]}")
    if args.nonce:
        print(args.nonce)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
