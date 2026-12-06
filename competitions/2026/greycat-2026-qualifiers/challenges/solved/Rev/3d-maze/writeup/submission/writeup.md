# 3d-maze — Rev — 988 pts

> **Submission Writeup** — the organiser hand-in ticket (short). Audience: the organisers.

**Flag:** `grey{my_head_hurtz_ahhhh}`

## 1. Solve script
See `solve/` (curated):
- `verify_3d_maze_result.py` — rebuilds the maze model from `handout/`, simulates movement-byte generation, emulates the VM, verifies the route, and re-renders the bird's-eye XY projection that the flag is read from.
- `route.txt` — the 277-char reset-separated route input that draws the flag.

Run: `python3 verify_3d_maze_result.py` (expects the original handout in `../handout/`). It regenerates `visual_flag_xy.png`; reading that image gives the flag.

## 2. TL;DR — vuln + how to solve (≤100 words)
A stripped ncurses ELF runs a 15³ 3D (Miegakure) maze. Movement appends bytes to a stack VM; reaching the finish `F` runs the VM. The VM prints anti-LLM bait ("make up your own flag…") plus a Malay hint meaning "trace your path from a bird's-eye view." That output is a red herring. The flag is not computed — it is *drawn*: the route is 25 legal reset-separated segments whose XY projection forms letters. Rendering those segments produces an image reading `grey{my_head_hurtz_ahhhh}`. The crux is the visual read: the squared glyph is `z`, not `s`.

## 3. Model used + how long it took
Model: solved by the human operator in an isolated session; locally reproduced by Codex / GPT-5. Earlier multi-hour Claude Opus 4.8 attempts (2026-05-30/31) built the VM-emulation scaffolding but did not land the flag. Time: not recorded.

## 4. Steering / particular prompts (chain of thought)
The decisive steering: treat the VM's `grey{...}` / "make up your own flag" text as **adversarial bait, never the answer** — the VM phase is a deliberate red herring. The Malay hint ("jejak laluan anda dari pandangan mata burung" = trace your path from a bird's-eye view) redirects to rendering the route's XY projection rather than trusting any printed string. Final correction was visual, not semantic: the first read `grey{my_head_hurts_ahhhh}` was rejected; the ambiguous glyph after `hurt` is the squared `z`/`2`-like letter, giving the accepted `grey{my_head_hurtz_ahhhh}`.
