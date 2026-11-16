# The Apparatus, Invocation — solution notes

The page script defines a 7×7 Lights Out board. Pressing a candle toggles that
cell and its in-bounds cardinal neighbors. Representing each press as a
variable gives a 49×49 linear system over GF(2); Gaussian elimination produces
a verified set of 15 presses that clears the published initial board.

The official page's own client submits the ordered coordinates as JSON to
`POST /challenges/the-apparatus-invocation/complete`. Replaying that exact
request with the authenticated team session returned HTTP 200, `ok: true`, and
the team flag. The official response stated that the flag was recorded as the
team's solve.

Reproduce the local calculation with:

```bash
python3 ../solver/solve.py
```

The solver independently verifies that its press set leaves every board cell
dark before printing it. The authenticated official completion response and
local reproduction are recorded in `../script/verification.md`.
