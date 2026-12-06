# 6-7 Puzzle Hunt — Game (187 pts)

**Flag:** `SEKAI{SCRIBBLE_67_LIKE_ITS_A_SEXY_INTEGER}`

## Challenge

> Six (or seven?) handcrafted logic puzzles. Best enjoyed with a pencil, not a solver.

**Remote:** `https://67-hunt.chals.sekai.team`

No handout files. The challenge is entirely a live web application.

## Recon

The site is a single-page app that presents six logic puzzles rendered by the `pzpr.js` library
(a well-known puzzle-rendering engine used on sites like `puzz.link`). The puzzles are:

| # | Type | Grid | `data-src` key |
|---|------|------|----------------|
| 1 | Tapa | 10×10 | `tapa/10/10/q6h6g7g7…` |
| 2 | Nurikabe | 10×10 | `nurikabe/10/10/zp6s7x7…` |
| 3 | Fillomino | 10×10 | `fillomino/10/10/l6h76g76…` |
| 4 | Shikaku | 10×10 | `shikaku/10/10/g6j7r6j6y…` |
| 5 | Skyscrapers | 8×8 | `skyscrapers/8/8/6g66n77j…` |
| 6 | Kakuro | 9×9 | `kakuro/9/9/..-6m…` |

Each `<a>` element in the navbar carries a `data-ct` attribute: a base64-encoded AES-CCM
ciphertext. The client-side JavaScript (SJCL library) decrypts each ciphertext using a key
derived from the board's canonical solution token.

**Key extraction from the source:**

```javascript
// Fixed SJCL parameters baked into the page:
const payload = {ct, iv: "sixsevenSIXSEVEN", iter: 6767, salt: "sixseven+67="};
return sjcl.decrypt(key, JSON.stringify(payload));
```

The key is the canonical token string for the solved puzzle, fed as a password into
PBKDF2-SHA256 (6767 iterations, 128-bit key). The token format varies by puzzle type:

- **Tapa / Nurikabe** — a binary string of `cell.qans` values read row-major: `"0"` (white)
  or `"1"` (shaded), visiting cells in pzpr's internal order (odd `bx`, odd `by`, skipping
  crossings, left-to-right top-to-bottom).
- **Skyscrapers / Kakuro** — a string of `cell.anum + 1` digit values in the same order.
- **Fillomino / Shikaku** — a binary border string: for each edge in pzpr's traversal order,
  `"1"` if the two cells across the edge belong to different regions, `"0"` otherwise.

Once all six puzzles are solved, each ciphertext decrypts to a short ASCII polyomino piece
— a 7-cell shape made of letters. The seven cells spell fragments of the final flag. The
pieces are labelled J, I, G, S, A, W in the solver:

```
J → S E K A I 6 7      (L-shaped heptomino)
I → { S E K A I }      (I-shaped heptomino)
G → C R _ E _ _ S      (S/Z-shaped heptomino)
S → I T S E N T E      (S-shaped heptomino)
A → I B B L _ L I      (A-shaped heptomino)
W → _ X Y _ G E R      (W-shaped heptomino)
```

Together the six heptominoes tile a 7×6 rectangle exactly. Reading the filled grid
row-major gives `SEKAI{SCRIBBLE_67_LIKE_ITS_A_SEXY_INTEGER}`.

## Vulnerability / key insight

**Two-stage puzzle-hunt / capture-the-flag design:**

Stage 1 is a classic *solve-to-unlock* mechanism: the solution to each logic puzzle is the
decryption key for an encrypted payload. This is a well-known CTF genre ("puzzle chains")
where the solver must prove knowledge of the answer, not just submit it.

Stage 2 is a *polyomino jigsaw meta-puzzle*: the six payloads are not independent flags —
they are interconnected letter-labelled heptomino shapes that must be assembled into a
rectangle to read the flag. The "six (or seven?)" hint in the description is a pointer to
the 7×6 (or 6×7) bounding box.

**General technique — token reverse-engineering:**

When a browser-side puzzle checker derives an encryption key from the user's answer, the
checker's logic is fully visible in the page source. Auditing `getCanonicalTokenForCurrentPuzzle`
and the SJCL call parameters (fixed salt, fixed IV, fixed iteration count) lets an offline
solver reproduce the exact key derivation without running a browser. This is a common pattern
in CTF game/web hybrids: the protection is the difficulty of the logic puzzle, not any
cryptographic obscurity.

**Polyomino tiling as flag extraction:**

When a CTF meta-puzzle hands you $n$ letter-labelled pieces whose total cell count equals
$W \times H$ for some small $W, H$, a backtracking tiling search (with rotations/reflections)
over the two orientation candidates is fast enough to run in seconds. The unique high-scoring
tiling (one that places `SEKAI{` contiguously) identifies the correct arrangement.

## Exploitation

### Step 1 — fetch and parse the page

Download `https://67-hunt.chals.sekai.team/` and extract the six `data-src` strings and
`data-ct` ciphertexts from the navbar `<a>` elements.

### Step 2 — decode pzpr puzzle formats

Each `data-src` encodes the puzzle grid in pzpr's compact notation:
- Digits `0`–`f` → hex cell values; runs of empty cells are run-length encoded with letters
  `g`–`z` (value $= \text{ord}(c, 36) - 15$ cells skipped).
- Tapa clues use an extended two-character base-36 encoding for multi-value clues.
- Kakuro uses a separate block/clue encoding for diagonal-sum cells.

`solve_all.py` contains decoders (`decode_tapa`, `decode_number16`, `decode_kakuro`) that
reproduce this exactly.

