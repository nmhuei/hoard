# pokemon park — Misc

**Flag:** `SEKAI{wh00p5_s0rry_zuck_m4yb3_u_sh0u1d_h4v3_4rch1v3d_th4t_r3p0_1f_u_w3r3nt_g0nn4_m4intain_i7___btw_pl3as3_0p3n_4_t1ck3t_w1th_ur_s0lu7i0n}`

## 1. Solve script

`writeup/submission/solve/solve_live.py` (curated live driver) plus its local helpers:
`make_cache_exec_payload.py`, `make_texture_leak2.py`, `fbx_tool.py`, `api_roundtrip.py`, and
`seed_pm0343_00.fbx`.

Run:

```sh
python3 writeup/submission/solve/solve_live.py https://pokemon-park-3b0e0f40dbcc.instancer.sekai.team
```

## 2. TL;DR (<=100 words)

`/api/model` validates the suffix after the last `file://`, but fetches the full attacker URL before
passing bytes to FBX2glTF. A crafted FBX plants Maya cache files through the FBX `Embedding` section and
adds a `VertexCacheDeformer`. The FBX SDK cache reader treats `/tmp/@/bin/sh:;...;#` as a file-driver
path, resolves `/bin/sh`, and executes `/readflag > /tmp/pkmnflag_<nonce>`. A second crafted FBX removes
embedded videos so FBX2glTF embeds `/tmp/pkmnflag_<nonce>` as an external texture bufferView in the
returned GLB.

## 3. Model + time

Solved by **Codex GPT-5** in `solve/attempt-codex-09/`, continuing from prior Claude/GPT/Codex attempt
folders and a first-chat transcript. Approximate wall-clock for final reconstruction and live verification:
about one hour in this session.

## 4. Steering / prompts

Human steering supplied the accepted flag, a first-chat transcript path, and the fresh instance URL. The
critical transcript hint was the FBX SDK cache-driver trick: use `CacheFileType=2`, a `VertexCacheDeformer`,
and an `@/bin/sh:` cache data path, then leak the resulting temp file with the already-confirmed texture
file-read primitive.
