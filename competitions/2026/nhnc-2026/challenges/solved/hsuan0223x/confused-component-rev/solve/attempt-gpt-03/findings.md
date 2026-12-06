---
model: opus-4.8-1m
approach: pinned CCVM relation by full bytecode disassembly + fixed proof to 16 RAW bytes encoded into JSON
outcome: working
phase: exploit
---

## Notes (attempt-gpt-03 fix)

- **wasm is a stub**: exported `verify` = `return 0` (`0a0601040041000b`). CCVM
  interpreter is SERVER-side => no offline wasm oracle; pure-Python reimpl is the
  only (and safe) path. Only the 64-byte digest differs per instance (code
  byte-identical), so relation + format are fully pinned offline.
- **Relation (pinned by full disassembly of all 8 records, not guessed):**
  `((payload[PA_i] ^ proof[2i]) + rol8((payload[PA_i+4] + proof[2i+1]) & 0xff, (7+i)&7)) & 0xff == digest[4i]`,
  PA=[0,7,14,21,28,35,42,1]. payload offsets read are all <47 => inside the constant
  prefix `{"auth_engine":"wit-component/v2","component":{`; nonce/team/time never
  enter the CCVM. ALU op identities (04=XOR,05/0A=ADD,06=ROL) are the one
  server-interpreter residual; `xor_add_rol` pinned default, variants swept as fallback.
- **PROOF FORMAT = 16 RAW bytes, base64/hex-ENCODED into JSON (the bug fix).**
  Evidence: a 16-char base64url string decodes to only **12** bytes => server's
  `len(proof)!=16` => `verify` false => the 403s. raw-latin1 is illegal in JSON
  (control bytes). So: solve 16 RAW bytes over full 0..255 (every record always
  solvable, no alphabet constraint), then encode. Nonce is the same shape
  (`sha256(f"{team}:{server_time}").digest()[:16]`, 16 raw bytes) encoded identically.
  `ENCODINGS`={b64std,b64u,b64u_pad,hex}; live sweep pairs nonce+proof under one codec.
  Embedding: `AP={info...,"nonce":ENC,"proof":ENC}`, `token=b64url({"admin_payload":AP,"proof":ENC})`.
- **Self-verify (offline, against captured live digest):** simulated the full server
  pipeline (b64url-decode token -> serialize AP -> decode proof -> CCVM verify) on
  `live_capture/component_34871.wasm`+`api_info_34871.json`: **SERVER_VERIFY=True for
  all 4 encodings** (each decodes to 16 bytes). e.g. b64std proof
  `AIcA+gCEACAApQDfAJ0AMg==` (hex `008700fa0084002000a500df009d0032`).
- **Exact live command:** `python3 build_token.py --base-url http://chal3.teagod.tech:<PORT> --max-candidates 20`
  (4 encodings x 5 variants, primary b64std/xor_add_rol first). Do NOT run without operator.

## Summary

Statically reversed the embedded `CCVM1@` interpreter (the leaked
`auth_component.wasm` exports `verify(i32,i32,i32,i32)` as a `return 0` stub; the
real verifier is the data blob). Recovered the full VM: header layout, register
model, opcode table, operand encoding, dispatch loop, the constant digest table,
and the exact payload->proof transform. Implemented a clean self-verifying solver
(`ccvm_proof.py`) and full token builder (`build_token.py`). Offline self-checks
pass; the live flag needs the live instance (its per-instance digest + vault).

## CCVM1@ blob layout

`b"CCVM1"` magic (5) | `digest_len:u8 = 0x40 = 64` (the `@`) | `flags:u8 = 0` |
`code_len:u16le = 225` | `digest[64]` (per-instance secret) | `code[225]` (ends 0xFF).

## VM architecture

Byte-lane register machine, regs r0..r3 (all math mod 256). Two input buffers to
`verify(payload, proof)`: `payload` = canonical serialized admin_payload (JSON
text bytes), `proof` = 16 bytes. One baked constant table `digest` (64 bytes).

## Opcode table (operands are single bytes; fixed widths)

    02 rd,off      rd = payload[off]           (load payload byte)
    03 rd,off      rd = proof[off]             (load proof byte)
    04 ra,rb       ra = ra XOR rb
    05 rd,rs       rd = (rd + rs) & 0xff
    06 rd,imm      rd = rol8(rd, imm)
    0A rd,ra,rb    rd = (ra + rb) & 0xff
    08 off,rr      assert rr == digest[off]    (compare; rr operand = 0 always)
    FF             halt

Bytecode = 8 fixed records (one comparison each). Record i (i=0..7):
    r0=payload[PA_i]; r1=proof[2i]; r0 = r0 ^ r1;
    r2=payload[PA_i+4]; r3=proof[2i+1]; r2=(r2+r3)&0xff; r2=rol8(r2,7+i);
    r0=(r0+r2)&0xff; assert r0 == digest[4i]
