---
model: claude-opus-4-8[1m]
approach: riddle decode — tree/DB-term misdirection resolving to the board game "Root"
outcome: best candidate boroCTF{root} (no oracle to self-verify; description-only chall)
---

## Notes

Challenge (verbatim): "Find the ROOT of the problem, no need to look at BINARIES,
no need for any RELATIONAL comparisons, no need to make a TREE, don't event count
any BYTES, just play a board game." Title: "What's even the POINT?". Remote: None
(offline). No handout. 200 pts.

Decode (new angle vs attempt-01): the five CAPS are all NAMED tree/index
structures used as misdirection — BINARIES=binary/B-tree, RELATIONAL=R-tree,
TREE=tree, BYTES=B+-tree, ROOT=the shared root node. The riddle says ignore all
data-structure readings and take the leftover word literally: "Find the ROOT ...
just play a BOARD GAME." ROOT is a famous board game (Leder Games 2018), won by
VICTORY POINTS (first to 30) -> title pun "What's even the POINT?". Every clause
coheres on ROOT.

Rejected attempt-01 "Go": only fits points/intersections, not "Find the ROOT"
nor the tree-negation chain.

Candidate: boroCTF{root} (lowercase). Variants if rejected: boroCTF{Root},
boroCTF{root_board_game}.

Not self-verified: description-only, no remote/handout = no deterministic oracle.
Best-reasoned candidate per house rule #6.

Dead ends: no acrostic (R B R T B); no data for any decode/stego chain; no public
writeup for this challenge.
