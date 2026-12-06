# Zuma Gangster Edition  ·  Rev · 1000 pts

## Challenge

i get so gay off that Zuma



note: this challenge runs on wine because i'm so nice :)

## Handout

- `dist-zuma_gangster_edition.zip`

## Analysis

- Codex attempt-02 confirmed `game.exe` is a PE32+ x86-64 raylib game. The flag path is a 24-byte forged buffer built by Zuma clear events, then used by `win` as the PBKDF2-HMAC-SHA256 password for AES-CBC decrypt of the embedded ciphertext at raw offset `0x5000`.
- Relevant constants: 111-ball initial chain from `game_init_chain`, 18 fixed shots from raw `0x37c0`, key byte tables around raw `0x3808`, patch offset table at raw `0x387d`, salt `no_LLM_to_help_u`, zero IV.
- `game_check_and_clear` itself clears one run. `game_scan_for_magnets` / `game_update_magnet` can later join same-color boundaries and trigger extra clear events, so a correct solver must model delayed magnet cascades or an equivalent exact abstraction.
- Codex attempt-03 rechecked the key-write functions and found no table/indexing bug. The first 8 clear events are fixed as count-3 clears of shot colors `[0,3,5,2,4,1,0,0]`, producing forge/key prefix `0008484028200000`. The remaining blocker is game-state fidelity: real state includes distances, first-only magnet arming, shot gating while magnets resolve, and possible head auto-spawns.
- Codex attempt-04 confirmed the fixed prefix `0008484028200000` is little-endian `0x202840480800`, the global slot where `init_crypto` stores the `win` function pointer for the `end_game` `FILE*` overwrite/read gadget. It also identified a modeling bug in prior list-only solvers: `game_scan_for_magnets` scans globally for the first same-color boundary with gap `> 53.0`, not just the boundary created by the latest clear, so delayed nonlocal magnet clears can occur.
- Codex attempt-05 found the prior decrypt check bug: PBKDF2 salt is the 16-byte string `no_LLM_to_help_u` at raw `0x39d0`, not a 24-byte slice. Rechecking prior full-key candidate `000848402820000024a242a40a04a0c04860b02870b40858` with the corrected salt decrypts to high-confidence candidate `grey{1_S7AY_s7Ra1ghT_1_STAy_Bad_1_kEeP_My_F1n9er_0N_7He_TR199Er}`; nonce-gated self-verification passed in `attempt-codex-05`.

## Dead ends

- Codex attempt-02 list-only searches did not recover a flag: direct no-cascade 100k beam checked 139 full keys; cascade 100k beam checked 209; cascade per-key-cap 5 checked 879; cascade per-key-cap 1 checked 2,684. None decrypted to `grey{...}`. Remaining blocker is likely pruning or incomplete distance/magnet timing.
- Codex attempt-03 C++ pathless/pruned/per-key-diverse beams only produced two full candidates (`000848402820000024a242a40a04a0c04860b02870b40858`, `000848402820000024a242a42a34a0c04860b01070b40858`); both failed the real PBKDF2/AES decrypt. Wider list-only beams either converged to the same wrong key family or hit the 6 GB sandbox cap.
- Codex attempt-04 compact exact BFS showed the list-only abstraction exceeds 20M exact states at turn 11 even with fixed-array state storage; widening list-only beams is low value. A first Python gap-aware model diverged from list-only counts by turn 9 but was too slow at turn 10; next work should port that gap-aware model to C++ rather than continue list-only widening.
