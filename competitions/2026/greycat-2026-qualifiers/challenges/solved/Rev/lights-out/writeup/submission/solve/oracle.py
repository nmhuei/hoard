#!/usr/bin/env python3
"""Oracle driver for the lights-out MC machine over RCON.

Cells indexed by z = 67..322 (256 cells). lever/lamp/bulb at:
  lever  (69,267,z)  wall lever facing west, powered toggles input
  lamp   (71,267,z)  redstone_lamp, lit==powered
  bulb   (71,268,z)  waxed_copper_bulb, lit latch = OUTPUT
"""
import re, sys, time
from rcon import connect

ZS = list(range(67, 323))
Z_INDEX = {z: i for i, z in enumerate(ZS)}
KV = re.compile(r"b(\d+):\s*(\d)b")


class Oracle:
    def __init__(self):
        self.r = connect()

    def cmd(self, c, **kw):
        return self.r.cmd(c, **kw)

    # ---- tick control ----
    def freeze(self):
        return self.cmd("tick freeze")

    def sprint(self, n):
        # run n ticks as fast as possible, then return to frozen/normal (ASYNC)
        return self.cmd(f"tick sprint {n}", first_timeout=600)

    def sprinting(self):
        return "sprinting" in self.cmd("tick query")

    def sprint_wait(self, n, poll=0.25, maxwait=600):
        """Send a sprint and block until it actually completes."""
        self.sprint(n)
        t0 = time.time()
        while self.sprinting():
            if time.time() - t0 > maxwait:
                raise RuntimeError("sprint did not finish in time")
            time.sleep(poll)

    def step(self, n):
        return self.cmd(f"tick step {n}", first_timeout=600)

    # ---- inputs ----
    def lever(self, z, on):
        s = "true" if on else "false"
        return self.cmd(f"setblock 69 267 {z} minecraft:lever[face=wall,facing=west,powered={s}]")

    def levers_off(self):
        return self.cmd("function ctf:leversoff")

    # ---- outputs ----
    def read_board(self):
        self.cmd("function ctf:read")
        out = self.cmd("data get storage ctf:out")
        bits = {int(z): int(v) for z, v in KV.findall(out)}
        if len(bits) != 256:
            raise RuntimeError(f"read_board got {len(bits)} bits, expected 256:\n{out[:200]}")
        return [bits[z] for z in ZS]   # z-ascending list of 0/1

    def lamp_lit(self, z):
        return "Test passed" in self.cmd(
            f"execute if block 71 267 {z} minecraft:redstone_lamp[lit=true]")

    def settle_read(self, inc=40000, cap=600000):
        """Sprint in increments until two consecutive board reads match."""
        prev = None
        total = 0
        while total < cap:
            self.sprint_wait(inc)
            total += inc
            b = self.read_board()
            if b == prev:
                return b, total
            prev = b
        raise RuntimeError(f"did not settle within {cap} ticks")

    # ---- press model: concrete<->redstone_block at (70,267,z) ----
    def press_on(self, z):
        return self.cmd(f"setblock 70 267 {z} minecraft:redstone_block")

    def press_off(self, z):
        return self.cmd(f"setblock 70 267 {z} minecraft:white_concrete")

    def reset_baseline(self, inc=40000):
        """Inputs off -> adaptively settle until fabric quiescent -> force bulbs
        to baseline. Returns ticks spent settling."""
        self.cmd("function ctf:inputsoff")
        _, ticks = self.settle_read(inc=inc)   # quiescent when bulbs stop changing
        self.cmd("function ctf:setbase")
        return ticks


def bits_to_str(bits):
    return "".join("#" if b else "." for b in bits)


if __name__ == "__main__":
    o = Oracle()
    print("connected")
    base = o.read_board()
    print("lit count:", sum(base))
    print("baseline (z-asc):")
    print(bits_to_str(base))
    with open("baseline.txt", "w") as f:
        f.write(bits_to_str(base) + "\n")
        f.write("".join(str(b) for b in base) + "\n")
    known = "##.##.##.#.#....##..#..#.##..#.###...###...#..####...#.##..##.#.#.##.#.#.#.##.#.#..#..#...#...#####....#..#..#..##..##....###.###..#.#..#....########....###.##..##...##....##.####...##.##.######.##...##.#....##..#.###...##.##..#.#.##.##..#...#..#..##.####."
    got = bits_to_str(base)
    print("matches known NOTES pattern:", got == known)
    if got != known:
        diff = [i for i in range(256) if got[i] != known[i]]
        print("diff positions:", diff[:20], "..." if len(diff) > 20 else "", "count", len(diff))
