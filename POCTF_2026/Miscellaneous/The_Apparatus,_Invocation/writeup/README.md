# Writeup: The Apparatus, Invocation

| Property | Value |
| :--- | :--- |
| **Category** | `Miscellaneous` |
| **Points** | `101` |
| **Author** | `-` |
| **Solves** | `336` |

---

## 📝 Challenge Overview

I see something... It's... Some kind of machine. A séance apparatus. Forty-nine candles arranged in a seven-by-seven grid. 

I remeber this, somehow. To invoke, the operator must snuff them all.

---

## 🔍 Solution

The page implements a 7×7 Lights Out puzzle: each press toggles the selected
candle and its cardinal neighbors. The board is a linear system over GF(2).
Gaussian elimination yields a set of 15 presses; `../solver/solve.py` computes
the set and verifies that it clears all 49 cells.

The official page script sends the coordinates to
`POST /challenges/the-apparatus-invocation/complete`. The authenticated request
returned `ok: true` and confirmed the solve was recorded. See
[`solution-notes.md`](solution-notes.md) and
[`../script/verification.md`](../script/verification.md) for details.

## 🚩 Flag

- Status: Solved and officially verified.
- Flag: see [`../challenge/flag.txt`](../challenge/flag.txt).
