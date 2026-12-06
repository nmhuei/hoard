# Grep'n it — Forensics — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{G63p_G0d}`

## 1. Solve script

Manual solve — no script. See `writeup/submission/solve/README.md`.

## 2. TL;DR — vuln + how to solve (≤100 words)

`handout/chal` is a 10 746-line ASCII file packed with `fakeCTF{...}` decoys; the real flag uses the `boroCTF{` prefix. Running `grep -a "boroCTF" handout/chal` returns the single non-decoy line immediately. Equivalently, `grep -av "^fakeCTF{" handout/chal` inverts the decoy pattern and yields the same result. One command, no scripting required.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~2 min.

## 4. Steering / particular prompts (chain of thought)

Triage: `file` showed a plain-text file; `head` confirmed all lines were `fakeCTF{...}` decoys. Immediately grepped for the competition's real flag prefix (`boroCTF`). Self-verified with `grep -c` to confirm exactly one match, length 17.
