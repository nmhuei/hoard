#!/usr/bin/env python3
"""Final solver for SekaiCTF 2026 'Bejeweled' (game, 500pts).

The remote (bejeweled.chals.sekai.team:1337) is a mouse-driven TUI Bejeweled:
  - 12x7 board, 7 gem types, SGR mouse input (click gem A then adjacent gem B to swap).
  - Real-time 45s deadline ("the final note fades"). Score-attack.
  - Level N reached at score >= 2500*(N-1); points scale up with level.
  - Reaching LEVEL 8 (score >= 17500) before 45s -> "GAME CLEAR!" reveals the flag.

Strategy: parse the screen with a terminal emulator (pyte), pick swaps that maximise the
guaranteed cascade (chain-reaction) length among known gems, play as fast as the server
renders. Retry whole games until one clears level 8.
"""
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
                        break          # game-over (or clear) screen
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
