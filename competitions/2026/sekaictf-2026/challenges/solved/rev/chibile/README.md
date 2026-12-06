# Chibile  ·  rev · 500 pts

## Challenge

I just created a mini anime knowledge game, and I wanted to share it with you.
Can you give it a try? but no cheating ok😉

## Handout

- `rev_chibile.tar.gz`

## Analysis

- The hidden host is not the literal `secret-room`; `chibile.exe` decodes a `CHIBILE-GATE-V1` VM blob with seed `0x3151c0de` to `8875cf0267a7c5510933aebf9de827b9.chals.sekai.team`.
- The protocol baked half-keys are local: UM `add4acdb46be9e1ccd7ef733fd0d88043ab129be1a64b94e80f1e2a018d34af5`, KM `4e912cd763ba18ef057ac3398651fd20a8146dbf429ed037cb60851cf32974ae`.
- `eac_nocrt.dll` decrypts itself before its dispatcher is useful. Reproduced unpack hash: `7b67340656d646976c5ca35a335ee892c6d7ac0875e31137b271b260e43f5cca` for the unpacked DLL produced by `solve/attempt-gpt-01/solve.py --write-unpacked`.
- Offline blocker: the required Phase-1 inner object `{sid,c_um,lh_um,c_km,lh_km}` is not present in the supplied files. `PROTOCOL.md` gives the derivation once those server-returned values are known, but not the values themselves.
- Live solve path: implement the game transport, ask the decoded service for Phase 1, decode the returned UM/KM room secrets, then send Phase 2 to receive the `CBF2` PNG flag.
- Correction after live testing: the first DLL block after `CHIBILE-GATE-V1` was not the UM decode key. The working UM block is the second 32-byte block after the marker: `9a47d31eb8056cf283217eca4d901b665fe80ab377c429d13ca6528b14ff9d70`.

## Dead ends

- Do not use the visible string `secret-room` as the final host; the game overwrites the host buffer with the decoded `*.chals.sekai.team` name during initialization.
- Grepping the local handout for `c_um`, `lh_um`, `c_km`, `lh_km`, or `SEKAI{` does not reveal the Phase-1 object or flag; the protocol field names only appear in `PROTOCOL.md`.
- A local mock server can be used to exercise the client transport only if you also solve/decrypt the RSA session setup, but it would still not provide the real server's Phase-1 object or final flag.
- The single-underscore visual read `...G4m3_5t4y...` was rejected; the accepted flag has `...G4m3__5t4y...`.
