#!/usr/bin/env python3
"""Offline-only audit for cucumber-farm signed-save samples.

This script intentionally uses only files shipped in the handoff.  It:
  * parses the six known plaintext pickle/digest pairs from README.md,
  * summarizes decoded pickle state and checks for duplicate exact payloads,
  * mines local text/zip metadata/file hashes for candidate signing keys,
  * tests common 64-hex digest constructions against all samples.

It is designed as a reproducible negative/positive probe for the attempt notes.
"""
from __future__ import annotations

import base64
import binascii
import hashlib
import hmac
import json
import os
import pickle
import re
import struct
import sys
import time
import unicodedata
import zipfile
from collections import Counter, OrderedDict
from pathlib import Path
from typing import Callable, Iterable

ROOT = Path(__file__).resolve().parents[2]
OUTDIR = Path(__file__).resolve().parent
README = ROOT / "README.md"
ZIP_PATH = ROOT.parent / "cucumber-farm-handoff.zip"

SAMPLE_RE = re.compile(
    r"SAMPLE\s+(\d+):\s+digest=([0-9a-f]{64})\s+\s*b64\(pickle\)=([A-Za-z0-9+/=]+)",
    re.MULTILINE,
)


def parse_samples():
    text = README.read_text(encoding="utf-8")
    samples = []
    for m in SAMPLE_RE.finditer(text):
        idx = int(m.group(1))
        digest_hex = m.group(2)
        b64 = m.group(3)
        raw = base64.b64decode(b64)
        state = pickle.loads(raw)
        samples.append({
            "idx": idx,
            "digest_hex": digest_hex,
            "digest": bytes.fromhex(digest_hex),
            "b64": b64,
            "b64_bytes": b64.encode("ascii"),
            "raw": raw,
            "state": state,
        })
    if not samples:
        raise SystemExit("no samples found")
    return samples


def stable_state_summary(state: dict) -> dict:
    keys = [
        "cucumbers", "totalHarvested", "totalClicks", "startedAt", "lastUpdate",
        "owned", "badges", "consumables", "redeemedCodes", "achievements", "fatigue",
        "lastFatigueUpdate", "lastClickAt", "activeEvents", "eventCooldowns",
        "nextEventRoll",
    ]
    out = OrderedDict()
    for k in keys:
        v = state.get(k)
        if isinstance(v, float):
            out[k] = {"value": v, "hex": v.hex(), "be64": struct.pack(">d", v).hex()}
        else:
            out[k] = v
    return out


def iter_text_files():
    for p in sorted(ROOT.rglob("*")):
        try:
            relcheck = p.relative_to(ROOT).as_posix()
        except Exception:
            relcheck = str(p)
        if relcheck.startswith("solve/attempt-gpt-04/") or relcheck.startswith("solve/attempt-gpt-05/"):
            continue
        if p.is_file():
            try:
                data = p.read_bytes()
            except Exception:
                continue
            # Treat local markdown/yml/py/txt/json-ish files as key material sources.
            if p.suffix.lower() in {".md", ".yml", ".yaml", ".txt", ".py", ".json", ".html", ".css", ".js"}:
                try:
                    text = data.decode("utf-8")
                except UnicodeDecodeError:
                    text = data.decode("utf-8", "ignore")
                yield p, text, data
            else:
                yield p, "", data


def add_candidate(cands: OrderedDict[bytes, str], s: str | bytes, source: str):
    if isinstance(s, str):
        if not s:
            return
        variants = [s]
        # Unicode normalizations catch full-width/CJK presentation variants without online resources.
        for form in ("NFC", "NFD", "NFKC", "NFKD"):
            try:
                variants.append(unicodedata.normalize(form, s))
            except Exception:
                pass
        encodings = ["utf-8", "latin-1", "utf-16le", "utf-16be", "big5", "cp950", "gb18030"]
        for v in variants:
            v = v.strip("\x00\r\n\t ")
            if not v:
                continue
            for enc in encodings:
                try:
                    b = v.encode(enc)
                except Exception:
                    continue
                if 1 <= len(b) <= 128 and b not in cands:
                    cands[b] = f"{source}|{enc}:{v[:80]!r}"
    else:
        b = bytes(s)
        if 1 <= len(b) <= 128 and b not in cands:
            cands[b] = source


