# Bejeweled — Game (500 pts)

**Flag:** `SEKAI{th3_l4st_d4nc3_By_eana}`

## Challenge

> The stage is yours. Clear the board before the final note fades.

```
socat -,raw,echo=0 tcp:bejeweled.chals.sekai.team:1337
```

Remote-only — no handout files. The entire challenge is played over a raw TCP socket.

## Recon

No handout directory at all. Two early GPT-driven attempts (`attempt-gpt-01`, `attempt-gpt-02`)
treated this as an offline challenge and were immediately blocked: there is no binary, no source,
and no captured game state. The only artifact is the live service at `bejeweled.chals.sekai.team:1337`.

Connecting with `socat -,raw,echo=0 tcp:…` reveals a full-screen ncurses-style Bejeweled (match-3)
TUI running in a remote PTY:

- **Terminal setup:** 80-col alt-screen; server advertises `ESC[?1003h ESC[?1006h` (SGR extended
  mouse tracking, any-event).
- **Layout:** a `[ Start ]` button; once clicked, a **12 rows × 7 cols board** of 7 gem glyphs
  (`♣ ● ♢ ♠ ▲ ♡ ◼`); left panel with `Time` (stopwatch, counts up), `Score`, `Level`,
  `(next: N)`, and `[ Quit ]`.
- **Board geometry** (reverse-engineered by reading pyte screen coordinates): gem at board position
  $(r, c)$ occupies screen cell $(\text{row} = 1+2r,\ \text{col} = 18+6c)$, 0-indexed; the
  corresponding mouse click target is $(\text{row}+1,\ \text{col}+1)$ (1-based SGR).
- **Input:** click gem A (server highlights it), then click an adjacent gem B to swap.
  Non-adjacent swaps are silently rejected (board unchanged) — no arbitrary-rearrange exploit exists.

All mechanics were measured over the wire with no source given:

| Mechanic | Measured value |
|---|---|
| Wall-clock deadline | 45 s (server prints "Time's up!" at expiry) |
| 3-gem match | 30 pts (~10 per gem) |
| Cascade bonus | substantially more; scales super-linearly |
| Level $N$ threshold | $\text{score} \geq 2500 \times (N-1)$ |
| Per-move pts | rises with level (level multiplier) |
| Win condition | reach Level 8 ($\text{score} \geq 17500$) within 45 s → "GAME CLEAR!" → flag |

Level 7 (`score >= 15000`) produces only a GAME OVER — the flag is behind Level 8 only.

## Vulnerability / key insight

This is a **score-attack game challenge**, not a memory corruption or cryptographic vulnerability.
The two-part insight that makes it solvable:

### 1. ANSI / SGR protocol parsing with a terminal emulator

The server communicates via ANSI escape sequences (colour, cursor movement, alt-screen, SGR mouse).
A naive byte-level reader misparses the screen. The correct technique is to feed the raw byte
stream into a **software terminal emulator** — specifically `pyte` (a Python VT100/VT220 emulator)
— and read the resulting `screen.display` grid as a 2-D array of characters. This gives an exact,
decoded snapshot of the board at any moment, decoupled from the raw escape-code representation.
The same approach applies to any CTF challenge that communicates over a remote PTY rather than a
structured protocol.

SGR (1006) mouse events are sent as `ESC[<0;col;rowM` (button-press) and `ESC[<0;col;rowm`
(button-release) where col and row are 1-based decimal. This is the only input channel; there is
no keyboard alternative.

### 2. Cascade-aware move selection instead of greedy match-count

A greedy solver (pick the swap that clears the most gems immediately) consistently stalls at around
level 4 (~8700 pts), far short of the 17500 needed. The critical upgrade is **cascade simulation**:

After a swap triggers an immediate match, the cleared cells become empty, gems above fall down by
gravity, and new matches may appear in the settled board — a cascade. Scoring is driven primarily
by cascades, not by the initial match size.

The solver simulates this chain reaction on the **known** board state. Cells that will be refilled
from off-screen are treated as `None` (unknown, never match), giving a **conservative lower bound**
on the cascade. The swap that maximises total cells cleared across all cascade steps is chosen.
This typically reaches Level 7–8 within the 45 s window. Because board initialisation is random,
some games do not produce enough cascade opportunities; the driver simply retries whole games until
one clears Level 8 (usually within 2–3 attempts).

**Response-driven pacing** (`drain()` — read until the socket is idle for ~15 ms) replaces fixed
`sleep()` calls, letting the bot run at ~9–10 moves per second regardless of network jitter.

## Exploitation

### Step 1 — connect and start the game

```python
g = Game()
g.drain(idle=0.1, maxt=2.0)   # receive the title/start screen
g.click(40, 13)                # click the [ Start ] button
g.drain(idle=0.15, maxt=2.0)  # wait for board to appear
```

`Game()` opens a raw TCP socket, creates a `pyte.Screen(80, 50)` and feeds all inbound bytes
through `pyte.ByteStream`. Every `drain()` call reads until the socket is idle for `idle` seconds
(board settled after animations) or `maxt` seconds have elapsed.

### Step 2 — read the board

