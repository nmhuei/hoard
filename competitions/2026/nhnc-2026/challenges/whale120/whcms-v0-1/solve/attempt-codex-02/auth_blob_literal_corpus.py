#!/usr/bin/env python3
import argparse
import json
import re
from pathlib import Path


KEYWORDS = [
    "session", "sessions", "sid", "cookie", "currentUser", "requireLogin", "issueSession", "clearSession",
    "findUser", "sha256", "password", "password_hash", "username", "role", "admin", "member", "whale",
    "reader", "sign-token", "SIGNER_SECRET", "SIGNER_SECRET_PATH", "x-whcms-internal", "token", "verify",
    "public-key", "PRIVATE_KEY", "randomBytes", "default", "guest", "debug", "fallback", "secret",
]


def strings(buf, min_len=4):
    out = []
    cur = bytearray()
    for b in buf:
        if 32 <= b <= 126:
            cur.append(b)
        else:
            if len(cur) >= min_len:
                out.append(cur.decode("ascii", "replace"))
            cur.clear()
    if len(cur) >= min_len:
        out.append(cur.decode("ascii", "replace"))
    return out


def interesting_context(items, radius=6):
    hits = []
    low_keywords = [k.lower() for k in KEYWORDS]
    for i, s in enumerate(items):
        sl = s.lower()
        matched = [KEYWORDS[j] for j, k in enumerate(low_keywords) if k in sl]
        if matched:
            lo = max(0, i - radius)
            hi = min(len(items), i + radius + 1)
            hits.append({"index": i, "literal": s, "matched": matched, "context": items[lo:hi]})
    return hits


def suspicious_literals(items):
    patterns = [
        re.compile(r"^[0-9a-f]{32,128}$", re.I),
        re.compile(r"(secret|password|token|admin|guest|debug|default|fallback)", re.I),
        re.compile(r"NHNC\\{|flag\\{", re.I),
    ]
    return [s for s in items if any(p.search(s) for p in patterns)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prior-extract", default="../attempt-gpt-05/work/pkg-extract-web")
    ap.add_argument("--dist", default="work/handout-extract/dist")
    ap.add_argument("--out", default="auth_blob_literal_corpus.json")
    args = ap.parse_args()
    base = Path(__file__).resolve().parent
    prior = (base / args.prior_extract).resolve()
    dist = (base / args.dist).resolve()
    targets = []
    for name in [
        "snapshot__chal__src__auth.js.type0.brdec",
        "snapshot__chal__src__server.js.type0.brdec",
        "snapshot__chal__src__signer.js.type0.brdec",
        "snapshot__chal__src__config.js.type0.brdec",
        "snapshot__chal__src__crypto__uov.js.type0.brdec",
    ]:
        targets.append(prior / name)
    for name in ["bin/whcms-web", "bin/whcms-signer", "bin/whcms-init", "bin/whws", "public/assets/realtime.js"]:
        targets.append(dist / name)

    report = []
    for path in targets:
        rec = {"path": str(path), "exists": path.exists()}
        if path.exists():
            data = path.read_bytes()
            ss = strings(data)
            rec["size"] = len(data)
            rec["string_count"] = len(ss)
            rec["contexts"] = interesting_context(ss)
            rec["suspicious"] = suspicious_literals(ss)[:200]
            rec["unique_keywords"] = sorted({m for h in rec["contexts"] for m in h["matched"]})
        report.append(rec)

    Path(args.out).write_text(json.dumps({"keywords": KEYWORDS, "report": report}, indent=2, sort_keys=True), encoding="utf-8")
    for rec in report:
        print("\n==", rec["path"], "exists", rec["exists"], "strings", rec.get("string_count"))
        print("keywords", rec.get("unique_keywords"))
        for h in rec.get("contexts", [])[:15]:
            print("@", h["index"], h["matched"], repr(h["literal"]))
            print("   ctx:", " | ".join(h["context"][:10]))
        if rec.get("suspicious"):
            print("suspicious:", rec["suspicious"][:20])


if __name__ == "__main__":
    main()