def mine_candidates() -> OrderedDict[bytes, str]:
    cands: OrderedDict[bytes, str] = OrderedDict()

    theme = [
        "cucumber", "cucumbers", "cucumber farm", "cucumber-farm", "cucumber_farm",
        "mutsumi", "Mutsumi", "wakaba", "wakaba mutsumi", "wakaba-mutsumi", "wakabamutsumi",
        "viivie", "viivie._.shark_", "itsneversun", "teagod", "chal3", "NHNC", "nhnc",
        "no hack no ctf", "nohacknoctf", "grey", "flag", "flag-cucumber", "revealFlag",
        "WELCOME", "cat-keyboard", "boom", "rain", "hacker", "tired-hands",
        "seed-pouch", "quantum-greenhouse", "小黃瓜", "睦", "若葉睦", "睦雞卡",
        "已經不會有事了", "阿北睦雞卡", "I love Mutsumi", "Mutsumi likes eating cucumbers",
        "SimpleHTTP/0.6 Python/3.13.14", "Mutsumi.ico", "truth.bahamut.com.tw",
        "47099", "6a10a59affc2898f06f6fff7943c6091", "92a9160e7bf464b1bb9baa3546430cf4",
        "stu990450", "shin", "500", "8001", "2025", "2026", "202501",
    ]
    for t in theme:
        add_candidate(cands, t, "theme")

    # File names, path components, full lines, code spans, URLs, words/tokens, and adjacent word phrases.
    token_counter: Counter[str] = Counter()
    phrase_counter: Counter[str] = Counter()
    for p, text, data in iter_text_files():
        rel = p.relative_to(ROOT).as_posix()
        add_candidate(cands, rel, "path")
        add_candidate(cands, p.name, "filename")
        for part in Path(rel).parts:
            add_candidate(cands, part, "pathpart")
        # Whole-file byte hashes and metadata often get copied into quick CTF secrets.
        for hname, hfn in [("md5", hashlib.md5), ("sha1", hashlib.sha1), ("sha256", hashlib.sha256), ("sha512", hashlib.sha512)]:
            hx = hfn(data).hexdigest()
            add_candidate(cands, hx, f"file-{hname}-hex:{rel}")
            add_candidate(cands, bytes.fromhex(hx), f"file-{hname}-raw:{rel}")
        add_candidate(cands, format(binascii.crc32(data) & 0xFFFFFFFF, "08x"), f"file-crc32:{rel}")
        add_candidate(cands, str(len(data)), f"file-size:{rel}")
        if not text:
            continue
        for line in text.splitlines():
            stripped = line.strip()
            if 1 <= len(stripped) <= 128:
                add_candidate(cands, stripped, f"line:{rel}")
                phrase_counter[stripped] += 1
            # Code spans/backticks, quoted strings, URL/domain fragments.
            for m in re.finditer(r"`([^`]{1,128})`", line):
                add_candidate(cands, m.group(1), f"code:{rel}")
            for m in re.finditer(r"['\"]([^'\"]{1,128})['\"]", line):
                add_candidate(cands, m.group(1), f"quote:{rel}")
            for m in re.finditer(r"https?://[^\s)]+", line):
                url = m.group(0).rstrip(".,")
                add_candidate(cands, url, f"url:{rel}")
                for piece in re.split(r"[/:?&=#._-]+", url):
                    if piece:
                        add_candidate(cands, piece, f"urlpart:{rel}")
            # ASCII-ish words and compact symbols, including hex strings and identifiers.
            words = re.findall(r"[A-Za-z0-9_./:-]{2,80}", line)
            for w in words:
                token_counter[w] += 1
            # Also grab short CJK runs as possible copied secrets/redeem codes.
            for w in re.findall(r"[\u3400-\u9fff\u3040-\u30ff\uac00-\ud7af]{1,40}", line):
                token_counter[w] += 1
            # Phrases of 2..4 adjacent tokens from each line.
            basic = [w for w in re.findall(r"[A-Za-z][A-Za-z0-9_-]{1,30}", line) if len(w) <= 30]
            for n in (2, 3, 4):
                for i in range(max(0, len(basic) - n + 1)):
                    phrase = " ".join(basic[i:i+n])
                    phrase_counter[phrase] += 1
    for w, _ in token_counter.most_common(100000):
        add_candidate(cands, w, "token")
    for ph, _ in phrase_counter.most_common(20000):
        add_candidate(cands, ph, "phrase")

    # ZIP central-directory metadata from the exact handoff archive.
    if ZIP_PATH.exists():
        add_candidate(cands, ZIP_PATH.name, "zip-name")
        with zipfile.ZipFile(ZIP_PATH) as zf:
            add_candidate(cands, str(len(zf.infolist())), "zip-entry-count")
            for info in zf.infolist():
                fields = [
                    info.filename, Path(info.filename).name, format(info.CRC, "08x"),
                    str(info.file_size), str(info.compress_size), "-".join(map(str, info.date_time)),
                ]
                for f in fields:
                    add_candidate(cands, f, "zipinfo")

    # Transform strings after initial mining. Keep this bounded but richer than one-off theme checks.
    original_strings = []
    for b in list(cands.keys()):
        try:
            s = b.decode("utf-8")
        except UnicodeDecodeError:
            continue
        if 1 <= len(s) <= 80:
            original_strings.append(s)
    years = ["2024", "2025", "2026", "202501", "1337", "500", "8001", "47099"]
    seps = ["", "_", "-", ".", "!", "@", "#"]
    for s in original_strings[:12000]:
        base_variants = {
            s, s.lower(), s.upper(), s.title(), s.capitalize(), s.swapcase(),
            s.replace(" ", ""), s.replace(" ", "_"), s.replace(" ", "-"),
            s.replace("-", "_"), s.replace("_", "-"),
            re.sub(r"[^A-Za-z0-9]", "", s),
            s[::-1],
        }
        # simple l33t for common letters
        leet = s.lower().translate(str.maketrans({"a":"4", "e":"3", "i":"1", "o":"0", "s":"5", "t":"7"}))
        base_variants.add(leet)
        for v in base_variants:
            if v:
                add_candidate(cands, v, "transform")
        # Affixes only for compact values to avoid explosion.
        compact = re.sub(r"[^A-Za-z0-9_-]", "", s)
        if 2 <= len(compact) <= 32:
            for y in years:
                for sep in seps[:4]:
                    add_candidate(cands, compact + sep + y, "affix")
                    add_candidate(cands, y + sep + compact, "affix")
        # Hash-derived key bytes from promising strings.
        for hname, hfn in [("md5", hashlib.md5), ("sha1", hashlib.sha1), ("sha256", hashlib.sha256)]:
            db = hfn(s.encode("utf-8", "ignore")).digest()
            add_candidate(cands, db, f"hashraw:{hname}")
            add_candidate(cands, db.hex(), f"hashhex:{hname}")
    return cands


