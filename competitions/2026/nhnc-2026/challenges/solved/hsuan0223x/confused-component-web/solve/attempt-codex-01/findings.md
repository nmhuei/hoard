---
model: gpt-5.5
approach: Web route recon for previewer/loader path confusion
outcome: flag
phase: done
confidence: high
---

## Notes

Session launched against `attempt-codex-01`.
- 2026-07-04: INBOX checked; no steering present.
- Lane 1: inspect the live challenge routes for preview/component loader behavior, focusing on paths treated as data by one layer and as component/resource specifiers by another.
- Base `http://chal3.teagod.tech:9000/` is a challenge instancer page. Empty/dummy `/create` posts return `Invalid Token`.
- Comp README says NHNC `.token` is available to agents for automation; use it only inline, never write the token into attempt artifacts.
- Spawned instance: `http://chal3.teagod.tech:34116`.
- `/api/info` reports `auth_engine=wit-component/v2`, default component name `auth`, loader enabled.
- Confirmed semicolon/path confusion: direct `GET /assets/manual.css;name=auth;handler=component` returns `application/wasm` (560 bytes), not CSS. Artifact saved as `direct_semicolon/12.body`.
- The leaked WASM exports `memory` and `verify`; the function body is a stub returning `0`, but data segment contains `CCVM1@` plus `export=verify(payload, proof) -> bool`.
- Direct loader-name probes show only component `auth` exists; names like `flag`, `admin`, `login`, traversal strings, and `vault` return `handler not found`.
- `/login` with non-empty `payload`/`proof` still returns `401 login temporarily unavailable`; an empty `/login?payload=&proof=` request hung the old single-threaded instance, so switched to fresh instance `http://chal3.teagod.tech:34148`.
- Preview handler does not execute `verify(payload, proof)`; it only echoes `requested`, `normalized`, and `handler`.
- Source-route and static traversal probes did not expose server source or `/flag`.
- Current active instance used for latest probes: `http://chal3.teagod.tech:34176`; saved current component as `current_instance/auth.wasm`.
- Important correction: the `CCVM1@` digest changes per spawned instance, but the 225-byte bytecode after the digest stays fixed. Use the current instance's component when continuing.
- Plausible CCVM parse, not solved yet: header is `CCVM1@`, flags byte, little-endian bytecode length `0xe1`, then 64-byte instance digest, then 225-byte program. The program splits into 8 repeated 28-byte records plus `ff`. A coherent instruction arity parse is `02 dst payload_offset; 03 dst proof_offset; 04 a b; 02 dst payload_offset; 03 dst proof_offset; 05 a b; 06 a imm; 0a a; 00 a; 08 out_offset reg`.
- That parse references proof byte pairs `0/1`, `2/3`, ... `14/15`, payload offsets `(0,4)`, `(7,11)`, `(14,18)`, `(21,25)`, `(28,32)`, `(35,39)`, `(42,46)`, `(1,5)`, and output offsets `0,4,...,28`.
- Direct component URL with extra `payload`/`proof` parameters still returns raw WASM when inputs are length-valid; it does not visibly execute the verifier. Earlier hangs were bad malformed probes or old-instance behavior.
- Resume 2026-07-04: INBOX checked again; no steering present.
- New instance management note: the instancer has a normal `/destroy` form. `destroy_instance.sh` successfully destroyed wedged instance `34176`; recreated fresh instance `http://chal3.teagod.tech:34199`.
- Tested digest/team masking (`test_digest_team_masks.py`, `test_public_value_hashes.py`, `test_digest_halves.py`): no `NHNC{` or printable candidate from common hashes of `team`, `server_time`, URL/port, digest halves, or simple XOR/add/sub relationships.
- Tested simple CCVM semantic models (`solve_ccvm_semantics.py`, `solve_ccvm_word_packing.py`, `solve_ccvm_16bit_model.py`): no candidate matched the current digest under those byte/word packing hypotheses.
- Important service-layer correction: `/assets/manual.css;name=auth;handler=component?...` with `payload`/`proof` in the query string times out for wrong tested inputs instead of returning raw WASM, unlike semicolon `payload`/`proof`. This is probably the actual verifier invocation path. Script: `probe_component_query_invoke.sh`.
- Final exploit: the component-loader response itself includes the flag in response header `X-Web-Flag` when loading the auth component path. Fresh verified request:
  `GET /assets/manual.css;name=auth;handler=component?nonce=<nonce>`.
- `solve.py` reproduced the flag from live instance `http://chal3.teagod.tech:34250`, with nonce `4b7a291a016f0432def6ae48`, `Content-Type: application/wasm`, WASM magic `0061736d`, and flag `NHNC{p4th_1s_n0t_4lw4ys_4_p4th_4c819750d12c4d1382373c6b26b00f62}`.
