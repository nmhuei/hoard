#!/usr/bin/env python3
"""
CCVM (Confused Component VM) — recovered opcode semantics + proof solver.

Reverse-engineered statically from the leaked `auth_component.wasm` (a core-WASM
MVP module whose exported `verify(i32,i32,i32,i32)` is a `return 0` stub). The
real verifier is the embedded `CCVM1@` data blob.

BLOB LAYOUT (recovered)
-----------------------
  b"CCVM1"            magic (5 bytes)
  digest_len : u8     = 0x40 = 64          (the '@' after "CCVM1" IS this length)
  flags      : u8     = 0x00
  code_len   : u16le  = 225
  digest     : digest_len bytes            (64-byte per-instance secret table)
  code       : code_len bytes              (bytecode, terminated by 0xFF)

VM ARCHITECTURE (recovered)
---------------------------
  Register machine, 4 general regs r0..r3, byte lanes (all math mod 256).
  Two input buffers passed to verify(payload, proof):
     payload = canonical serialized admin_payload (JSON text bytes)
     proof   = 16 bytes
  One constant table (`digest`, 64 bytes) baked into the component.

OPCODE TABLE (operands are single bytes; widths fixed)
------------------------------------------------------
  02 rd, off     rd = payload[off]            (load payload byte)
  03 rd, off     rd = proof[off]              (load proof byte)
  04 ra, rb      ra = ra XOR rb               (accumulate into ra)
  05 rd, rs      rd = (rd + rs) & 0xff        (add)
  06 rd, imm     rd = rol8(rd, imm)           (rotate-left within a byte)
  0A rd, ra, rb  rd = (ra + rb) & 0xff        (add, 3 operands)
  08 off, rr     assert rr == digest[off]     (compare-against-digest; rr=0 always)
  FF             halt

BYTECODE = 8 fixed records, one comparison each. Record i (i=0..7) is:
  02 r0, PA_i   ; r0 = payload[PA_i]
  03 r1, 2*i    ; r1 = proof[2*i]
  04 r0, r1     ; r0 = payload[PA_i] ^ proof[2*i]
  02 r2, PA_i+4 ; r2 = payload[PA_i+4]
  03 r3, 2*i+1  ; r3 = proof[2*i+1]
  05 r2, r3     ; r2 = (payload[PA_i+4] + proof[2*i+1]) & 0xff
  06 r2, 7+i    ; r2 = rol8(r2, 7+i)
  0A r0, r0, r2 ; r0 = (r0 + r2) & 0xff
  08 4*i, r0    ; assert r0 == digest[4*i]

  PA = [0, 7, 14, 21, 28, 35, 42, 1]   (payload_a offsets per record)

So the whole check is 8 independent byte equations:

    ((payload[PA_i] ^ proof[2i]) + rol8((payload[PA_i+4] + proof[2i+1]) & 0xff, 7+i)) & 0xff
        == digest[4*i]                              for i = 0..7

Only payload bytes {0,1,4,5,7,11,14,18,21,25,28,32,35,39,42,46} (all < 47) and
proof bytes 0..15 are read; digest bytes 0,4,8,...,28 are the targets.

Because each equation has TWO free proof unknowns (proof[2i], proof[2i+1]) and one
constraint, the system is under-determined -> ANY (payload, digest) admits many
valid 16-byte proofs. verify() only needs ONE, so this is trivially forgeable once
the leaked component reveals `digest`. That is the "confused component" bug.

CONFIDENCE
----------
Blob layout, record structure, operand encoding, offset schedule, control flow,
and the I/O byte mapping are RECOVERED and cross-confirmed three independent ways
(this hand-parse, codex-12 a12_ccvm_operand_infer, gpt-02). The four ALU
PRIMITIVES (op04=XOR, op05=ADD, op06=ROL, op0A=ADD) are the best-supported
hypothesis but live in the server-side interpreter, so they are the one residual
that can only be *confirmed* by a live /admin/flag pass. If the live vault rejects,
the fallback is a bounded sweep over the small ALU-primitive set (and nonce
derivations) — see ALU_VARIANTS below.
"""
from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Callable, Optional

