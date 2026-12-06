# Lazing Around — Forensics — 200 pts

> **Submission Writeup** — the organiser hand-in ticket (short). Audience: the organisers.

**Flag:** `boroCTF{C0u!D_yo8_cuT_m3_Som4_sL@ck}`

## 1. Solve script

See `solve/solve_slack.py`. The script reads the raw ext4 image directly in Python (no mount needed): superblock → group descriptor → inode table → per-file data block → slack bytes after file content → sort 18 fragments by filename number → concatenate → flag.

## 2. TL;DR — vuln + how to solve (≤100 words)

The handout is a 10 MB ext4 image containing 500 small files (each < 100 bytes, occupying a full 4096-byte block). The flag is hidden in **file slack space**: exactly 18 files carry 2 hidden bytes immediately after their file content, with the remainder of each block zeroed. Normal file reads stop at the inode's stored size; the flag is only visible by reading raw blocks. Sorting the 18 fragments by the numeric suffix in their filename and concatenating yields the flag ("could you cut me some slack" — the title pun).

## 3. Model used + how long it took

Model: **Claude Opus 4.8 (1M context)**. Solve attempt: `attempt-claude-04` (the fourth session; three prior sessions were derailed by a decoy string in `entry_log_355`). Total elapsed across four sessions: approximately 2–3 hours.

## 4. Steering / particular prompts (chain of thought)

The breakthrough came from re-reading the challenge title as a literal forensics hint: "Lazing Around / Get back to work!" = data loafing in *slack* (idle unused space). Prior attempts (01–03) fixated on `entry_log_355`'s clean content `eawd3js8pi` as a candidate flag token — submitting it returned Incorrect. The fourth session explicitly instructed the model to treat that string as a decoy, discount all file-content channels entirely, and enumerate every non-content storage region in the image (slack, timestamps, journal, unallocated). File slack was the only untested channel and immediately yielded the 18 fragments.
