# Flag from the Future — SOLVED (2026-10-10)

**Verified flag:** `FortID{R3al_L1f3_H45_N0_R3w1nd_Bu7t0n}`

## Fundamental observations

- Challenge file: `../challenge/screenshot.png`, 3062 × 288 RGB/paletted image. Tile pitch 8 pixels, luminous square about 6 pixels, horizontal viewport offset 6 pixels. Binary board extracted at pixel centers `(9+8*x, 3+8*y)`: 382 × 36 cells, 909 live.
- Challenge explicitly says the flag was rendered from a DejaVu 2.37 TTF at an integer size, and each pixel >= 50% intensity was made alive. The play button and lost rewind imply a cellular automaton; tested Conway's Life B3/S23.
- Prefix `FortID{` confirmed by flags from other local FortID CTF challenge directories.
- **Major correction:** a prior investigation guessed `N=1` from aggregate live/component stats, but this proved false. No candidate matched an extended known prefix in the `N=1` searches.

## Breakthrough: precise parameter search

- `72_prefix_cv_search.py` rasterizes `FortID{` over all DejaVu TTFs, integer sizes 14..36 and 1..20 generations; it uses OpenCV template matching to optimize the unknown (x,y) text position and compares the resulting board's first 24/36/48/60 columns against the screenshot.
- A unique standout yielded **zero mismatches on the first 60 columns**: `DejaVuSansMono-Bold.ttf`, font size **16**, text position `(x=7, y=12)` in the screenshot's cell coordinates, and **18 generations**.
- The script draws at `(48,44)` in a padded 520 × 116 board, evolves 18 generations, and crops the viewport `[32:68,41:423]`. This is equivalent to text positioning `(7,12)` in the viewport and preserves all off-viewport neighbors during simulation.
- The complete flag, rendered in these exact conditions, reproduces the *entire* 382 × 36 screen bit for bit.

## Reading the text

- A glyph can affect cells up to 18 positions away after 18 generations. Thus a partial candidate string is guaranteed to match the actual screenshot within the **causal-safe prefix**: columns before the next unrendered character can influence them.
- For candidate text length `n`, use a conservative cutoff `floor(7+font.getlength('X'*n))-19`, in viewport cell coordinates. This can be extended when the candidate suffix happens not to affect the region.
- `73_recover_incremental.py`–`75_greedy.py` show `FortID{R` and `FortID{R3` have respectively exact first 75 and 101 columns, but naive greedy fails thereafter because many chars temporarily produce the same board.
- `84_exhaustive.cpp` bit-packs Game of Life; `83_prepare_cpp.py`, `85_prepare_block.py` generate the glyph bitmaps, including corrections for **adjacent glyph overlaps**. A simple OR of individually drawn letters is not always exact. Lowercase `i`/`j` can also change the vertical alignment of the whole text with Pillow's `anchor='lt'` and are excluded from the candidate alphabet as inconsistent with the already matched prefix.
- Exhaustive three-letter search after `FortID{R3` generated a **single** valid triple `al_` among 63³ possible combinations. The next search generated exactly one triple `L1f`. Therefore `FortID{R3al_L1f` was established from screenshot constraints, not simply from guessing the phrase.
- `86_auto_blocks.py`/`88_auto_common.py` then recovered `3_H45_N0_R3w1nd_B`. Multiple viable strings near the end produce the same early columns and cannot be disambiguated by the causal prefix alone.
- The phrase reads *Real Life Has No Rewind B...*, suggesting the ending *Button*. `91_test_candidate.py` independently compared plausible leetspeak endings. The exact suffix is `u7t0n}` — **0 mismatches**. The alternatives `u770n}`, `u77on}`, `u7Ton}` mismatch by 43, 116, and 89 cells, respectively.

## Verification and final files

- `../flag.txt` contains the verified flag.
- `../solver/solve.py` reconstructs the image from the DejaVu font and tries 32 leetspeak tail variants, selecting only the exact 0-difference candidate.
- Run from the challenge root: `python3 solver/solve.py`.
- Expected: `LOCAL VERIFICATION PASSED`, screen 382×36, 909 live, 0 / 13752 mismatches.
- `worker-report.json` records the local verification status.
- Full step-by-step writeup: `../writeup/README.md`.

## Invalidated early approaches / negative knowledge

- **Unconstrained SAT predecessor**: full Life predecessor CNF (around 1.1 million clauses) returned unrelated dense configurations with thousands of live cells. The inverse is not unique without font/text constraints.
- **MaxSAT edge penalty**: contemplated to prefer smoother predecessor shapes but was not needed once the correct forward rendering was found.
- **OCR after morphological closing**: multiple connected components of a single letter do not yield a reliable character sequence.
- **Aggregate metrics to determine generation count**: the observation of 909 live cells / 112 components does not imply one generation. The true number is 18.
- **Greedy per-character Hamming/chamfer**: may select random candidates with sparse occupancy when the model parameters are wrong or unrendered future letters affect the crop.
- **Rasterizer inconsistencies**: Penny-sized shift changes inside glyph masks become amplified over 18 generations. Exact font, size, anchor, and neighboring-glyph compositing were essential.

## External sources used

Only the challenge-specified DejaVu project homepage and official DejaVu 2.37 TTF distribution; no external CTF writeup searched or used. The source file and its metadata were read locally via the host MCP.