B64URL_ALPHABET = b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"


def rol8(x: int, n: int) -> int:
    n &= 7
    return ((x << n) | (x >> (8 - n))) & 0xFF


def ror8(x: int, n: int) -> int:
    n &= 7
    return ((x >> n) | (x << (8 - n))) & 0xFF


@dataclass(frozen=True)
class Record:
    index: int
    payload_a: int   # PA_i
    proof_a: int     # 2*i
    payload_b: int   # PA_i + 4
    proof_b: int     # 2*i + 1
    imm: int         # 7 + i
    digest_off: int  # 4*i


@dataclass(frozen=True)
class CCVM:
    digest: bytes
    records: tuple[Record, ...]


def parse_ccvm(wasm: bytes) -> CCVM:
    """Extract + disassemble the CCVM1@ blob from the raw wasm bytes."""
    off = wasm.index(b"CCVM1")
    blob = wasm[off:]
    if blob[:5] != b"CCVM1":
        raise ValueError("bad magic")
    digest_len = blob[5]
    flags = blob[6]
    code_len = int.from_bytes(blob[7:9], "little")
    if digest_len != 64 or flags != 0:
        raise ValueError(f"unexpected header digest_len={digest_len} flags={flags}")
    digest = blob[9:9 + digest_len]
    code = blob[9 + digest_len:9 + digest_len + code_len]

    # widths: 02/03/04/05/06/08 -> 2 operand bytes ; 0A -> 3 operand bytes
    widths = {0x02: 2, 0x03: 2, 0x04: 2, 0x05: 2, 0x06: 2, 0x08: 2, 0x0A: 3}
    records: list[Record] = []
    pc = 0
    while pc < len(code) and code[pc] != 0xFF:
        ins: list[tuple[int, list[int]]] = []
        while pc < len(code) and code[pc] != 0xFF:
            op = code[pc]
            pc += 1
            w = widths[op]
            args = list(code[pc:pc + w])
            pc += w
            ins.append((op, args))
            if op == 0x08:
                break
        # validate the fixed record shape
        ops = [op for op, _ in ins]
        if ops != [0x02, 0x03, 0x04, 0x02, 0x03, 0x05, 0x06, 0x0A, 0x08]:
            raise ValueError(f"unexpected record shape at record {len(records)}: {ops}")
        records.append(Record(
            index=len(records),
            payload_a=ins[0][1][1],
            proof_a=ins[1][1][1],
            payload_b=ins[3][1][1],
            proof_b=ins[4][1][1],
            imm=ins[6][1][1],
            digest_off=ins[8][1][0],
        ))
    if len(records) != 8:
        raise ValueError(f"expected 8 records, got {len(records)}")
    return CCVM(digest=digest, records=tuple(records))


# ---------------------------------------------------------------------------
# ALU semantics. Default = the best-supported hypothesis. Each variant is a
# (combine_left, combine_right, rotate) triple so a live fallback can sweep.
# ---------------------------------------------------------------------------

def _lhs_factory(f_left: Callable[[int, int], int],
                 f_right: Callable[[int, int], int],
                 f_rot: Callable[[int, int], int]) -> Callable[[bytes, bytes, Record], int]:
    def lhs(payload: bytes, proof: bytes, r: Record) -> int:
        pa = payload[r.payload_a] if r.payload_a < len(payload) else 0
        pb = payload[r.payload_b] if r.payload_b < len(payload) else 0
        left = f_left(pa, proof[r.proof_a]) & 0xFF
        right = f_rot(f_right(pb, proof[r.proof_b]) & 0xFF, r.imm)
        return (left + right) & 0xFF
    return lhs


_XOR = lambda a, b: a ^ b
_ADD = lambda a, b: (a + b) & 0xFF

