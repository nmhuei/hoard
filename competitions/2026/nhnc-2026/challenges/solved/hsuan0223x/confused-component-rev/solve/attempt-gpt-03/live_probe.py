#!/usr/bin/env python3
"""
confused-component-rev :: ONE-SHOT comprehensive live probe.

Instances are operator-spun and die in minutes -> we get ONE run per instance, so
this sweeps the FULL cross-product of the two remaining independent suspects in a
single pass (primary-first, deduped, capped):

  (1) TOKEN STRUCTURE  -- how admin_payload / proof are embedded, and what exact
      bytes the server feeds the CCVM as `payload`. TOP suspect: the earlier build
      embedded admin_payload as a nested OBJECT and assumed the server re-serialized
      it byte-identically; the operator hint ("CANONICAL SERIALIZED admin payload")
      points at a STRING embed (server uses the provided bytes verbatim). All 20
      object-embed candidates 403'd live, so the re-serialization assumption is the
      prime suspect.
  (2) ALU OP IDENTITY  -- bytecode opcodes are pinned by disassembly but their
      arithmetic MEANING (op04/op05/op0A combine, op06 rotate dir/amount) is assumed.

Every candidate solves 16 RAW proof bytes over the EXACT bytes that structure feeds
as `payload`, for that ALU hypothesis, then encodes proof+nonce with one codec.

Usage (OPERATOR runs this; never hit a live instance from the analysis session):
    python3 live_probe.py --base-url http://chal3.teagod.tech:<PORT> [--max-candidates 500]

On the first non-403 status OR any NHNC{...} (excluding the p4th_1s_n0t_4lw4ys
decoy) it stops and records the exact winning (structure, ALU, encoding, nonce,
admin_payload bytes, token). Writes probe_results.json + prints a status Counter.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import re
import time
import urllib.request
import urllib.error
from collections import Counter, OrderedDict
from pathlib import Path

from ccvm_proof import parse_ccvm, rol8, ror8

FLAG_RE = re.compile(r"NHNC\{[^}\r\n]{1,240}\}")
DECOY = "p4th_1s_n0t_4lw4ys"
COMPONENT_PATH = "/assets/manual.css;name=auth;handler=component"

# ---------------------------------------------------------------------------
# encodings for 16 raw bytes -> JSON string (server decodes back to raw bytes)
# ---------------------------------------------------------------------------
ENCODINGS: "OrderedDict[str, object]" = OrderedDict([
    ("b64std",   lambda b: base64.b64encode(b).decode("ascii")),
    ("b64u",     lambda b: base64.urlsafe_b64encode(b).decode("ascii").rstrip("=")),
    ("b64u_pad", lambda b: base64.urlsafe_b64encode(b).decode("ascii")),
    ("hex",      lambda b: b.hex()),
])
ENC_ORDER = list(ENCODINGS)


def b64u_token(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).decode("ascii").rstrip("=")


# ---------------------------------------------------------------------------
# serializers for the admin_payload object -> canonical bytes (the CCVM payload)
# ---------------------------------------------------------------------------
def ser_bytes(ap: OrderedDict, kind: str) -> bytes:
    if kind == "ins":
        return json.dumps(ap, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    if kind == "sort":
        return json.dumps(ap, separators=(",", ":"), sort_keys=True, ensure_ascii=False).encode("utf-8")
    if kind == "spc":  # default separators ", " / ": " (spaces) -> shifts offsets
        return json.dumps(ap, ensure_ascii=False).encode("utf-8")
    raise ValueError(kind)


# ---------------------------------------------------------------------------
# ALU hypotheses. relation per record i:
#   left    = C1(payload[PA_i],   proof[2i])
#   inner   = C2(payload[PA_i+4], proof[2i+1])
#   rotated = ROT(inner, ramt_i)
#   result  = C3(left, rotated) & 0xff   ==  digest[4i]
# ---------------------------------------------------------------------------
def _c_fwd(op, a, b):     # combine forward
    if op == "xor": return (a ^ b) & 0xFF
    if op == "add": return (a + b) & 0xFF
    if op == "sub": return (a - b) & 0xFF          # a - b
    raise ValueError(op)

def _c_inv_second(op, res, a):   # given res=C(a,b) solve b
    if op == "xor": return (res ^ a) & 0xFF
    if op == "add": return (res - a) & 0xFF
    if op == "sub": return (a - res) & 0xFF        # res=a-b -> b=a-res
    raise ValueError(op)

def _rot(direction, x, n):
    return rol8(x, n) if direction == "rol" else ror8(x, n)

def _rot_inv(direction, x, n):
    return ror8(x, n) if direction == "rol" else rol8(x, n)

def _ramt(kind, i):
    if kind == "std":  return (7 + i) & 7
    if kind == "i":    return i & 7
    if kind == "zero": return 0
    raise ValueError(kind)


class ALU:
    def __init__(self, c1, c2, c3, rot, ramt):
        self.c1, self.c2, self.c3, self.rot, self.ramt = c1, c2, c3, rot, ramt
        self.label = f"{c1}_{c2}_{c3}_{rot}_{ramt}"

    def lhs(self, payload: bytes, proof: bytes, r) -> int:
        a = payload[r.payload_a] if r.payload_a < len(payload) else 0
        b = payload[r.payload_b] if r.payload_b < len(payload) else 0
        left = _c_fwd(self.c1, a, proof[r.proof_a])
        inner = _c_fwd(self.c2, b, proof[r.proof_b])
        rotated = _rot(self.rot, inner, _ramt(self.ramt, r.index))
        return _c_fwd(self.c3, left, rotated) & 0xFF

    def solve(self, payload: bytes, ccvm) -> bytes:
        proof = bytearray(16)
        for r in ccvm.records:
            a = payload[r.payload_a] if r.payload_a < len(payload) else 0
            b = payload[r.payload_b] if r.payload_b < len(payload) else 0
            target = ccvm.digest[r.digest_off]
            x = 0                                     # free proof byte (raw)
            left = _c_fwd(self.c1, a, x)
            rotated = _c_inv_second(self.c3, target, left)   # C3(left,rotated)=target
            inner = _rot_inv(self.rot, rotated, _ramt(self.ramt, r.index))
            y = _c_inv_second(self.c2, inner, b)              # C2(b,y)=inner
            proof[r.proof_a] = x & 0xFF
            proof[r.proof_b] = y & 0xFF
        out = bytes(proof)
        if not all(self.lhs(payload, out, r) == ccvm.digest[r.digest_off] for r in ccvm.records):
            raise ValueError("non-verifying solve")   # all ops invertible -> never happens
        return out


def alu_order() -> list:
    """ALU hypotheses, priority-ordered + deduped. Pinned first."""
    combos = []
    seen = set()

    def add(c1, c2, c3, rot, ramt):
        a = ALU(c1, c2, c3, rot, ramt)
        if a.label not in seen:
            seen.add(a.label); combos.append(a)

    # 1) pinned + the 5 known ALU_VARIANTS
    add("xor", "add", "add", "rol", "std")   # pinned
    add("xor", "add", "add", "ror", "std")
    add("add", "add", "add", "rol", "std")
    add("xor", "xor", "add", "rol", "std")
    add("add", "xor", "add", "rol", "std")
    # 2) full C1xC2xROT with C3=add, std rot amount
    for c1 in ("xor", "add", "sub"):
        for c2 in ("xor", "add", "sub"):
            for rot in ("rol", "ror"):
                add(c1, c2, "add", rot, "std")
    # 3) same with C3=xor
    for c1 in ("xor", "add", "sub"):
        for c2 in ("xor", "add", "sub"):
            for rot in ("rol", "ror"):
                add(c1, c2, "xor", rot, "std")
    # 4) rotate-amount alternatives on the pinned shape
    add("xor", "add", "add", "rol", "i")
    add("xor", "add", "add", "rol", "zero")
    add("xor", "add", "add", "ror", "i")
    return combos


# ---------------------------------------------------------------------------
# TOKEN STRUCTURES. each: embed(object|string) x envelope(outer_obj|bare) x
# ap_has_proof x serializer. `payload` fed to CCVM == ser(AP_object) in all cases;
# string-embed removes the server-side re-serialization ambiguity.
# ---------------------------------------------------------------------------
STRUCTS = [
    # name,           embed,    envelope,    ap_has_proof, ser
    ("S2_str_ins",    "string", "outer_obj", True,  "ins"),   # HIGH PRIORITY (hint)
    ("S1_obj_ins",    "object", "outer_obj", True,  "ins"),   # current builder (403'd)
    ("S2_str_sort",   "string", "outer_obj", True,  "sort"),
    ("S1_obj_spc",    "object", "outer_obj", True,  "spc"),   # server serializes w/ spaces
    ("S5b_str_np",    "string", "outer_obj", False, "ins"),   # AP has NO proof field
    ("S5a_obj_np",    "object", "outer_obj", False, "ins"),
    ("S4_str_bare",   "string", "bare",      True,  "ins"),   # token = b64u(AP string)
    ("S3_obj_bare",   "object", "bare",      True,  "ins"),   # token = b64u(AP object)
    ("S2_str_spc",    "string", "outer_obj", True,  "spc"),
    ("S5b_str_sort",  "string", "outer_obj", False, "sort"),
]
STRUCT_BY_NAME = {s[0]: s for s in STRUCTS}


def build_candidate(info: OrderedDict, ccvm, struct_name: str, alu: ALU, enc: str) -> dict:
    _, embed, envelope, ap_has_proof, ser = STRUCT_BY_NAME[struct_name]
    encfn = ENCODINGS[enc]
    team, st = str(info["team"]), int(info["server_time"])
    nonce_raw = hashlib.sha256(f"{team}:{st}".encode()).digest()[:16]
    nonce_enc = encfn(nonce_raw)

    def make_ap(proof_str: str) -> OrderedDict:
        ap = OrderedDict(info)
        ap["nonce"] = nonce_enc
        if ap_has_proof:
            ap["proof"] = proof_str
        return ap

    # payload bytes the CCVM reads == ser(AP). proof lives past offset 46 so a stub
    # gives the same read bytes; solve, then rebuild with the real encoded proof.
    stub_bytes = ser_bytes(make_ap(""), ser)
    proof_raw = alu.solve(stub_bytes, ccvm)
    proof_enc = encfn(proof_raw)
    ap = make_ap(proof_enc)
    payload_bytes = ser_bytes(ap, ser)                       # exact bytes server feeds
    offline_ok = all(alu.lhs(payload_bytes, proof_raw, r) == ccvm.digest[r.digest_off]
                     for r in ccvm.records)

    ap_str = ser_bytes(ap, ser).decode("utf-8")
    embedded = ap_str if embed == "string" else ap
    if envelope == "outer_obj":
        outer = OrderedDict([("admin_payload", embedded), ("proof", proof_enc)])
        token_bytes = json.dumps(outer, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    else:  # bare: token IS the (stringified/objectified) admin_payload
        token_bytes = ap_str.encode("utf-8") if embed == "string" else \
            json.dumps(embedded, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    token = b64u_token(token_bytes)
    return {
        "struct": struct_name, "alu": alu.label, "enc": enc,
        "nonce": nonce_enc, "nonce_hex": nonce_raw.hex(),
        "proof": proof_enc, "proof_hex": proof_raw.hex(),
        "admin_payload_bytes": ap_str, "offline_ok": offline_ok,
        "token": token, "authorization": "Bearer " + token,
        "_proof_raw": proof_raw, "_payload_bytes": payload_bytes,
    }


def candidate_plan(max_candidates: int) -> list:
    """Priority-ordered (struct, alu, enc) triples, deduped, phased to cover BOTH
    suspects within one instance's lifetime."""
    alus = alu_order()
    struct_names = [s[0] for s in STRUCTS]
    top_structs = ["S2_str_ins", "S1_obj_ins", "S2_str_sort"]
    plan, seen = [], set()

    def add(sn, alu, enc):
        key = (sn, alu.label, enc)
        if key not in seen:
            seen.add(key); plan.append((sn, alu, enc))

    pinned = alus[0]
    # Phase 1 -- STRUCTURE hunt: every structure x every encoding, primary ALU.
    for sn in struct_names:
        for enc in ENC_ORDER:
            add(sn, pinned, enc)
    # Phase 2 -- ALU hunt under the top structures: full ALU x every encoding.
    for sn in top_structs:
        for alu in alus:
            for enc in ENC_ORDER:
                add(sn, alu, enc)
    # Phase 3 -- broaden: remaining structures x wider ALU x every encoding.
    for sn in struct_names:
        for alu in alus:
            for enc in ENC_ORDER:
                add(sn, alu, enc)
    return plan[:max_candidates]


