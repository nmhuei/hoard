# Chibile - rev (500 pts)

**Flag:** `SEKAI{Th4nk5_F0R_Pl4y1ng_My_Chibi_G4m3__5t4y_tun3d_f0r_my_n3xt_0n3}`

## Challenge

The challenge was a Windows mini anime knowledge game:

> I just created a mini anime knowledge game, and I wanted to share it with you.
> Can you give it a try? but no cheating ok

The handout contained `chibile.exe`, `Chibile_Launcher.exe`, `eac_nocrt.dll`, `eac_shield.sys`, `raylib.dll`, and `PROTOCOL.md`.

## Recon

`PROTOCOL.md` described a two-phase client/server protocol but did not include the live Phase 1 object or the final flag. The game binary decoded the real service host from a `CHIBILE-GATE-V1` blob:

`8875cf0267a7c5510933aebf9de827b9.chals.sekai.team:1337`

The transport packet is:

- length prefix
- `CBL2`
- 16-byte nonce
- RSA-OAEP-SHA256 ciphertext over `aes_key || mac_key || sx_key || nonce`
- AES-CBC IV
- AES-CBC/PKCS7 of stream-XORed JSON
- HMAC-SHA256 over the packet

The server response uses `CBR2`, the same AES/MAC keys, and a stream-XOR layer. Phase 1 returns a `CBM1` JSON object. Phase 2 returns `CBF2` followed by a PNG containing the flag.

## Vulnerability / key insight

The game's anti-cheat proof was reproducible from local constants. Phase 1 only required a valid user-mode attestation and kernel-mode attestation for the nonce:

- `um_attest = HMAC-SHA256(UM_BASE, "UM-ATTEST" || nonce)`
- `inner = HMAC-SHA256("CHIBILE-GATE-V1", um_attest || KM_BK)`
- `km_attest = HMAC-SHA256(inner, "KM-ATTEST" || nonce)`

The returned Phase 1 object then carried encrypted room secrets. `PROTOCOL.md` gave the decode formulas. The driver key was the first 32-byte block after `CHIBILE-GATE-V1` in `eac_shield.sys`:

`4e912cd763ba18ef057ac3398651fd20a8146dbf429ed037cb60851cf32974ae`

The important correction was in the DLL: the first block after the marker was a decoy for the UM secret decoder. The working UM decode key was the second 32-byte block after the marker:

`9a47d31eb8056cf283217eca4d901b665fe80ab377c429d13ca6528b14ff9d70`

## Exploitation

The final solver in `writeup/submission/solve/solve.py` rebuilds the encrypted client and talks to the live service:

1. Generate a fresh nonce.
2. Send Phase 1 JSON with the reproduced UM/KM attestations.
3. Decrypt the `CBM1` response and decode the UM/KM room secrets from `c_um/lh_um` and `c_km/lh_km`.
4. Send Phase 2 JSON containing `sid`, `typed_um`, and `typed_km`.
5. Decrypt the `CBF2` response and write the PNG bytes to `phase2_flag.png`.

The run evidence kept in the attempt folder includes two fresh Phase 1/Phase 2 executions:

- nonce `5bec2f99e36c2048d3d4da8f93c52058`, UM `FR9ZVHNLUPR8`, KM `ZUKLHTRKVSJ8`
- nonce `9891c1db0bc80339d1ebca248778f1f9`, UM `AZ3JGWJKS5VB`, KM `2VMVCNUEVKNW`

Both returned a matching flag PNG. The first visual read missed the second underscore after `G4m3`; the accepted platform flag contains `G4m3__5t4y`.

To reproduce the capture:

```bash
python3 writeup/submission/solve/solve.py --out-dir /tmp/chibile-out
open /tmp/chibile-out/phase2_flag.png
```

## Flag + lesson

`SEKAI{Th4nk5_F0R_Pl4y1ng_My_Chibi_G4m3__5t4y_tun3d_f0r_my_n3xt_0n3}`

The anti-cheat layer looked like an offline reversing problem, but the decisive data was returned by the live service. Once the exact transport nonce behavior and the real UM decode block were recovered, the official client proof could be reproduced without patching the game.
