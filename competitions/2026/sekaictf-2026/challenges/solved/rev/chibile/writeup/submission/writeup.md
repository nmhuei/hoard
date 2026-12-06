# Chibile - rev

**Flag:** `SEKAI{Th4nk5_F0R_Pl4y1ng_My_Chibi_G4m3__5t4y_tun3d_f0r_my_n3xt_0n3}`

## 1. Solve script

`writeup/submission/solve/solve.py`

## 2. TL;DR (<=100 words)

I rebuilt the game's encrypted client transport, including RSA-OAEP setup, AES-CBC payload encryption, stream-XOR, and packet HMAC. The local binaries exposed enough constants to reproduce the UM/KM attestations. After Phase 1, the server returned encrypted room secrets; using the correct second DLL key block plus the driver key decoded them. Sending those secrets in Phase 2 returned a `CBF2` PNG containing the flag.

## 3. Model + time

Solved by GPT-5 Codex, using a GPT-5.5 Pro handoff as prior reverse-engineering context. Rough time: about one hour in this Codex attempt after handoff intake.

## 4. Steering / prompts

The operator supplied the Chibile handoff archive and later corrected the visual OCR: the accepted flag has a double underscore after `G4m3`.
