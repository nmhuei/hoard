---
title: "Training Shooting Flags — misc"
date: "2026-05-31"
---

# Training Shooting Flags · misc · 804 pts

**Flag:** `grey{lmao_imagine_revvin}`

> *"After our GreyArmy's Shooting Formation got discovered, it's back to basics. This time,
> our commanding officer is deadset on making sure our formation is right before revealing
> any part of it. We are in full training mode! Hint: knowledge on GreyMecha/Army will help.
> You don't need the board to solve the challenge."*
>
> Author: **hackin7** · 1000 pts · 0 solves

> **Solve provenance (read this first).** During the competition this was **solved by the
> operator using ChatGPT (OpenAI GPT)** — not by Claude. Claude Code (Opus) worked it
> locally across four rounds on 2026-05-30 but stayed **blocked**: its solver wrongly
> assumed the 2025 `TEA{` flag prefix as its format oracle and so only ever produced an
> unverified, wrong `TEA{…}` candidate. The accepted flag came from the ChatGPT session.
> **Post-competition (2026-05-31)** the solve was **independently re-derived end-to-end
> from the bitstream** in this workspace via `solve/rederive.py` (calib-gated, structurally
> pinned, unique solution, 32 bytes matching). The walkthrough below reflects that corrected
> and verified method.

## TL;DR

The handout is a **Lattice ECP5 FPGA bitstream** (`main.bit`, LFE5U-25F-6CABGA256) that
synthesizes a badge module from the 2025 GreyCat finals (`shooting_flags`), reused here with
a new flag. The module stores a **25-byte plaintext flag** in a distributed-LUT ROM and
rotates each byte left by `i % 8` as it drives 8 LEDs. "You don't need the board" — recover
the ROM statically.

yosys compiles the populated `flag[]` array into **LUT4 truth-table bits spread across ~68
logic tiles** (no block RAM). The flag is not byte-serial in the bitstream; it is
bit-sliced. Recovery reconstructs the combinational logic graph from the prjtrellis text
readout (`ecpunpack main.bit -> main.config`), finds the 5-bit address counter and the 8
display-output cones, evaluates each as a 32-entry truth table, then undoes the rotation
`rotl(flag[i], i%8)` with `ror`. **The flag format is `grey{…}` (not `TEA{`)**, and the
address-bit mapping is pinned *structurally* by requiring the counter FFs to form a clean
`+1 mod 25` counter — which leaves a unique printable solution.

## 1. Reconnaissance

**Handout:** `main.bit` (582,369 bytes). The header gives `Part: LFE5U-25F-6CABGA256` — a
Lattice ECP5 FPGA bitstream.

`ecpunpack --db <trellis-db> main.bit main.config` produces a ~3,800-line Project Trellis
text configuration:

- **273 `word SLICEx.Ky.INIT` lines** across ~68 PLC2 logic tiles — the LUT truth tables.
- **0 `.bram_init` blocks** — the flag is NOT in block RAM.
- **~1,554 `arc:` lines** — intra-tile routing (wire aliases).

A raw byte scan of `main.bit` does **not** reveal the flag: it is bit-sliced across LUT
INIT words, not stored contiguously. (An earlier analysis mistakenly latched onto a `TEA{`
substring and assumed the 2025 flag format — that was the wrong turn; the real flag is
`grey{…}`.)

The "GreyMecha/Army" hint points to the 2025 GreyCat finals challenge `shooting_flags`
(NUSGreyhats/greyctf25-challs-public, `finals/hardware/shooting_flags/`). The 2025 challenge
shipped a `shooting_flags.v` with an empty `flag` block (`// lmao no flag`); the 2026
challenge synthesizes the same module with the actual flag bytes populated. The RTL display
path is `shooting_flag <= rotl(flag[counter_display], counter_display % 8)` with
`counter_display` a 5-bit `+1 mod 25` counter, and `cats = got_commanding_officer ?
shooting_flag : shooting`.

## 2. Vulnerability / key insight

**Technique: static evaluation of a distributed-LUT ROM from an FPGA bitstream.**

