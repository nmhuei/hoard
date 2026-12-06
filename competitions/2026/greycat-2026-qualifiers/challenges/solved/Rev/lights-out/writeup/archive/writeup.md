# lights-out — Grey Cat The Flag 2026 Quals (rev)

**Flag:** `grey{addin_redstone_2_my_rEsumE}`

> *"I wanted to demonstrate my implementation of Lights Out fully in Minecraft, but I accidentally dropped my cube and now the wires are all messed up :( Tip: If the game is running too slowly, `/tick rate <large e.g. 4095>`."*

## TL;DR

The handout is an **offline Minecraft 1.21.11 world** containing a ~5.5-million-block
redstone machine implementing the **Lights Out** puzzle. There is no text, source, or
command block anywhere — the flag must be *computed* by running the machine.

The intended object is a 256×256 GF(2) "toggle matrix" `A` (which of 256 levers flips
which of 256 light-bulbs), the displayed board `c` (129 of 256 bulbs lit), and a
solution `x` to `A*x = c` whose 256 bits are the flag's 32 ASCII bytes.

We solved it by **running the real game as an oracle**: a headless vanilla 1.21.11
server, driven entirely over RCON, presses levers and reads bulbs. From that we
black-box-extracted `A` and `c`. The twist — *"dropped my cube, wires all messed up"* —
is literal: the matrix is perfectly **17-regular** (every bulb is toggled by exactly 17
levers) **except one bulb whose wire fell off**, which made the displayed board
unsolvable by exactly one bit. Flipping that one bulb makes `A*x = c` solvable and the
unique printable solution is the flag.

## 1. Reconnaissance

`region/r.0.0.mca` (4.6 MB) parses to ~5.54M non-air blocks in a flat-void world:

| count | block | role |
|---|---|---|
| 5,470,777 | observer | the logic fabric (no dust/repeaters/comparators/torches/pistons) |
| 34,048 | white_concrete | structure |
| 32,896 | dropper | a wired-in checkerboard wall at x=331 (relays in the fabric) |
| 256 | lever @ (69,267,z) | **INPUT** (buttons), all off |
| 256 | redstone_lamp @ (71,267,z) | input indicator (`lit == lever`) |
| 256 | waxed_copper_bulb @ (71,268,z) | **OUTPUT** latches — the *lights*; **129 lit** = the board |

Cells are indexed by `z = 67..322`. Per cell: `lever  ->  lamp`; an observer at
`(72,267,z)` facing **west** watches the lamp (input tap); an observer at `(72,268,z)`
facing **east** drives the bulb (output tap). The bulb is a **latch** — it toggles `lit`
on each rising power edge.

## 2. Why static analysis fails

Observers are **edge-triggered** and emit a 2-game-tick pulse, so a *timeless* "XOR
over the observer graph" is the wrong abstraction — the result depends on **timing over
real ticks** (exactly why the author tells you to crank the tick rate). Every static
decode of the bulb pattern (ASCII/base64/rotations) and every naive GF(2) extraction
over the "watch" graph produced garbage or rank-0 systems in prior analysis. The robust
move is to **run the actual redstone** and treat the machine as a black box.

## 3. A real Minecraft server as a headless oracle

Rather than reimplement redstone timing (error-prone), we run the genuine engine:

- Vanilla **1.21.11** `server.jar` (DataVersion 4671 — *exact* match, no world upgrade)
  in a native-arm64 `eclipse-temurin:21-jdk` Docker container, world copied in,
  `enable-rcon=true`, `online-mode=false`, `max-tick-time=-1`.
- A tiny stdlib **RCON client** (`solve/server/rcon.py`). Gotcha: Minecraft's RCON
  closes the socket on *pipelined* or *empty* commands, so the client sends one command
  and reads fragments until the socket goes idle.
- A datapack with three functions: `read` (dump all 256 bulb `lit` bits into a storage
  NBT in one call), `setbase` (force the bulbs to a baseline — they're **unobserved**,
  so this is side-effect-free), `inputsoff` (reset all inputs).