def make_message_views(sample):
    raw = sample["raw"]
    b64 = sample["b64_bytes"]
    state = sample["state"]
    # Deterministic semantic views, for formula families that prior attempts may not have covered with current local text.
    json_state = json.dumps(state, sort_keys=True, separators=(",", ":"), ensure_ascii=False, default=str).encode("utf-8")
    repr_state = repr(state).encode("utf-8")
    hex_raw = raw.hex().encode("ascii")
    return OrderedDict([
        ("raw_pickle", raw),
        ("b64_text", b64),
        ("hex_raw", hex_raw),
        ("json_state", json_state),
        ("repr_state", repr_state),
    ])


def digest_formulas_for_key(key: bytes, msg: bytes):
    # All functions return 32 raw bytes. Compare to bytes.fromhex(server digest).
    yield "hmac-sha256", hmac.new(key, msg, hashlib.sha256).digest()
    yield "hmac-sha224+pad", hmac.new(key, msg, hashlib.sha224).digest().ljust(32, b"\x00")
    yield "hmac-sha1+md5", hmac.new(key, msg, hashlib.sha1).digest() + hmac.new(key, msg, hashlib.md5).digest()[:12]
    yield "hmac-sha512[:32]", hmac.new(key, msg, hashlib.sha512).digest()[:32]
    yield "hmac-sha512[-32:]", hmac.new(key, msg, hashlib.sha512).digest()[-32:]
    yield "hmac-sha3_256", hmac.new(key, msg, hashlib.sha3_256).digest()
    yield "sha256(key+msg)", hashlib.sha256(key + msg).digest()
    yield "sha256(msg+key)", hashlib.sha256(msg + key).digest()
    yield "sha256(key+msg+key)", hashlib.sha256(key + msg + key).digest()
    yield "sha256(msg+key+msg)", hashlib.sha256(msg + key + msg).digest()
    yield "sha256(key+sha256(msg))", hashlib.sha256(key + hashlib.sha256(msg).digest()).digest()
    yield "sha256(sha256(msg)+key)", hashlib.sha256(hashlib.sha256(msg).digest() + key).digest()
    yield "sha512(key+msg)[:32]", hashlib.sha512(key + msg).digest()[:32]
    yield "sha512(msg+key)[:32]", hashlib.sha512(msg + key).digest()[:32]
    yield "sha3_256(key+msg)", hashlib.sha3_256(key + msg).digest()
    yield "sha3_256(msg+key)", hashlib.sha3_256(msg + key).digest()
    # keyed BLAKE: key limited to 32 bytes for blake2s; 64 for blake2b.
    if len(key) <= 32:
        yield "blake2s-keyed", hashlib.blake2s(msg, key=key).digest()
    if len(key) <= 64:
        yield "blake2b-keyed-32", hashlib.blake2b(msg, key=key, digest_size=32).digest()


