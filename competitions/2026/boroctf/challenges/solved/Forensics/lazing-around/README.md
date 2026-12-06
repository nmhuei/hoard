# Lazing Around  ·  Forensics · 200 pts

## Challenge

Get back to work!

Remote: None (offline).

## Handout

- `chal` (10.0 MB)

## Analysis

- `chal` = 10 MB ext4 image; `/` holds 500 noise files `entry_log_<odd>` / `exit_log_<even>` + `lost+found`.
- Title pun: the flag loafs in **file slack space**. 18 files carry exactly 2 hidden bytes right after their content (the rest of each 4096-byte block zeroed). Sort the 18 by filename number, concatenate the 2-byte chunks → `boroCTF{C0u!D_yo8_cuT_m3_Som4_sL@ck}` ("could you cut me some slack"). See `solve/attempt-claude-04/solve_slack.py`.

## Dead ends

- `entry_log_355` content `eawd3js8pi` is a **decoy** — the only clean-looking file content. `boroCTF{eawd3js8pi}` submits as Incorrect. No transform of it yields the flag.
- Timestamps (atime/mtime/crtime nsec) = mke2fs arithmetic batch artifacts, not a data channel. generation/size/version/journal/unused-inodes = random or empty. Flag is nowhere in the image as contiguous text.
