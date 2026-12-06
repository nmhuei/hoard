---
model: claude-opus-4-8
approach: Implement CCVM1 ISA + token protocol verbatim from FINAL_HINT_SPEC.md; offline self-verify vs captured :34871 wasm+api_info
outcome: working
---

## Notes

### Blob parse (component_34871.wasm)
- `CCVM1` magic at wasm offset **262**. Header: `constants_len=64`, `bytecode_len=225`.
- Blob spans offsets 262..560 (9-byte header + 64 + 225 = 298) and ends **exactly** at wasm EOF (560 bytes). Clean.

### Decoded bytecode (all 225 bytes, ends 0xff)
73 instructions, straight-line (no `0x0b` branch present; 8 identical rounds). Decoder consumes exactly 225 bytes; final byte is `HALT (0xff)` at ip 224.

Each round k (0..7): a = input[oa:+4] ^ const[2k]; b = rol32(input[ob:+4] + const[2k+1], amt_k); mem[4k:+4] = (a ^ rol32(b,9)) + 0x9e3779b9.
Round input offsets / rol amounts:
  r0 in[0],in[4]  rol7  -> mem[0]
  r1 in[7],in[11] rol8  -> mem[4]
  r2 in[14],in[18] rol9  -> mem[8]
  r3 in[21],in[25] rol10 -> mem[12]
  r4 in[28],in[32] rol11 -> mem[16]
  r5 in[35],in[39] rol12 -> mem[20]
  r6 in[42],in[46] rol13 -> mem[24]
  r7 in[1],in[5]  rol14 -> mem[28]
Max input offset read = 49 (< 80-byte input_material). Result = 8 x u32le = 32-byte proof.

### Offline self-verify (captured :34871, no network) — PASS
- find_ccvm1_blob -> constants 64B, bytecode 225B, ends 0xff.
- team=1622f2506e7d40869bfef54849f19a5f server_time=1783258170 exp=1783259070
- proof = 32 bytes -> b64u _tnfbNxTrWT1cDJl14PNMjyJbAGOdZ_WZjRrz5l9EkM
- token = 215 chars, decodes to canonical JSON keys [exp,nonce,proof,team,uid].
- End-to-end, no error. (Live flag not confirmable: :34871 dead.)

### Files
- ccvm1.py — run_ccvm1(bytecode, constants, input_material)->32B, find_ccvm1_blob, disassemble.
- capture_flag.py — stdlib-only (urllib). Tries /assets/manual.css;name=auth;handler=component first then fallbacks; requires CCVM1 magic in body; ignores p4th_1s_n0t_4lw4ys decoy.

### Exact live command (operator runs)
python3 capture_flag.py --base-url http://HOST:PORT