def test_candidates(samples, candidates: OrderedDict[bytes, str], max_keys: int | None = None):
    t0 = time.time()
    first = samples[0]
    first_views = make_message_views(first)
    target0 = first["digest"]
    matches = []
    checked = 0
    formula_checks = 0
    keys_iter = list(candidates.items())
    if max_keys is not None:
        keys_iter = keys_iter[:max_keys]
    # Bound runtime; set MAX_KEYS=0 to disable cap.
    env_cap = os.environ.get("MAX_KEYS")
    if max_keys is None and env_cap is not None:
        val = int(env_cap)
        if val > 0:
            keys_iter = keys_iter[:val]
    for key, source in keys_iter:
        checked += 1
        # First-sample filter. A real match here is overwhelmingly likely; then validate all samples.
        for view_name, msg0 in first_views.items():
            for formula_name, got in digest_formulas_for_key(key, msg0):
                formula_checks += 1
                if got != target0:
                    continue
                ok = True
                details = []
                for smp in samples:
                    msg = make_message_views(smp)[view_name]
                    got2 = dict(digest_formulas_for_key(key, msg))[formula_name]
                    details.append(got2.hex())
                    if got2 != smp["digest"]:
                        ok = False
                        break
                rec = {
                    "key_hex": key.hex(),
                    "key_utf8": key.decode("utf-8", "replace"),
                    "key_source": source,
                    "view": view_name,
                    "formula": formula_name,
                    "valid_all_samples": ok,
                    "digests": details,
                }
                matches.append(rec)
                print("MATCH_CANDIDATE", json.dumps(rec, ensure_ascii=False), flush=True)
    return {
        "keys_checked": checked,
        "formula_checks_first_sample": formula_checks,
        "seconds": time.time() - t0,
        "matches": matches,
    }