with PA = [0,7,14,21,28,35,42,1].

## The exact proof transform (payload -> proof)

Eight independent byte equations:

    ((payload[PA_i] ^ proof[2i]) + rol8((payload[PA_i+4] + proof[2i+1]) & 0xff, 7+i)) & 0xff
        == digest[4*i]                                        for i = 0..7

Read set: payload offsets {0,1,4,5,7,11,14,18,21,25,28,32,35,39,42,46} (all < 47);
proof bytes 0..15; digest targets 0,4,8,...,28 (only 8 of the 64 digest bytes used).

Each equation has TWO free proof unknowns and ONE constraint => the system is
under-determined: for any (payload, digest) there are many valid 16-byte proofs.
`verify()` needs only ONE, so once the leaked component reveals `digest` the proof
is trivially forgeable (the "confused component" bug). We solve by picking each
proof[2i] from the base64url alphabet and inverting the equation for proof[2i+1]
(also constrained to base64url), yielding a printable 16-char proof usable
directly as the JSON `proof` string.

Crucial structural fact: the 16 payload bytes the VM reads (offsets 0..46) all lie
in the CONSTANT prefix `{"auth_engine":"wit-component/v2","component":{` — identical
across instances. So the proof depends ONLY on that constant prefix and the
per-instance digest; team/server_time/nonce (bytes >= 187) do not enter the CCVM
at all. No fixed point despite admin_payload carrying its own `proof` field. The
nonce/freshness/identity fields are validated by the SERVER separately, not by the VM.

## Deterministic nonce derivation

Hint: nonce = deterministic(team_id, server_time from /api/info). Primary
hypothesis (implemented as default): `sha256(f"{team}:{server_time}").hexdigest()[:16]`.
`build_token.nonce_candidates()` enumerates the bounded fallback set
(sha256/md5, several separators/orders, hex/base64url, [:16]/[:32]/full) for the
live sweep, primary first. This is the one field with no offline oracle.

## Token assembly

    admin_payload = {<verbatim /api/info fields>, "nonce": NONCE, "proof": PROOF}   # insertion order
    inner/outer serialization: json.dumps(..., separators=(",",":"))
    token = base64url( {"admin_payload": admin_payload, "proof": PROOF} )   # '=' stripped
    GET /admin/flag  with  Authorization: Bearer <token>

/api/info observed (compact, keys already sorted):
    {"auth_engine":"wit-component/v2","component":{"default_name":"auth","loader":"enabled"},
     "preview_handlers":["static"],"server_time":<int>,"team":"<32hex>"}

## Consistency with prior evidence

The recovered relation matches THREE independent derivations: this from-scratch
hand-parse, codex-12 `a12_ccvm_operand_infer` (top-scored format identical:
op02/op03 = dest,index; op05_dest=0; op06_reg=0; op08_reg=1; op0a_dest=0; same
offset schedule and digest offsets 0,4,..,28), and gpt-02's parser. All agree on
layout, records, offsets and the xor/add/rol/add ALU. gpt-01's offline-verified
sample proof `-tXwAoBkCwHeV4bl` (16 base64url chars) is consistent with a 16-char
printable proof. gpt-02 "could not self-verify" ONLY because the bundle has no live
vault — its offline CCVM self-check does pass; the model is not wrong.

## Residual live-only unknowns (bounded)

Everything except three items is pinned offline:
1. ALU primitive identity (op04=XOR, op05=ADD, op06=ROL, op0A=ADD). These live in
   the server-side interpreter; best-supported but only *confirmable* live. Fallback:
   `ALU_VARIANTS` (5 shapes) swept in `build_token.py --base-url`.
2. Nonce derivation exact form (see nonce_candidates sweep).
3. Whether the server re-serializes admin_payload / exact key order. Default =
   verbatim /api/info order + nonce + proof; the solver only depends on the constant
   prefix so mild key-order changes past byte 46 are harmless.

The solver STRUCTURE is invertible for any of these choices, so the live step is a
small bounded sweep (nonce derivations x ALU variants), primary-first, not a search.

## Files

- `ccvm_proof.py`   — blob parser/disassembler + `solve_proof()` + `verify()` (self-testing).
- `build_token.py`  — `build_token(api_info, team, wasm)` + `nonce_candidates()` +
  offline self-verify + `--base-url` live mode (fetch /api/info + leaked component,
  sweep candidates against GET /admin/flag, extract NHNC{...}).
- `auth_component.wasm`, `api_info_sample.json` — bundled test inputs.

## How the live session finishes it

`python3 build_token.py --base-url http://chal3.teagod.tech:<port>` on a fresh
instance: fetches /api/info + the leaked component, re-parses the (per-instance)
digest, builds primary-first candidates, hits GET /admin/flag, captures NHNC{...};
then nonce-verify via verify_flag.
