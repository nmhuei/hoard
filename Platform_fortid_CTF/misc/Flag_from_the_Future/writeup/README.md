# Flag from the Future — writeup (solved)

**Category:** Misc  
**Flag:** `FortID{R3al_L1f3_H45_N0_R3w1nd_Bu7t0n}`  
**Local verification:** 909 / 909 live cells reproduced, all 382×36 = 13,752 cells identical.

## 1. Start with the evidence

The statement says an online drawing program was used to write the flag with a DejaVu 2.37 TTF, then its Play button transformed the text. The explicit 50%-intensity-to-live-cell conversion is a useful hint: it tells us to try binary fonts, not to OCR greyscale. The lack of a rewind feature suggests Conway's Game of Life, not conventional image distortion.

The supplied screenshot measures **3062×288** pixels. Its white pixels form regularly separated squares, on an 8-pixel pitch. Sampling the center of each cell at `image[3+8*y, 9+8*x]` converts the screenshot to a **36-row × 382-column** binary board with **909** live cells. Because only the evolved board is visible, we need to recover an initial font-rendered board that evolves into exactly these bits.

## 2. Why ordinary reversal failed

Initially, we tried reversing a single step using SAT/MaxSAT and matching single-font letter templates. The unconstrained predecessor SAT formulation had around **1.1 million clauses** and easily found states, but those were dense soup, not human-readable letters. This demonstrated that the inverse Game of Life is *not* unique: the additional constraints "the initial board is text rendered from an exact font" are indispensable.

Our first comparisons of the aggregate live-cell count and component count suggested `N=1`. That hypothesis was a dead-end. Simulated successor images of the expected `FortID{` prefix would not align with the screenshot, despite varying fonts, font sizes, horizontal/vertical positions, and even Life-like rules. An incomplete or wrong model made naive OCR, image closing, chamfer scoring, and character-by-character beam search unreliable.

## 3. The crucial pivot: search number of generations, size, and font together

We stopped forcing `N=1` and instead tested **all available DejaVu 2.37 TTF faces, sizes 14–36 and generations 1–20**. For each simulation, we rendered the known `FortID{` prefix and compared its evolved pixels against the *left side of the actual screenshot*, allowing positional offsets.

The file `script/72_prefix_cv_search.py` embodies this search. One combination was unmistakable:

- Typeface: `DejaVuSansMono-Bold.ttf`
- Integer pixel size: **16**
- Text origin in screenshot coordinates: **(7,12)**
- Automaton: Conway's Life **B3/S23**
- Playback steps: **18**
- Pixel differences on the screenshot's first 60 columns: **zero**

Why this matters: 18 Life iterations can turn readable text into isolated dots and disconnected motifs, but if we know the font and transformation exactly we can treat the image as a deterministic checksum of candidate strings.

We used a large padded board so that cells just outside the screenshot could influence those inside the screenshot. In the solver, text appears at `(48,44)` on a **520×116** board; after 18 generations, the visible 36×382 region is cropped at `[32:68, 41:423]`. This reproduces the original text position and avoids falsely imposing a dead boundary at the screenshot edge.

## 4. Recover the characters from the known left edge

We checked FortID's flag format against *local* solved challenge flags and used the fixed prefix `FortID{` as an anchor. Candidate `FortID{R` matched the screenshot's first **75** columns exactly. Next, `FortID{R3` matched its first **101** columns exactly. Alternative characters showed mismatches earlier.

However, greedily choosing the next letter became ambiguous: many different letters initially give the same evolved cells. The reason is **finite propagation speed**: after 18 iterations, a letter can affect pixels at most 18 cells away. If a suffix is still unknown, we should compare only the leftmost region *provably independent* of the missing letters. For a prefix of length `n`, the conservative comparison limit is:

`floor(7 + font.getlength('X'*n)) - 19`.

To explore combinations more efficiently, we wrote `script/84_exhaustive.cpp`, a bit-packed Conway engine. We precomputed each glyph at its character position and additional two-glyph corrections to account for shared boundary pixels. This was not cosmetic: simply OR-ing separate glyph bitmaps caused a handful of input errors, which grew drastically under 18 steps of Life. The scripts `78_build_bitmaps.py` through `85_prepare_block.py` document that investigation and the resulting exact model.

The exhaustive results after `FortID{R3` were remarkable: among **63³** three-letter possibilities, only **`al_`** passed the causal-safe comparison. The next group similarly yielded a unique **`L1f`**. Further matching with `script/88_auto_common.py` extended the prefix to:

`FortID{R3al_L1f3_H45_N0_R3w1nd_B`

This reads **Real Life Has No Rewind B...**, which points back to the narrative's missing rewind button. We used that clue to suggest a final English word: **button**.

## 5. Determine the exact leetspeak ending and verify all cells

Rather than trusting a plausible phrase, we enumerated the ambiguous leetspeak forms of `button`, rendered each candidate under the exact font/model, ran 18 Life steps, and compared **every cell**. Nearby candidates such as `u770n}`, `u77on}`, and `u7Ton}` failed by **43**, **116**, and **89** cells respectively.

This candidate alone matched every cell:

```text
FortID{R3al_L1f3_H45_N0_R3w1nd_Bu7t0n}
```

Result:

```text
Grid: 382 x 36, live cells: 909
18 Life generations, mismatches: 0/13752
LOCAL VERIFICATION PASSED
```

The exact matching board is much stronger evidence than guessing from a phrase. The entire 13,752-bit screenshot is reproduced, with the same 909 cells alive and no extras.

## 6. Reproduce locally

From the challenge directory:

```bash
python3 solver/solve.py
```

The solver expects the DejaVu 2.37 file `DejaVuSansMono-Bold.ttf` in the previously downloaded DejaVu directory. To supply an alternative font location:

```bash
python3 solver/solve.py --font /path/to/dejavu-fonts-ttf-2.37/ttf/DejaVuSansMono-Bold.ttf
```

It extracts the binary screenshot, checks candidate leetspeak endings, and emits the verified flag only if there are **zero mismatched cells**. `flag.txt` contains the result; `script/worker-report.json` documents local verification.

## 7. Research and dead ends

The only external resources relevant to solving were those explicitly linked by the challenge: [DejaVu fonts](https://dejavu-fonts.github.io/) and [DejaVu 2.37 TTF archive](https://sourceforge.net/projects/dejavu/files/dejavu/2.37/dejavu-fonts-ttf-2.37.zip/download). No online CTF solution/writeup was searched or consulted. The evidence trail is entirely in the local `challenge/`, `script/` and `solver/` directories. Earlier one-generation experiments, unconstrained SAT, OCR segmentation, and heuristic font matching failed for the concrete reasons above; the winning pivot was exact known-prefix template matching over multiple generations.
