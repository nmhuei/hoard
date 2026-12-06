# 6-7 Puzzle Hunt — Game

**Flag:** `SEKAI{SCRIBBLE_67_LIKE_ITS_A_SEXY_INTEGER}`

## 1. Solve script

`writeup/submission/solve/solve_all.py` + `writeup/submission/solve/jigsaw_meta.py` +
`writeup/submission/solve/final_solve.py`

Run `python3 solve_all.py` to solve all six puzzles and decrypt the six heptomino pieces,
then `python3 final_solve.py` to tile the pieces into a 7×6 grid and read the flag.

## 2. TL;DR (≤100 words)

The site presents six logic puzzles (Tapa, Nurikabe, Fillomino, Shikaku, Skyscrapers,
Kakuro). Each puzzle's unique solution is a canonical token used as a PBKDF2 password to
decrypt an AES-CCM ciphertext embedded in the page HTML (all crypto parameters are
hardcoded in visible JS). Each decrypted payload is a letter-labelled 7-cell polyomino
piece. The six pieces tile a 7×6 grid exactly; reading the result row-major yields the
flag. Puzzles were solved with Z3 / backtracking; the jigsaw was solved by brute-force
tiling with rotations.

## 3. Model + time

Solved autonomously by **gpt-5.5** (Codex harness, `attempt-codex-01`). Launched
2026-06-27T16:46 GMT+8; flag reproduced ~2026-06-28T01:24 GMT+8. Approximate wall-clock:
~8.5 hours (majority spent on Nurikabe/Fillomino Z3 constraint enumeration and iterating
on the pzpr token-format reverse-engineering).

## 4. Steering / prompts

None — fully autonomous. The operator provided the standard Codex launch prompt
(challenge dir, attempt dir, flag format, nonce-gate instructions). No human steering
during the solve. The agent self-discovered the page structure, reverse-engineered the
token format from `pzpr.js` source, built the six puzzle solvers, and assembled the
jigsaw meta without intervention.
