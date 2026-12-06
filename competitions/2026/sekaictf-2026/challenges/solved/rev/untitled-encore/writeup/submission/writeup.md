# Untitled Encore — Reverse Engineering

**Flag:** `SEKAI{eBPF_my_B3l0v3d}`

## 1. Solve script

`writeup/submission/solve/solve.py` — maps the PE into Unicorn, stubs CRT imports, and
emulates `fcn.140009d30` on the Z3-derived chart to extract the flag directly.

Supporting script: `writeup/submission/solve/derive_chart.py` — encodes both constraint
layers (parse-layer rolling accumulators + custom VM `0x44` note checks) into Z3 and
enumerates satisfying 40-byte charts.

## 2. TL;DR (≤100 words)

`untitled-encore.exe` takes a 40-byte rhythm-game chart via `--check-chart`. The checker
applies two layers: a parse layer (four 32-bit rolling accumulators + lane/kind sums must
match magic constants) and a custom bytecode interpreter that treats the same bytes as
position-XOR-encrypted opcodes. A Linux eBPF ELF is embedded in `.rdata` and run through a
host-side eBPF emulator. Both constraint sets were modelled jointly in Z3 to derive a valid
chart (`derive_chart.py`), then `solve.py` emulated the full checker in Unicorn (stubbing
CRT calls) to extract the flag.

## 3. Model + time

Model: **gpt-5.5** (OpenAI Codex, `reasoning_effort: xhigh`), autonomous Codex session
`attempt-codex-01`. Wall-clock time: approximately 2–3 hours (single-session Codex run on
2026-06-27; inferred from one attempt folder and session timestamp).

## 4. Steering / prompts

None — fully autonomous. The Codex session was launched by `toolkit/solve-wave` with the
standard harness prompt. No human steering during the solve; the operator confirmed the flag
on the live rCTF platform after the session self-verified.
