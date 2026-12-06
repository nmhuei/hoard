#!/usr/bin/env python3
"""Fast all-candidate raw-pickle signer probe.

Uses the candidate miner in offline_local_artifact_probe.py but restricts formulas to the
primary handoff-specified signer surfaces over decoded pickle bytes:
  * HMAC-SHA256(key, pickle)
  * SHA256(key || pickle)
  * SHA256(pickle || key)
  * SHA256(key || pickle || key)
  * HMAC/SHA512-derived 32-byte tags and keyed BLAKE2 as secondary cheap checks.
"""
from __future__ import annotations
import hashlib, hmac, json, os, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from offline_local_artifact_probe import parse_samples, mine_candidates  # type: ignore

OUT = HERE / "raw_pickle_candidate_probe_results.json"


def formulas(key: bytes, msg: bytes):
    yield "hmac-sha256", hmac.new(key, msg, hashlib.sha256).digest()
    yield "sha256(key+raw)", hashlib.sha256(key + msg).digest()
    yield "sha256(raw+key)", hashlib.sha256(msg + key).digest()
    yield "sha256(key+raw+key)", hashlib.sha256(key + msg + key).digest()
    yield "hmac-sha512[:32]", hmac.new(key, msg, hashlib.sha512).digest()[:32]
    yield "hmac-sha512[-32:]", hmac.new(key, msg, hashlib.sha512).digest()[-32:]
    if len(key) <= 32:
        yield "blake2s-keyed", hashlib.blake2s(msg, key=key).digest()
    if len(key) <= 64:
        yield "blake2b-keyed-32", hashlib.blake2b(msg, key=key, digest_size=32).digest()


def main():
    samples = parse_samples()
    cands = mine_candidates()
    items = list(cands.items())
    cap = int(os.environ.get("MAX_KEYS", "0") or "0")
    if cap > 0:
        items = items[:cap]
    print(f"samples={len(samples)} candidate_keys={len(cands)} checking={len(items)}", flush=True)
    target0 = samples[0]["digest"]
    raw0 = samples[0]["raw"]
    matches = []
    t0 = time.time()
    checks = 0
    for idx, (key, source) in enumerate(items, 1):
        for name, got in formulas(key, raw0):
            checks += 1
            if got == target0:
                ok = True
                for s in samples[1:]:
                    if dict(formulas(key, s["raw"]))[name] != s["digest"]:
                        ok = False
                        break
                rec = {"key_hex": key.hex(), "key_utf8": key.decode("utf-8", "replace"), "source": source, "formula": name, "valid_all": ok}
                matches.append(rec)
                print("MATCH", json.dumps(rec, ensure_ascii=False), flush=True)
        if idx % 100000 == 0:
            print(f"progress keys={idx} checks={checks} elapsed={time.time()-t0:.1f}s", flush=True)
    result = {"candidate_key_count": len(cands), "keys_checked": len(items), "checks_first_sample": checks, "seconds": time.time()-t0, "matches": matches}
    OUT.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"wrote {OUT}")
    return 1 if matches else 0

if __name__ == "__main__":
    raise SystemExit(main())