- Tick control: `tick freeze` + `tick sprint N` (asynchronous, ~10k ticks/s; poll
  `tick query` for completion). The machine settles within ~40k ticks per press.

### The press mechanism (the make-or-break gate)

`setblock` of `lever[powered=true]` **does not work** — it updates the adjacent concrete
but not the lamp two blocks away, so the lamp never re-evaluates and the signal never
enters the fabric. The fix that is faithful *and* crosstalk-free: swap the concrete at
`(70,267,z)` for a `redstone_block`, which powers the lamp directly. Nothing observes
that concrete, and it lights only its own cell's lamp (verified). `press_off` restores
the concrete.

### Validation

- Pressing lever 67 deterministically toggles a fixed set of 18 bulbs.
- **Linearity:** `S(a,b) == S(a) XOR S(b)` for far and adjacent lever pairs  =>  the map is
  GF(2)-linear (for **sequential** presses — see §5).

## 4. Extracting the matrix

Column `i` of `A` = the set of bulbs toggled by pressing lever `z=67+i` alone. We use an
**accumulation** sweep (press levers cumulatively, one settle per column; column `i` =
the diff between consecutive settled boards), giving a clean 256×256 matrix in ~30 min.
Cross-checked against an independent per-column reset method — they match exactly. A
hand-rolled GF(2) Gaussian-elimination solver was separately unit-tested
(`solve/server/test_solver.py`) for full-rank recovery, rank-deficiency, and
inconsistency detection.

## 5. Sequential vs. simultaneous — a real subtlety

Pressing many levers *at the same time* and settling once gives a **non-linear** result
(concurrent observer pulses collide in shared wires). The machine is linear only when
buttons are pressed **one at a time, each allowed to settle** — which is precisely how
Lights Out is played, and the meaning of the tick-rate hint. The matrix, extracted one
lever at a time, is the correct linear operator; the final state of pressing a *set* is
`c XOR A*x` only for sequential play.

## 6. The "dropped cube": one wire fell off

Structure of the extracted `A`:

- **diagonal all-1** (each lever toggles its own bulb — classic Lights Out),
- **254 of 256 rows have weight exactly 17** (each bulb fed by exactly 17 levers),
- the only deviations: **bulb 213 has weight 16**, bulb 21 has weight 18 — a single
  displaced wire.

The board `c` (129 lit) is **not in the image of `A`** — `A*x = c` is *inconsistent*,
so the puzzle as displayed cannot be cleared. The left-null (cokernel) vector `w`
satisfies `w*c = 1`, and crucially `w_213 = 1`: the board is off by exactly the one bulb
whose wire dropped.

**Fix:** flip bulb 213 in `c`. Now `A*x = c'` is solvable. `A` has rank 255 / nullity 1,
so there are two solutions; the unique **printable** coset, read as lever `i  ->  z=67+i`,
MSB-first, z-ascending, 8 bits/byte, decodes to:

```
grey{addin_redstone_2_my_rEsumE}
```

(145 of the 256 levers are pressed.) Self-check: pressing those levers leaves the board
all-off except the single dropped-wire bulb — the signature of the one displaced
connection.

## 7. Flag

```
grey{addin_redstone_2_my_rEsumE}
```

— *"adding redstone to my résumé."* Note the two capital **E**s in `rEsumE` and the
digit **2** ("to").

## Key files (`solve/`)
- `server/rcon.py`, `server/oracle.py` — RCON client + machine driver
- `server/build_dp.py` — generates the read/setbase/inputsoff datapack
- `server/extract2.py`  ->  `server/A_columns.jsonl` — the extracted 256×256 matrix
- `server/baseline.txt` — the board `c`
- `server/solve.py`, `server/test_solver.py` — GF(2) solver (+ unit tests)
- `server/flag_x.json`, `server/FLAG.txt` — solution press-vector + flag
