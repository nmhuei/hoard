# pokemon park revenge  ·  misc · 233 pts · 21 solves

## Challenge

fr this time

> [!TIP]
> Use the pokemon park flag to decrypt the attachment.

> [!NOTE]
> This is a 0day challenge and we are hoping you keep th{is|ese} 0day{|s} to yourself until the vulnerabilit{y|ies} {is|are} patched.

## Handout

- `misc_pokemon-park-revenge.zip`

## Analysis

- **Codex attempt 01.** The accepted `pokemon park` flag is the correct WinZip-AES password; stock `unzip`/`7zz` fail on this archive, but `solve/attempt-codex-01/zipaes.py` extracts it. The decrypted app/source/models are byte-identical to the original `pokemon park` handout except `docker-compose.yml` adds `read_only: true` and `/tmp` tmpfs.
- **Codex attempt 01.** Live instance `https://pokemon-park2-044723cab68b.instancer.sekai.team` still exposes the known `/api/model` validate-vs-fetch desync plus FBX external-texture readable-file embedding. `/app/src/utils.ts` and `/app/node_modules/fbx2gltf/index.js` leaked successfully from the live service; `/readflag` did not leak because it is execute-only.
- **Codex attempt 01.** The remaining solve path is still converter-side execution or an output-write primitive: make `FBX2glTF` execute `/readflag` and place the result in the returned `/tmp/<uuid>.glb`, or find another server-side route that calls `readFlag()`.
- **Codex attempt 01 solved-candidate.** Reused the original challenge's reconstructed FBX SDK Maya cache-driver path. A generated `CacheFileType=2`/`VertexCacheDeformer` FBX planted embedded cache files under `/tmp/@/bin/sh:;<command>;#`, causing the SDK driver opener to execute `/readflag > /tmp/pkmnflag_<nonce>`. A second no-video external-texture FBX leaked that temp file back through the returned GLB. Live nonce runs for `/tmp/pkmnflag_32379c8e` and `/tmp/pkmnflag_7ad7454c` both recovered the same candidate flag now recorded in `meta.yml`.

## Dead ends

- Stock ZIP tools are a false blocker: use the local WinZip-AES parser, not `unzip`/`7zz`.
- Readable-path probing did not find a plain flag or leftover source artifact at `/flag`, `/flag.txt`, `/app/flag*`, `/tmp/flag*`, `/home/bun/flag*`, `/run/secrets/flag`, `/var/run/secrets/flag`, `/app/.env`, `/app/readflag.cpp`, `/readflag.cpp`, or `/app/src/readflag.cpp`.
- Rechecked synthesized `FbxCache`/`FbxVertexCacheDeformer` pipe paths inside `sandbox/box`; `|/bin/sh -c ...` and direct `|/usr/bin/touch ...` cache targets did not reach the FBX SDK `FLexec` path.
