# Training Shooting Flags  (Misc — 804)

**Flag:** `grey{lmao_imagine_revvin}`

## 1. Solve script
- `rederive.py` — **the full, independently-verified end-to-end derivation.** Loads the recovered ECP5 netlist (from `main.bit`/`main.config`), gates on the calib sentinel (reproduces `TEA{CALIBRATE_SENTINEL_9}`), structurally pins main's 5-bit address map by finding the unique `(perm,pol)` that makes the counter FFs a clean +1-mod-25 counter (`perm=(0,4,2,3,1)`), then the `grey{…}`/printable oracle forces a **unique** bit-assignment → the 32 displayed bytes come *out of the simulation* (not fed in), and `ror(byte,i%8)` decodes them. Verified output: byte-stream matches expected exactly, flag `grey{lmao_imagine_revvin}`, calib gate PASS.
- `recover_training_shooting_flags.py` — minimal final-step snippet: applies `ror(byte, i%8)` to the 32 flag-branch bytes → `grey{lmao_imagine_revvin}` (trailing `yyyyyyy` is post-`}` ROM padding).
- `graph.py` — the ECP5 slice evaluator library (LUT4 + PFUMX `OFX0=M0?F1:F0` + L6MUX `OFX1=M1?FXB:FXA`, reading FXA/FXB as routed cross-slice wires; CCU2C carry). Correct as-is — `rederive.py` uses it directly.
- `solve.py` / `solve_vectorD.py` — earlier Claude solvers. **Superseded:** their search wrapper assumed the legacy `TEA{` prefix oracle and produced a wrong `TEA{…}` candidate; kept for reference only.

## 2. TL;DR — vulnerability & solution
The handout is a Lattice ECP5 FPGA bitstream. yosys (`synth_ecp5 -nobram`) compiled the flag into a distributed-LUT mux-tree (bit-sliced across ~68 tiles, no block RAM), and the badge rotates each byte left by `i % 8` driving 8 LEDs. `ecpunpack` dumps a text config; reconstruct the combinational graph, find the 5-bit address counter and 8 display cones, evaluate each as a 32-entry truth table, then `ror(byte, i % 8)` to undo the rotation. The decisive detail is the **L6/FX mux orientation** — correct FX input order makes the flag branch emit the byte stream that decodes to the flag.

## 3. Model & time
Solved with **ChatGPT (GPT)** — ~2 hours total (exact wall-clock not logged).

## 4. Steering / prompts (chain-of-thought)
The key correction was the **L6/FX mux orientation** — the earlier model was close but had the `FX*` mux inputs swapped. With the corrected interpretation:
```text
FXA = M1 ? F0 : F2
FXB = M3 ? F1 : F5
FXC = M5 ? F4 : F6
FXD = M7 ? F3 : F7
```
the flag branch simulates to the displayed byte stream:
```text
67 e4 95 cb b7 8d 5b b0 6f be a5 6b 16 ec 5a 37
65 be c9 2b 67 ce 5a 37 7d f2 e5 cb 97 2f 5e bc
```
and undoing the `shooting_flags` transform `flag[i] = ror(displayed[i], i % 8)` gives `grey{lmao_imagine_revvin}yyyyyyy` → `grey{lmao_imagine_revvin}`.

Consistency checks that validated it before trusting the flag branch:
- The non-flag branch simulates to the expected legacy shooting pattern `05 0a 14 28 50 a0 41 82 ...`, validating LED bit order, FF reset, and clock-domain assumptions.
- LED sites traced from the old pinout to the eight physical outputs C3/D3/C4/D4/C5/D5/C6/D6.
- `cats = got_commanding_officer ? shooting_flag : shooting`, matching the old public module's rotate-left-by-`counter_display % 8` display.
