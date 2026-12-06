# Training Shooting Flags  ·  Misc

## Challenge
> After our GreyArmy's Shooting Formation got discovered, it's back to basics. This time, our commanding officer is deadset on making sure our formation is right before revealing any part of it. We are in full training mode!
>
> Hint: knowledge on GreyMecha/Army will help. You don't need the board to solve the challenge.

## Handout
```
handout/
└── main.bit
```

## Analysis
- Offline challenge — no remote service; analyze handout only.
- `main.bit` is a 582 KB Lattice ECP5 bitstream (`Part: LFE5U-25F-6CABGA256`).
- Structure follows 2025 shooting_flags: `reg[7:0] flag[25]` ROM, displayed over 8 LEDs as `rotl(flag[i], i%8)` gated on `got_commanding_officer`.
- Calib-gate cracker (graph.py + solve_v2.py) confirmed: `out_b(i)=flag[i][(b-i)%8]`, i.e. `flag[i][j]=out_{(i+j)%8}(i)`.
- Final solve via rederive.py: corrected FX/L6 mux model + structural counter address-map (unique +1 mod 25) + grey{}/printable oracle → unique flag reproduced byte-for-byte.

## Dead ends
- calib→main INIT bridge (solve_rom.py): calib and main are DIFFERENT designs with different P&R; the bridge premise is false.
- Cheap/flexible bitplane reads (romsearch, romsearch2): 0 hits — ROM is bit-sliced with 5-bit address decode (F5MUX), not a clean 4-bit LUT index.
- Pure-text logic-graph evaluator without pytrellis routing DB: .config arcs use general routing-fabric wire names, can't rebuild netlist without the DB.
- vectorD_main.py "13-FF clock-net" heuristic: fragile on the full-board build (extra DCS/ECLKBUF/SIOLOGIC); gives 0 valid candidates on main.
- `TEA{n19383+4_68;C7s4349@}` — stale wrong artifact from a broken-I/O session; disavowed.
- Nuclear multi-agent workflow (5 agents, ~46 min): all agents completed without calling StructuredOutput due to harness schema-handoff failure; no flag decided from that run.