### Step 3 — solve each logic puzzle

All six puzzles are solved with Z3 or backtracking (no external solver needed):

**Tapa (10×10):** Each given clue cell (white) constrains the runs of shaded neighbours in
its 8-cell ring. Enumerate all valid ring patterns per clue, add `PbLe` no-2×2 constraints,
and enforce 4-connectivity on the shaded region by re-querying until a connected solution
is found.

**Nurikabe (10×10):** Enumerate all connected island shapes of the right size for each clue
number; use Z3 `PbEq` (exactly-one-shape-per-clue) and `PbLe` (at-most-one-island-per-cell);
lazily add adjacency-separation constraints; enforce 4-connectivity on the sea.

**Shikaku (10×10):** Enumerate all axis-aligned rectangles of the required area containing
each clue; backtrack with MRV ordering.

**Skyscrapers (8×8):** Enumerate all row permutations satisfying left/right visibility;
backtrack on column uniqueness and column visibility. Because pzpr's clue-order for
Skyscrapers is ambiguous (top/bottom/left/right groups can appear in various orderings),
the solver tries all 24 permutations of the four clue groups and picks the one whose token
decrypts the ciphertext.

**Kakuro (9×9):** Z3 `Distinct` + `Sum` constraints over each horizontal and vertical run.

**Fillomino (10×10):** Enumerate all connected 6- and 7-cell shapes consistent with the
given clue cells; Z3 `PbEq` (exactly-one-shape-per-cell) + mutual-exclusion constraints
(adjacent shapes of the same size are forbidden).

### Step 4 — derive canonical tokens and decrypt

```python
def sjcl_decrypt(password: str, ct_b64: str) -> str:
    from Crypto.Cipher import AES
    salt = b64("sixseven+67=")       # fixed in page source
    iv   = b64("sixsevenSIXSEVEN")   # fixed in page source
    key  = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 6767, dklen=16)
    raw  = b64(ct_b64)
    ciphertext, tag = raw[:-8], raw[-8:]
    cipher = AES.new(key, AES.MODE_CCM, nonce=iv, mac_len=8)
    cipher.update(b"")
    return cipher.decrypt_and_verify(ciphertext, tag).decode()
```

Each correct token decrypts its ciphertext to an ASCII heptomino piece.

### Step 5 — assemble the jigsaw meta

The six pieces are 7-cell letter-labelled polyominoes. A backtracking tiler places them
into a 7×6 grid (with rotations and reflections) and reads the result row-major:

```python
# From jigsaw_meta.py
PIECES = {
    "J": [((0,0),"S"),((1,0),"E"),((2,0),"K"),((3,0),"A"),((2,1),"I"),((1,2),"6"),((2,2),"7")],
    "I": [((0,0),"{"),((1,0),"S"),((1,1),"E"),((1,2),"K"),((1,3),"A"),((1,4),"I"),((1,5),"}")],
    "G": [((0,0),"C"),((1,0),"R"),((0,1),"_"),((0,2),"E"),((1,2),"_"),((0,3),"_"),((1,3),"S")],
    "S": [((2,0),"I"),((3,0),"T"),((4,0),"S"),((2,1),"E"),((0,2),"N"),((1,2),"T"),((2,2),"E")],
    "A": [((1,0),"I"),((0,1),"B"),((1,1),"B"),((2,1),"L"),((0,2),"_"),((1,2),"L"),((2,2),"I")],
    "W": [((2,0),"_"),((0,1),"X"),((1,1),"Y"),((2,1),"_"),((0,2),"G"),((1,2),"E"),((2,2),"R")],
}
```

The tiler finds 8 valid placements for the 7×6 orientation; the unique highest-scoring one
(matching `SEKAI{`, `ITS`, `SCRIBBLE`, etc.) gives:

```
SEKAI{S
CRIBBLE
_67_LIK
E_ITS_A
_SEXY_I
NTEGER}
```

Reading row-major: `SEKAI{SCRIBBLE_67_LIKE_ITS_A_SEXY_INTEGER}`.

### Final solve scripts

The flag is reproduced by running `final_solve.py` (which calls `jigsaw_meta.solve(7, 6)`):

```python
# solve/attempt-codex-01/final_solve.py
import re
import jigsaw_meta

def main():
    sols = jigsaw_meta.solve(7, 6, allow_rot=True)
    for text, rows, chosen in sols:
        m = re.search(r"SEKAI\{[^}]+\}", text)
        if m:
            print("\n".join(rows))
            print(m.group(0))
            return
    raise SystemExit("flag not reconstructed")

if __name__ == "__main__":
    main()
```

The full pipeline (puzzle solving + decryption + jigsaw) lives in `solve_all.py` and
`jigsaw_meta.py`.

## Flag + lesson

`SEKAI{SCRIBBLE_67_LIKE_ITS_A_SEXY_INTEGER}`

The challenge layers two CTF primitives: (1) *solve-to-decrypt* — each logic puzzle's
unique solution is the decryption key for a hidden payload, with all crypto parameters
hardcoded in visible client-side JS; (2) *polyomino meta-puzzle* — the six payloads are
letter-labelled heptomino shapes that tile a 7×6 rectangle to spell the flag.
The reusable lesson is that browser-side puzzle checkers expose their full key-derivation
logic in page source, so any correct puzzle solution can be converted to a decryption key
offline — no browser needed. When the individual payloads are fragments of a larger
combinatorial puzzle, a backtracking tiler over the small bounding box ($6 \times 7 = 42$
cells, six 7-cell pieces) closes the loop quickly.
