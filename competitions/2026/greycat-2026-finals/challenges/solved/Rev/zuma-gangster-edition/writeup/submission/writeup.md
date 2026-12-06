# Zuma Gangster Edition — Rev

**Flag:** `grey{1_S7AY_s7Ra1ghT_1_STAy_Bad_1_kEeP_My_F1n9er_0N_7He_TR199Er}`

## 1. Solve script

`writeup/submission/solve/solve.py` (reproduces the flag from the handout binary).

## 2. TL;DR (≤100 words)

`game.exe` is a raylib Zuma clone whose win-path derives a 24-byte AES-CBC key via 2M-iteration PBKDF2-HMAC-SHA256 from a buffer assembled by clear events during gameplay. Static RE extracted the initial ball chain (111 balls), 18 fixed shots, and three key-byte lookup tables. A beam search over shot-insertion positions recovered the correct 24-byte key. Prior decrypt checks failed because the PBKDF2 salt was mistakenly sliced as 24 bytes instead of the correct 16 bytes (`no_LLM_to_help_u`). Correcting the salt length decrypted the embedded 80-byte ciphertext to the flag.

## 3. Model + time

Codex (gpt-5.5) across 5 attempts (attempt-codex-01 through attempt-codex-05). The solve took approximately 4–5 sessions spanning several days; most time was spent widening the beam search and iterating on the magnet/cascade model before the salt-length bug was identified in attempt-05.

## 4. Steering / prompts

Fully autonomous across attempts 02–05. The key human steering moment was passing the candidate-key output files from attempt-03 forward into attempt-05 rather than rerunning the full search — this let attempt-05 focus solely on the decrypt-check bug. No other manual intervention.