def _get(base_url, path, headers=None, timeout=10):
    req = urllib.request.Request(base_url.rstrip("/") + path,
                                 headers=headers or {"User-Agent": "probe/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, dict(r.headers.items()), r.read(1_000_000)
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers.items()), e.read(1_000_000)
    except Exception as e:
        return None, {}, f"{type(e).__name__}: {e}".encode()


def main() -> int:
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser()
    ap.add_argument("--base-url", required=True)
    ap.add_argument("--max-candidates", type=int, default=500)
    ap.add_argument("--sleep", type=float, default=0.05)
    ap.add_argument("--out", type=Path, default=here / "probe_results.json")
    args = ap.parse_args()

    st, _, body = _get(args.base_url, "/api/info")
    assert st == 200, f"/api/info -> {st}"
    info = json.loads(body, object_pairs_hook=OrderedDict)
    st, _, wasm = _get(args.base_url, COMPONENT_PATH)
    assert st == 200 and wasm[:4] == b"\x00asm", f"component fetch failed ({st})"
    ccvm = parse_ccvm(wasm)

    plan = candidate_plan(args.max_candidates)
    print(f"[i] team={info['team']} server_time={info['server_time']} "
          f"digest={ccvm.digest[:8].hex()}.. | sending {len(plan)} candidates")

    status_ctr = Counter()
    rows, interesting, flag, winner = [], [], "", None
    for idx, (sn, alu, enc) in enumerate(plan):
        try:
            cand = build_candidate(info, ccvm, sn, alu, enc)
        except Exception as e:
            rows.append({"i": idx, "struct": sn, "alu": alu.label, "enc": enc, "err": str(e)})
            status_ctr["build_err"] += 1
            continue
        s2, hd, bd = _get(args.base_url, "/admin/flag",
                          headers={"Authorization": cand["authorization"], "User-Agent": "probe/1.0"})
        text = bd.decode("utf-8", "replace") if isinstance(bd, bytes) else str(bd)
        found = [f for f in FLAG_RE.findall(text + " " + " ".join(hd.values())) if DECOY not in f]
        status_ctr[s2] += 1
        row = {"i": idx, "struct": sn, "alu": alu.label, "enc": enc,
               "status": s2, "offline_ok": cand["offline_ok"],
               "flags": found, "body": text[:160]}
        rows.append(row)
        if s2 != 403 or found:
            interesting.append(row)
            print(f"[!] NON-403/flag @ #{idx}: struct={sn} alu={alu.label} enc={enc} "
                  f"status={s2} flags={found}\n    body={text[:200]}")
            if found:
                flag = found[0]
            winner = {k: v for k, v in cand.items() if not k.startswith("_")}
            winner["status"] = s2
            break
        time.sleep(args.sleep)

    summary = {
        "flag": flag,
        "status_counter": dict(status_ctr),
        "sent": len([r for r in rows if "status" in r]),
        "winner": winner,
        "interesting": interesting,
    }
    args.out.write_text(json.dumps({**summary, "all_rows": rows}, indent=2, default=str))
    print("\n=== SUMMARY ===")
    print(json.dumps(summary, indent=2, default=str))
    print(f"[i] full log -> {args.out}")
    return 0 if flag else 1


if __name__ == "__main__":
    raise SystemExit(main())