def unkeyed_relations(samples):
    """Check a compact set of unkeyed views and fixed-mask relations across all six samples."""
    rels = []
    views_by_sample = [make_message_views(s) for s in samples]
    algs: list[tuple[str, Callable[[bytes], bytes]]] = [
        ("md5+md5", lambda m: hashlib.md5(m).digest() * 2),
        ("sha1+sha1part", lambda m: hashlib.sha1(m).digest() + hashlib.sha1(m).digest()[:12]),
        ("sha224+zeros", lambda m: hashlib.sha224(m).digest().ljust(32, b"\0")),
        ("sha256", lambda m: hashlib.sha256(m).digest()),
        ("sha512[:32]", lambda m: hashlib.sha512(m).digest()[:32]),
        ("sha512[-32:]", lambda m: hashlib.sha512(m).digest()[-32:]),
        ("sha3_256", lambda m: hashlib.sha3_256(m).digest()),
        ("blake2s", lambda m: hashlib.blake2s(m).digest()),
        ("blake2b32", lambda m: hashlib.blake2b(m, digest_size=32).digest()),
    ]
    for view in views_by_sample[0].keys():
        for alg_name, fn in algs:
            vals = [fn(vs[view]) for vs in views_by_sample]
            targets = [s["digest"] for s in samples]
            if vals == targets:
                rels.append({"relation": "exact", "view": view, "alg": alg_name})
            xor0 = bytes(a ^ b for a, b in zip(vals[0], targets[0]))
            if all(bytes(a ^ b for a, b in zip(v, t)) == xor0 for v, t in zip(vals, targets)):
                rels.append({"relation": "xor-constant", "view": view, "alg": alg_name, "mask_hex": xor0.hex()})
            # Integer add/sub masks in big/little endian.
            for endian in ("big", "little"):
                mod = 1 << 256
                diffs_add = [((int.from_bytes(t, endian) - int.from_bytes(v, endian)) % mod) for v, t in zip(vals, targets)]
                diffs_sub = [((int.from_bytes(v, endian) - int.from_bytes(t, endian)) % mod) for v, t in zip(vals, targets)]
                if len(set(diffs_add)) == 1:
                    rels.append({"relation": f"add-constant-{endian}", "view": view, "alg": alg_name, "constant_hex": diffs_add[0].to_bytes(32, endian).hex()})
                if len(set(diffs_sub)) == 1:
                    rels.append({"relation": f"sub-constant-{endian}", "view": view, "alg": alg_name, "constant_hex": diffs_sub[0].to_bytes(32, endian).hex()})
    return rels


def main():
    samples = parse_samples()
    print(f"parsed {len(samples)} samples from {README}")
    raw_counts = Counter(s["raw"] for s in samples)
    digest_counts = Counter(s["digest"] for s in samples)
    summaries = []
    for s in samples:
        summaries.append({
            "idx": s["idx"],
            "raw_len": len(s["raw"]),
            "b64_len": len(s["b64"]),
            "digest_hex": s["digest_hex"],
            "sha256_raw": hashlib.sha256(s["raw"]).hexdigest(),
            "sha256_b64": hashlib.sha256(s["b64_bytes"]).hexdigest(),
            "state_summary": stable_state_summary(s["state"]),
        })
    print("duplicate_exact_payloads", {k.hex()[:16]: v for k, v in raw_counts.items() if v > 1})
    print("duplicate_digests", {k.hex(): v for k, v in digest_counts.items() if v > 1})

    cands = mine_candidates()
    print(f"mined {len(cands)} unique candidate key byte strings from local artifacts")
    rels = unkeyed_relations(samples)
    print(f"unkeyed/fixed-mask relations found: {len(rels)}")
    result = test_candidates(samples, cands)
    report = {
        "root": str(ROOT),
        "zip_path": str(ZIP_PATH),
        "sample_count": len(samples),
        "summaries": summaries,
        "duplicate_exact_payload_count": sum(1 for v in raw_counts.values() if v > 1),
        "duplicate_digest_count": sum(1 for v in digest_counts.values() if v > 1),
        "candidate_key_count": len(cands),
        "candidate_examples": [
            {"hex": k.hex(), "utf8": k.decode("utf-8", "replace"), "source": v}
            for k, v in list(cands.items())[:200]
        ],
        "unkeyed_relations": rels,
        "candidate_probe": result,
    }
    out = OUTDIR / "offline_local_artifact_probe_results.json"
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"wrote {out}")
    if result["matches"] or rels:
        print("positive finding present")
        return 1
    print("no digest formula/key match found")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
