# tuff ash challenge  ·  Misc · 100 pts

## Challenge

A lexander is a master at hiding his secrets! Oh... nevermind. Well at least you can't find his favorite one of them all! At least... not E veryone can...

https://docs.google.com/spreadsheets/d/1rivkwPvDg_qCnFHfgLdLlKXPEgZpzNPflt7BaGP9Nd8/edit?usp=sharing

NOTE: (Only 5 guesses be careful!)

Remote: None (offline).

## Handout

None (no handout files — remote/description-only).

## Analysis

- Sheet has a visible tab ("Money stuff…", 5 priced Xander items) + a hidden tab "hidden xander
  secrets" = 100×26 = 2600 cells, each `boroCTF{1-3 weird symbols}` (40-symbol alphabet).
- The sheet carries a **bound Apps Script** (`fillDecoyFlags`) — visible via Make-a-copy →
  Extensions → Apps Script. It RANDOMLY fills the grid with decoys; its comments call it a
  "haystack grid". Script prefix is `cyber{` though live data is `boroCTF{` (stale/troll edit).
- The grid is a **pure decoy haystack** — proven via an editable copy + Apps-Script scans of all
  2600 cells: every cell-level property is uniform (no note/color/fill/bold/underline/italic,
  no named/protected range, no data-validation, no link, no formula, no image, no content
  outlier; all Arial 10). So the real flag is **not** a marked grid cell — it must be derived
  from the 5 visible priced items + the "A…E…" hint. (Full proof: `solve/attempt-claude-04/`.)

## Dead ends

- attempt-02 "#0EF4B4 background fill" (from cat price 980148=hex) — no cell has any fill (raster
  + data-model both confirm).
- Prices as grid coordinates — $0.50 and $980,148 are out of range under any linear scheme.
- Frequency needle — 1351/2600 inner-values are globally unique; nothing stands out.
- Æ (A+E hint) as a direct selector — 114 cells contain Æ, 14 are exactly `boroCTF{Æ}`.