# label -> (f_left, f_right, f_rot)
ALU_VARIANTS: dict[str, tuple] = {
    "xor_add_rol": (_XOR, _ADD, rol8),   # DEFAULT (gpt-01/gpt-02 relation)
    "xor_add_ror": (_XOR, _ADD, ror8),
    "add_add_rol": (_ADD, _ADD, rol8),
    "xor_xor_rol": (_XOR, _XOR, rol8),
    "add_xor_rol": (_ADD, _XOR, rol8),
}

ccvm_lhs = _lhs_factory(_XOR, _ADD, rol8)  # default


def verify(payload: bytes, proof: bytes, ccvm: CCVM,
           lhs: Callable[[bytes, bytes, Record], int] = ccvm_lhs) -> bool:
    if len(proof) != 16:
        return False
    return all(lhs(payload, proof, r) == ccvm.digest[r.digest_off] for r in ccvm.records)


def solve_proof(payload: bytes, ccvm: CCVM,
                variant: str = "xor_add_rol",
                alphabet: Optional[bytes] = None) -> bytes:
    """Solve the 8 independent byte equations for a 16-byte proof.

    payload : the *canonical serialized admin_payload* bytes (only [0..46] read).
    variant : which ALU-primitive hypothesis to use.
    alphabet: DEFAULT None => produce 16 RAW proof bytes (full 0..255 range). This
              is the TRUE representation: the server base64/hex-DECODES the JSON
              `proof` string back to 16 raw bytes before feeding the CCVM, so the
              proof bytes are unconstrained and every record is always solvable.
              (Legacy: pass an alphabet to constrain bytes to printable chars —
              WRONG for this challenge; a 16-printable-char proof decodes to only
              12 bytes -> len!=16 -> verify() fails. Kept only for experiments.)

    Returns 16 proof bytes. Raises if no solution exists for a record.
    """
    f_left, f_right, f_rot = ALU_VARIANTS[variant]
    # invert f_rot
    inv_rot = ror8 if f_rot is rol8 else rol8
    proof = bytearray(16)
    space = list(alphabet) if alphabet is not None else list(range(256))
    for r in ccvm.records:
        pa = payload[r.payload_a] if r.payload_a < len(payload) else 0
        pb = payload[r.payload_b] if r.payload_b < len(payload) else 0
        target = ccvm.digest[r.digest_off]
        found = None
        for qa in space:
            left = f_left(pa, qa) & 0xFF
            # need left + f_rot(f_right(pb, qb), imm) == target (mod 256)
            want_rot = (target - left) & 0xFF
            want_inner = inv_rot(want_rot, r.imm)          # f_right(pb, qb) == want_inner
            # invert f_right for qb
            if f_right is _ADD:
                qb = (want_inner - pb) & 0xFF
            else:  # xor
                qb = (want_inner ^ pb) & 0xFF
            if alphabet is None or qb in space:
                found = (qa, qb)
                break
        if found is None:
            raise ValueError(f"no proof pair for record {r.index} (variant {variant}, alphabet-constrained={alphabet is not None})")
        proof[r.proof_a] = found[0]
        proof[r.proof_b] = found[1]
    out = bytes(proof)
    f_lhs = _lhs_factory(f_left, f_right, f_rot)
    assert verify(payload, out, ccvm, f_lhs), "solver produced non-verifying proof"
    return out


if __name__ == "__main__":
    import sys
    wasm = open(sys.argv[1], "rb").read() if len(sys.argv) > 1 else \
        open("auth_component.wasm", "rb").read()
    ccvm = parse_ccvm(wasm)
    print("digest:", ccvm.digest.hex())
    for r in ccvm.records:
        print(f"  rec{r.index}: payload[{r.payload_a}]^proof[{r.proof_a}] + "
              f"rol8(payload[{r.payload_b}]+proof[{r.proof_b}], {r.imm}) == digest[{r.digest_off}]"
              f" (={ccvm.digest[r.digest_off]:#04x})")
    # self-test on a dummy payload
    payload = b'{"auth_engine":"wit-component/v2","component":{"x"}}' + b"\x00" * 64
    proof = solve_proof(payload, ccvm)
    print("solved proof:", proof, "verify:", verify(payload, proof, ccvm))
