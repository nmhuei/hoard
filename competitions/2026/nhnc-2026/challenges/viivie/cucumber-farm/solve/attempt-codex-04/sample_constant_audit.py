#!/usr/bin/env python3
"""Compare embedded live-oracle sample constants with README sample strings."""
from __future__ import annotations

import base64
import difflib
import importlib.util
import pickle
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
README = ROOT / "README.md"
ORACLE = HERE / "live_logic_bypass_oracle.py"


def load_oracle_samples():
    spec = importlib.util.spec_from_file_location("live_logic_bypass_oracle", ORACLE)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return {int(s["id"]): s for s in mod.SAMPLES}


def parse_readme_samples():
    text = README.read_text(encoding="utf-8")
    pattern = re.compile(
        r"SAMPLE (?P<id>\d+): digest=(?P<digest>[0-9a-f]{64})\n\s+b64\(pickle\)=(?P<b64>[A-Za-z0-9+/=]+)"
    )
    return {int(m.group("id")): {"digest": m.group("digest"), "b64": m.group("b64")} for m in pattern.finditer(text)}


def main():
    embedded = load_oracle_samples()
    readme = parse_readme_samples()
    for sid in sorted(readme):
        e = embedded.get(sid)
        r = readme[sid]
        print(f"sample {sid}: readme_b64_len={len(r['b64'])} embedded_b64_len={len(e['b64']) if e else 'missing'}")
        if not e:
            continue
        print(f"  digest_match={e['digest'] == r['digest']} b64_match={e['b64'] == r['b64']}")
        for name, val in [("readme", r["b64"]), ("embedded", e["b64"])]:
            try:
                raw = base64.b64decode(val, validate=True)
                pickle.loads(raw)
                print(f"  {name}: raw_len={len(raw)} pickle=ok")
            except Exception as exc:
                print(f"  {name}: error={type(exc).__name__}:{exc}")
        if e["b64"] != r["b64"]:
            for line in difflib.unified_diff([e["b64"]], [r["b64"]], fromfile="embedded", tofile="readme", lineterm=""):
                print(line)


if __name__ == "__main__":
    main()
