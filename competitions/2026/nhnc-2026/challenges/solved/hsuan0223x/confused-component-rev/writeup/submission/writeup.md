# Confused Component - Rev — Submission

**Flag:** `NHNC{t1ny_vm_b1g_tru5t_<instance-team-id>}` (per-instance; captured `NHNC{t1ny_vm_b1g_tru5t_72d275fc31064d8f9644e9275df33912}`)

**TL;DR:** `/admin/flag` needs a Bearer token whose "proof" is validated by an auth component — but that component (a `CCVM1` bytecode VM **and its 64-byte constants**) is leaked at `/assets/manual.css;name=auth;handler=component`, so the proof is forgeable ("confused component"). Parse the blob (`magic|u16 constants_len=64|u16 bytecode_len=225|constants|bytecode`), run the VM (8 TEA-mix rounds, proof = `memory[:32]`) over `input_material = sha256(canonical) + nonce + sha256(nonce+canonical+constants[:16])` where `nonce=sha256(team:server_time)[:16]` and `canonical=sortedcompact({uid:"admin",team,exp:server_time+900,nonce})`; build `token=b64u(canonical({...,proof}))`; `GET /admin/flag` with `Authorization: Bearer <token>`. Scripts: `solve/capture_flag.py` + `solve/ccvm1.py`.
