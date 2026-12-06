# pokemon park revenge — Misc

**Flag:** `SEKAI{l0wk1rk3nu1n3ly_f0rg07_t0_m4k3_i7_4_r34d_0nly_f1l3sys73m_my_b4d_ch47}`

## 1. Solve script

`writeup/submission/solve/solve_live.py` plus:

- `fbx_tool.py`
- `make_cache_exec_payload.py`
- `make_texture_leak2.py`
- `seed_pm0343_00.fbx`

Run:

```sh
python3 writeup/submission/solve/solve_live.py https://pokemon-park2-044723cab68b.instancer.sekai.team
```

## 2. TL;DR (<=100 words)

The old `/api/model` validation/fetch split still lets an attacker feed arbitrary FBX into FBX2glTF by appending
`#file:///app/models/pm0001_00.glb` to an external URL. A crafted FBX adds a `CacheFileType=2` cache and
`VertexCacheDeformer`, plus embedded Maya cache files under `/tmp/@/bin/sh:;...;#`; the FBX SDK driver opener runs
`/readflag > /tmp/pkmnflag_<nonce>`. A second crafted FBX removes embedded videos and points an external texture at
that temp file, causing FBX2glTF to embed the flag in the returned GLB.

## 3. Model + time

Solved by **Codex GPT-5** in `solve/attempt-codex-01/`, reusing the archived original `pokemon park` exploit
reconstruction. Final live verification and workflow took roughly 30 minutes.

## 4. Steering / prompts

Human supplied the original `pokemon park` flag as the ZIP password and the live revenge instance. Human also
steered away from handoff and requested the solve workflow after the candidate flag was recovered.
