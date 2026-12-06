# lights-out  ·  Rev

## Challenge
> "I wanted to demonstrate my implementation of Lights Out fully in Minecraft, but I accidentally dropped my cube and now the wires are all messed up :("
> Tip: if the game runs too slowly, /tick rate <large e.g. 4095>.

## Handout
```
handout/
├── data/
│   └── chunks.dat
├── region/
│   └── r.0.0.mca
└── level.dat
```

## Analysis
- Minecraft 1.21.11 world save. 6 block types: observer (~5.47M), white_concrete, dropper, lever ×256 (INPUT), redstone_lamp ×256 (OUTPUT), waxed_copper_bulb ×256 (DATA/latch, 129 lit).
- High tick-rate tip implies many sequential redstone ticks.
- The wires are scrambled ("dropped cube"): A is NOT the standard lights-out adjacency matrix.
- Circuit is a 256×256 GF(2) system: levers = input bits, lamps = output bits.

## Dead ends
- Standard lights-out adjacency matrix (5-point stencil) — every standard decode failed; A is scrambled by the "dropped cube" wiring.
- Pure static NBT analysis (parse mca/NBT to extract board state, solve directly) — structure too complex without simulation.
- GF(2) symbolic propagation solvers without a running sim (parity_sim, megasolve, rigorous) — tool-output channel went dark mid-session, results unreadable.
- Custom event-driven redstone sim (MASTER.py, BRUTE.py with facing-conv × edge-model × target sweep) — also blocked by dark tool-output channel.
