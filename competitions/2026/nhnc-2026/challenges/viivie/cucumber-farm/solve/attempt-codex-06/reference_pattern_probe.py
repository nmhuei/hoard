#!/usr/bin/env python3
import json
import re
import subprocess
import time
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "reference-pattern-probe" / time.strftime("%Y%m%d-%H%M%S")
REFSEARCH = Path("/Users/jeromequeck/CTF/toolkit/refsearch")
FLAG_RE = re.compile(r"NHNC\{[^}\r\n]{0,200}\}")

QUERIES = [
    "python pickle hmac signed save base64 verify bypass ctf",
    "pickle loads digest check before unpickle ctf hmac",
    "base64 b64decode validate false hmac pickle ctf",
    "signed pickle save file sha256 digest ctf",
    "python http.server pickle save ctf exploit",
]


def run_query(query, idx):
    raw_file = OUT / f"query_{idx:02d}.txt"
    try:
        proc = subprocess.run(
            [str(REFSEARCH), query],
            cwd=str(ATTEMPT),
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=45,
        )
        raw_file.write_text(proc.stdout + "\n--- STDERR ---\n" + proc.stderr, encoding="utf-8", errors="replace")
        text = proc.stdout + proc.stderr
        return {
            "query": query,
            "returncode": proc.returncode,
            "raw_file": raw_file.name,
            "flags": FLAG_RE.findall(text),
            "pickle_hits": len(re.findall(r"pickle|unpickle|loads|HMAC|base64|digest|signature", text, re.I)),
            "preview": text[:2000],
        }
    except Exception as exc:
        return {"query": query, "exception": repr(exc), "raw_file": raw_file.name}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    results = [run_query(q, i) for i, q in enumerate(QUERIES)]
    flags = sorted({flag for result in results for flag in result.get("flags", [])})
    summary = {
        "queries": QUERIES,
        "flags": flags,
        "results": results,
    }
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "summary": str(OUT / "summary.json"),
        "flag_count": len(flags),
        "nonempty": sum(1 for r in results if (r.get("preview") or "").strip()),
        "pickle_hit_total": sum(r.get("pickle_hits", 0) for r in results),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
