# spidr  (Rev — 100)

**Flag:** `grey{4022823573008984730}`

## 1. Solve script
- `solve.py` — primary solver: disassembles `chal`, parses all 100 control-flow-flattened VM functions, follows the chained calls from `tjlfs` to recover the ordered 9900-op list, inverts it from the target, recovers the input, and self-checks `forward(x) == target`.
- `solve_vm.py` — independent re-implementation (separate disassembly parse + inverse + forward round-trip) that reproduces the same `x`, used to cross-verify the result.

## 2. TL;DR — vulnerability & solution
`main` reads one unsigned 64-bit integer, runs it through `tjlfs` — the head of a chain of 100 control-flow-flattened state-machine VM functions — then compares to `0x67696d65666c6167` ("gimeflag"); on a match it prints `grey{<your input>}`. Each VM applies one invertible 64-bit op (`imul` by an odd const, `add`, `xor`, `sub`=c−x), 9900 total, so the whole transform is a bijection with a unique preimage. The solve parses every state transition, builds the op list, inverts it from the target, and recovers `x = 4022823573008984730`. `spidr.png` is a red herring.

## 3. Model & time
Solved with **Claude Opus** — roughly **1–2 hours** of productive solve time.

## 4. Steering / prompts (chain-of-thought)
- "It's not stripped and there's a `spidr.png` — but check whether the binary ever opens the PNG before chasing it." (Confirmed the image is decoy theme art.)
- "Read `main` first: what exactly is compared, and what gets printed on success?" (Found it prints the *raw input*, so solving = invert the transform.)
- After two wrong integers: "You modeled `tjlfs` in isolation — those `_Z5…Py` functions aren't decoys, follow the terminal `call` chain through all 100." (The unlock: 9900 ops, not just `tjlfs`'s.)
- "Watch operand order — is `sub` `x−c` or `c−x`? Get every inverse exact and assert `forward(x)==target`."
- "Don't trust one parse — re-implement the disassembly/inverse independently and confirm the same `x`, then round-trip on the real amd64 binary."