```python
def board(self):
    disp = self.screen.display
    g = []
    for r in range(NR):      # NR=12
        sr = 1 + 2*r         # screen row of gem row r
        row = []
        for c in range(NC):  # NC=7
            sc = 18 + 6*c    # screen col of gem col c
            row.append(disp[sr][sc])
        g.append(row)
    return g
```

### Step 3 — pick the best cascade move

```python
mv = best_move_cascade(grid)
# mv = (r1, c1, r2, c2, total_cleared, cascade_steps)
```

`best_move_cascade` iterates over all adjacent swaps that produce an immediate match, simulates
the full cascade on a copy of the known board (replacing blanks with `None`), and returns the swap
with the highest `(total_cleared, steps, first_match_size)` tuple.

### Step 4 — send the swap

```python
g.click_gem(mv[0], mv[1])    # select gem A
g.click_gem(mv[2], mv[3])    # swap with adjacent gem B
g.drain(idle=IDLE, maxt=0.5) # wait for board to settle (IDLE = 15 ms)
```

`click_gem(r, c)` sends:
```
ESC[<0;{19+6c};{2+2r}M   # button-press at (col, row) 1-based
ESC[<0;{19+6c};{2+2r}m   # button-release
```

### Step 5 — detect GAME CLEAR

```python
def find_flag(self):
    txt = self.allbytes.decode("utf-8", "replace")
    m = re.search(r"(SEKAI\{[^}]*\})", txt)
    return m.group(1) if m else None
```

The flag appears as plain UTF-8 terminal text in the GAME CLEAR screen. Because `allbytes`
accumulates every byte received since connection, the flag is captured even if the terminal
emulator splits it across display rows.

### Step 6 — retry loop

```python
for i in range(6):
    fl = play_one_game()
    if fl:
        print(f"FLAG: {fl}")
        break
```

Board initialisation is server-side RNG. A game that starts with few cascade opportunities will
not reach Level 8 in time. The retry loop keeps reconnecting until one game clears.

### Final solve script

```python
# solve/attempt-claude-01/solve.py
#!/usr/bin/env python3
"""Final solver for SekaiCTF 2026 'Bejeweled' (game, 500pts)."""
import time, sys
from client import Game, NR, NC
from solver import best_move_cascade

IDLE = 0.015

def has_blank(grid):
    return any(ch in (" ", "") for row in grid for ch in row)

def play_one_game():
    g = Game()
    try:
        g.drain(idle=0.1, maxt=2.0)
        g.click(40, 13)                 # Start
        g.drain(idle=0.15, maxt=2.0)
        t0 = time.time()
        while time.time() - t0 < 50:
            fl = g.find_flag()
            if fl:
                return fl
            grid = g.board()
            if has_blank(grid):
                g.drain(idle=IDLE, maxt=0.3)
                grid = g.board()
            mv = best_move_cascade(grid)
            if mv is None:
                g.drain(idle=IDLE, maxt=0.3)
                grid = g.board()
                mv = best_move_cascade(grid)
                if mv is None:
                    if g.status().get("score") is None:
                        break
                    continue
            g.click_gem(mv[0], mv[1])
            g.click_gem(mv[2], mv[3])
            g.drain(idle=IDLE, maxt=0.5)
        g.drain(idle=0.2, maxt=2.0)
        return g.find_flag()
    finally:
        g.close()

def main():
    attempts = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    for i in range(attempts):
        fl = play_one_game()
        if fl:
            print(f"FLAG: {fl}")
            return 0
        print(f"[attempt {i+1}] no clear, retrying", file=sys.stderr)
    print("FAILED to clear", file=sys.stderr)
    return 1

if __name__ == "__main__":
    sys.exit(main())
```

Run with:
```
pip install pyte
python3 solve.py          # up to 6 game attempts
python3 solve.py 12       # allow more retries on a bad-RNG day
```

## Flag + lesson

`SEKAI{th3_l4st_d4nc3_By_eana}`

(Leet: "the last dance By eana" — the song title embedded in the Project SEKAI theme of the CTF.)

**Why it worked:** the SGR mouse protocol and ANSI escape sequences over a raw TCP socket are
fully parseable with a software terminal emulator (`pyte`); there is no need for a real PTY or an
X server. Once the board state is cleanly decoded, cascade simulation turns a greedy match-3 bot
(stalls at Level 4) into a Level 8 solver by choosing swaps that trigger the longest chain
reactions among known gems. The **response-driven drain** pattern (idle-socket detection instead
of `sleep()`) is the key to hitting ~10 moves/s within the 45 s deadline.

**Reusable techniques:**
- Feed raw ANSI streams into `pyte` to get a clean 2-D character grid — works for any remote PTY
  challenge.
- SGR 1006 mouse: `ESC[<btn;col;rowM` / `ESC[<btn;col;rowm` — the standard mouse-click encoding
  for ncurses apps.
- For score-attack games with gravity: cascade simulation on a "known-gems-only" board gives a
  conservative lower bound that still outperforms greedy by a large margin.
- Retry-on-bad-RNG: when the win condition depends on lucky board initialisation, a tight retry
  loop (reconnect + full replay) is cheaper than trying to recover from a bad board mid-game.
