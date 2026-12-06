# What's even the POINT?  ·  Misc · 200 pts

## Challenge

Find the ROOT of the problem, no need to look at BINARIES, no need for any RELATIONAL comparisons, no need to make a TREE, don't event count any BYTES, just play a board game.

Remote: None (offline).

## Handout

None (no handout files — remote/description-only).

## Dead ends

- Pure lateral riddle (CTFd id 64, author "Goldstein", 200pts, 20 solves, unlimited attempts, no files/hints).
- With live oracle (comp `flag_submission: auto`), ~25 distinct board-game / pun answers all rejected — see `solve/attempt-claude-03/findings.md` for the full DO-NOT-RETRY list and the 6 interpretations + deterministic-decode attempts that failed.
- Notably wrong: root, go, backgammon, chess, dots-and-boxes, nine-men's-morris, the WarGames trope (joshua/wopr/"only winning move is not to play"), oldest-game reading (senet/ur), and Game-of-Life/Scrabble puns.
- No acrostic / length-A1Z26 / Scrabble-score / homophone decode produced a string; "event" typo is the only planted typo. The intended "aha" is not yet found.
- attempt-claude-04 (oracle): also rejected `battleship` (search-game), `mastermind` (deduction-game), `candyland` (pure-luck game), `punct`/`pünct` (board game literally named "point"). Eliminates the search, deduction, pure-luck, and name-is-"point" readings too.
- Confirmed NOT stego: exhaustive local transform sweep (nth-letter columns, lengths/scrabble→A1Z26, even/odd char splits, substring scan for game names) = all gibberish. Only "clean" output is EVEN-positioned body caps = BINARIES+TREE → "binary tree" (not a game; reinforces the B-tree misdirection). The flag is an interpretation, not a decode.