When yosys synthesizes a populated Verilog memory (`reg [7:0] flag [25]`) for ECP5 with
`-nobram`, it emits the ROM as a **mux tree of LUT4 primitives**. Each LUT4 has a 16-bit
`INIT` truth table; pairs of LUT4s within one slice are joined by the slice's F5MUX
(`PFUMX`, `OFX0 = M0 ? F1 : F0`) and across slices by the L6MUX (`OFX1 = M1 ? FXB : FXA`,
where `FXA`/`FXB` are routed wires to neighbouring slices' OFX/F outputs). A 5-bit address
counter selects among the stages, one output bit per ROM column.

Key structural facts about ECP5 slices (the general technique):

- Each SLICE contains two LUT4s (K0/K1), inputs `{D,C,B,A}` with A as LSB. `INIT[i]` =
  output when inputs == `i`.
- FF Q-outputs are sequential leaves: fix them to a known address value and the
  combinational cone above evaluates by simple LUT lookups — no dynamic simulation needed.
- The wide ROM mux registers its result; deeper main paths register `OFX1` (e.g.
  `R2C11_SLICEA$OFX1`). Reading `FXA`/`FXB` as the correct routed cross-slice wires is what
  the old `TEA{`-assuming search wrapper got wrong.

The rotation `rotl(flag[i], i%8)` is applied at the D-input of the `shooting_flag` register,
so the ROM combinational cone outputs `rotl(flag[i], i%8)`. Recover with:

```
out_b(i) = combinational cone driving shooting_flag[b] when cd = i
         = flag[i][ (b - (i mod 8)) mod 8 ]          # rotl by i%8

flag[i] = ror( displayed[i], i % 8 )
```

**Pinning the address map without guessing the flag.** There are `5! * 2^5 = 3,840`
candidate address-bit (permutation, polarity) mappings. The robust, non-circular way to fix
it: the 5 counter FFs' next-state functions must implement a clean **`+1 mod 25`** counter.
Exactly one mapping satisfies that — `perm=(0,4,2,3,1), pol=(0,0,0,0,0)`. Under that map the
`grey{…}` + all-printable + contains-`}` oracle forces each of the 8 display bits to a single
FF (no remaining freedom) -> a **unique** flag. Nothing about the expected output bytes is
fed in; they fall out of the simulation.

## 3. Exploitation

### Step 1 — Extract the text configuration
```
ecpunpack --db <trellis-db> handout/main.bit solve/main.config
grep -c '^\.bram_init' solve/main.config     # -> 0 (no block RAM)
grep -cE 'K[01]\.INIT'   solve/main.config    # -> 273
```

### Step 2 — Build a calibration oracle
Synthesize the same module with a KNOWN 25-byte sentinel (`TEA{CALIBRATE_SENTINEL_9}`) to get
a reference design whose output is fully known. This is the **validation gate**: any decoder
that fails to reproduce the sentinel from `calib.config` cannot be trusted on `main.config`.
calib and main are DIFFERENT placed designs (different tile coordinates/fanout), so the
oracle validates the *structural decoder*, never tile coordinates.

### Step 3 — Recover ECP5 netlists (prjtrellis `ecp_vlog`)
`ecp_vlog.py` reads a `.config` and emits a structural Verilog netlist with globally-unique
wire names and explicit LUT init params, so cross-tile wire globalisation is already done.
Outputs: `work/main_recovered.v`, `work/calib_recovered.v`.

### Step 4 — Evaluate structurally (`solve/graph.py`)
`graph.py` is the pure-Python ECP5 slice evaluator: it parses the netlist into a cell graph
(LUT4 + PFUMX `OFX0` + L6MUX `OFX1` reading `FXA`/`FXB` as routed wires + CCU2C carry; FF Qs
as leaves), then:
1. finds all FF Q-outputs;
2. computes each FF D-cone's transitive FF dependencies -> the 5 self-contained counter FFs
   vs. the 8 display FFs (cone depends only on counter FFs);
3. evaluates each display-FF D-input as a 32-entry truth table over the 5 counter bits.

### Step 5 — Pin the map, validate on calib, extract from main (`solve/rederive.py`)
`rederive.py` is the **verified end-to-end driver**:
- **calib gate:** reproduces `TEA{CALIBRATE_SENTINEL_9}` from `calib_recovered.v` — PASS.
- **structural address map (main):** finds the unique `(perm,pol)` making the counter FFs a
  clean `+1 mod 25` counter -> `perm=(0,4,2,3,1), pol=(0,0,0,0,0)`.
- **unique oracle solution:** under that map, `grey{…}`/printable forces one bit-assignment;
  `# consistent printable-flag solutions: 1`.
- dumps the 32 displayed bytes and `ror(i%8)`-decodes them.

Verified run output:
```
==== CALIB GATE ====
calib recovered: TEA{CALIBRATE_SENTINEL_9}
CALIB GATE: PASS

==== MAIN: work/main_recovered.v ====
# consistent printable-flag solutions: 1
orient=rotl perm=(0, 4, 2, 3, 1) pol=(0, 0, 0, 0, 0)
displayed bytes (hex): 67 e4 95 cb b7 8d 5b b0 6f be a5 6b 16 ec 5a 37
                       65 be c9 2b 67 ce 5a 37 7d f2 e5 cb 97 2f 5e bc
ror(i%8) recovered  : grey{lmao_imagine_revvin}
flag                : grey{lmao_imagine_revvin}
MAIN 32-byte stream matches expected byte-for-byte: True
```

The trailing bytes after `}` decode to padding (`yyyyyyy`), so the submitted flag is
`grey{lmao_imagine_revvin}`.

## 4. Flag & lesson

```
grey{lmao_imagine_revvin}
```

The flag was embedded verbatim in the FPGA bitstream as synthesized LUT truth tables — not as
a contiguous byte string but as ~200 individual bits spread across ~68 logic tiles. A **small
synchronous ROM** synthesized by yosys for ECP5 (`synth_ecp5 -nobram`) becomes a mux tree of
LUT4 pairs joined by F5MUX/L6MUX, each holding truth-table slices of one address range.
Recovery: (a) dump the text config with `ecpunpack`; (b) reconstruct the combinational graph
from `arc:` aliases through `INIT` words; (c) identify the 5 counter FFs vs. the 8 display FFs
by dependency structure; (d) invert `rotl(flag[i], i%8)`.

**Reusable lesson + the trap that cost us the live solve:** pin the address-bit ordering
ambiguity *structurally* (require the counter FFs to form a clean `+1 mod N` counter), and use
the **correct flag format** as the oracle. Our blocked local attempt assumed the legacy `TEA{`
prefix from the 2025 reuse and searched for a `TEA{…}` flag — a false oracle that produced a
plausible-but-wrong candidate. The real format was `grey{…}`. Always re-derive the format
oracle from the current challenge, and validate the whole decoder against a known sentinel
build before trusting the extraction.

## Key files (`solve/`)
- `rederive.py` — **the verified end-to-end solver** (calib gate -> structural counter map ->
  unique oracle solution -> 32-byte dump -> `ror` decode -> byte-for-byte check).
- `recover_training_shooting_flags.py` — minimal final-step snippet (`ror(byte, i%8)` on the
  32 flag-branch bytes -> flag).
- `graph.py` — the structural ECP5 slice evaluator library (correct as-is; used by `rederive.py`).
- `main.config` — prjtrellis text readout of `main.bit` (273 INITs, 0 BRAM).
- `calib/calib.v`, `calib/calib.config` — oracle build with known sentinel.
- `work/main_recovered.v`, `work/calib_recovered.v` — `ecp_vlog` structural netlists.
- `solve.py`, `solve_vectorD.py` — **superseded** earlier solvers (hardcoded the wrong `TEA{`
  format oracle); kept for reference only.
- `orig2025/shooting_flags_distrib.v` — the 2025 circuit source (confirms the RTL).
