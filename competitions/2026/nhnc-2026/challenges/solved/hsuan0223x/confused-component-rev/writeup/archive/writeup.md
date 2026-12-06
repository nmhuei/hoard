# Confused Component - Rev — Writeup (Archive)

- **Competition:** No Hack No CTF 2026 · Category `hsuan0223x` · Reverse / Web-crypto · Tier T3
- **Flag:** `NHNC{t1ny_vm_b1g_tru5t_<instance-team-id>}` — per-instance (suffix = the instance's `team` from `/api/info`). Captured value: `NHNC{t1ny_vm_b1g_tru5t_72d275fc31064d8f9644e9275df33912}`.

## Goal
`GET /admin/flag` requires `Authorization: Bearer <token>`. The token carries an admin payload plus a **proof** that a server-side "auth component" validates. The bug ("confused component"): the proof-generating routine **and its secret constants are leaked** in the WASM component the site serves, so an attacker can run it themselves and forge a valid admin proof. `/login` is a decoy; a per-`team` `/login` flag `NHNC{p4th_1s_n0t_4lw4ys_4_p4th_...}` is also a decoy.

## The leaked component — a tiny bytecode VM (CCVM1)
The component served at `/assets/manual.css;name=auth;handler=component` is a WASM blob embedding a `CCVM1` bytecode program. Blob layout:
```
magic "CCVM1" | u16le constants_len(=64) | u16le bytecode_len(=225) | constants(64B) | bytecode(225B)
```
VM: 8×`uint32` registers, 256-byte memory, 16 little-endian `uint32` **constants**, 32-bit wrapping arithmetic, `HALT` returns `memory[:32]`. Opcodes: `01`=load imm32, `02`=load u32 from input, `03`=load constant, `04`=xor, `05`=add, `06`=rol, `07`=mul, `08`=store mem, `09`=load mem, `0a dst a b`=`(a ^ rol32(b,9)) + 0x9e3779b9` (a TEA/xxTEA-style mix), `0b`=cond-branch, `ff`=halt. The 225 bytes decode to **8 straight-line rounds**, each writing `mem[4k:+4] = (input_a ^ const[2k]) TEA-mixed with rol(input_b + const[2k+1], amt_k)` → the 32-byte proof (8×u32le).

## Token protocol (forge the proof)
```python
team_id     = info["team"];  server_time = int(info["server_time"])          # from GET /api/info
nonce       = sha256(f"{team_id}:{server_time}".encode()).digest()[:16]
b64u        = lambda b: base64.urlsafe_b64encode(b).rstrip(b"=").decode()
canon       = lambda o: json.dumps(o, separators=(",",":"), sort_keys=True).encode()
core        = {"uid":"admin","team":team_id,"exp":server_time+900,"nonce":b64u(nonce)}
canonical   = canon(core)
input_mat   = sha256(canonical).digest() + nonce + sha256(nonce + canonical + constants[:16]).digest()  # 32+16+32
proof       = run_ccvm1(bytecode, constants, input_mat)                        # 32 raw bytes = VM memory[:32]
token       = b64u(canon({**core, "proof": b64u(proof)}))
# GET /admin/flag  with  Authorization: Bearer <token>
```
Because the VM + constants are attacker-visible, we compute the exact proof the server expects → the vault trusts us as admin and returns the flag.

## Why prior attempts got 403 (the reverse-engineering trap)
Blind RE of the WASM mis-modelled the blob and got stuck at a stable `403` for dozens of attempts:
- Mis-parsed the header as `digest_len(0x40)/flags/code_len` and treated the 64-byte constants block as a "digest".
- Assumed a **16-byte** proof from an 8-record equality-comparison model (it's actually the VM's **32-byte** `memory[:32]`), and even solved proofs under an artificial base64url-alphabet constraint.
- Used the `/api/info` fields **verbatim** as the admin payload (the real payload is `{uid:"admin",team,exp,nonce}` with **sorted-keys** canonical JSON).
All three were wrong, so every forged proof failed server validation. The authoritative CCVM1 ISA + protocol spec corrected the header, the 32-byte VM-output proof, and the true payload → the first request on the correct implementation returned **HTTP 200** with the flag.

## Capture
`capture_flag.py --base-url http://HOST:PORT` fetches `/api/info` + the leaked component, parses the `CCVM1` blob, runs the VM to forge the proof, builds the Bearer token, and reads `NHNC{...}` from `GET /admin/flag`. Verified live: HTTP 200, flag suffix equals the instance's `team` id (per-instance dynamic flag). `t1ny_vm_b1g_tru5t` = the author's nod to over-trusting a leaked VM.

## Files
- `solve/ccvm1.py` — the CCVM1 VM + blob parser + disassembler.
- `solve/capture_flag.py` — end-to-end live token forge + flag capture (stdlib only).
