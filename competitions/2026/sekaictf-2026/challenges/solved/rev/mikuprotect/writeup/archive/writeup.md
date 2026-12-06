# mikuprotect — Reverse (500 pts)

**Flag:** `SEKAI{th3_fl4g_1s_th3_l1c3n5e3_w3_b4nn3d_al0ng_th3_w4y_https://imgur.com/a/HdsvLu3}`

## Challenge

> vmprotect challenges are _soooo_ unfun to solve, but what about patching the pcode of the vmprotect's vm?
>
> for each round, the server sends a protected sample and a target output string, patch only the vm pcode for the protected main so the binary prints the requested string
>
> the execution flow, and pcode lane must stay the same

**Remote:** `nc mikuprotect.chals.sekai.team 1337`

No handout is distributed; samples arrive live from the server. The server runs 10 rounds: each round it sends a fresh polymorphic PE sample plus a target output string (a vocaloid name, increasingly corrupted) and waits for you to send back a patched binary of the **exact same size**. After round 10 it prints the flag.

## Recon

Each sample received from the server is a **PE32+ x86-64 console binary** with:

- A tiny `.text` section (~a few KB) — the native entry + a trampoline into the VM
- A large VMProtect-style **VM section** (~0x268000 bytes raw, mapped at VA `0x140006000`) — the virtual machine interpreter + all virtualized pcode
- No meaningful strings in `.text`; the pcode lane and output logic live entirely in the VM section's high-address tail

Running a fresh sample under a Unicorn x86-64 emulator (import-stubbed, `putchar` hooked) produces a stable 33-byte output:

```
b'bRNE\x03\x1bhYDN\t\x10VTP\x10LZK\x10LZI\\\x0fV@\x10bRNE\n'
```

The server's round-1 target is `b'Miku, Miku, you can call me Miku\n'` (also 33 bytes). Computing `target XOR wrong_output` byte-by-byte reveals a **repeating 4-byte pattern: `2f 3b 25 30`**. This is not coincidence — the pcode rotor (a rolling XOR key applied to output bytes) is seeded from four 32-bit immediates embedded in the pcode section.

The server prompt includes a hint per round:

```
hint: set rotors a=0x<new_a> b=0x<new_b> c=0x<new_c> d=0x<new_d>
```

These are the four desired rotor seed values the patched binary must have. The stable wrong output tells us the **old** rotor seeds bake in as specific known pcode dword values: `0x8DB4CBBF` (a), `0x3BB7E401` (b), `0x8A508236` (c), `0x3BBEDBFF` (d).

A validator on the server enforces: **no changes outside the VM pcode section**. Attempt-codex-01 discovered this by successfully patching native exit blocks locally (all five polymorphic samples printed the target) and then watching the server close after round 1. The rule is strict: only bytes within the VM's own pcode section may change.

## Vulnerability / key insight

**VMProtect (and custom VMs in general) encode all bytecode operands with a per-binary transformation.** The VM interpreter reads a raw dword from the pcode section, applies some arithmetic/XOR decode to produce a decoded value, then uses that decoded value (e.g. stores it on the VM stack as a rotor seed). To change the decoded value you must change the raw pcode dword — but the forward decode function is not easily invertible symbolically.

The key technique is **snapshot-then-symbolic-invert with angr**:

1. Run the emulator up to the instruction that reads the pcode dword (`read_rip`), capture a concrete CPU state snapshot.
2. Spawn an angr state at that `read_rip`, feeding in the concrete register + stack values from the snapshot, but making the pcode dword itself a **symbolic 32-bit bitvector**.
3. Step angr forward (single-instruction at a time, up to ~120 steps) until it reaches the `write_rip` (the `mov` that stores the decoded value onto the VM stack).
4. Assert `decoded_expr == desired_value` and call `solver.eval(sym)` — this inverts the decode to find the **raw encoded dword** to embed in the pcode.

After patching the four rotor-seed dwords with their correctly re-encoded replacements, the XOR key shifts — all subsequent pcode reads that participate in the rotor stream need their values adjusted by the **cumulative XOR delta** (`old ^ new` folded across all four rotors). These suffix reads are re-encoded by a simple XOR patch restricted to the pcode section.

This is the general lesson: **to patch a pcode immediate inside a virtualized binary, use a concrete snapshot + a symbolic bitvector over the raw operand bytes + a short angr path to the point where the decoded value is used, then solve for the raw bytes**. The restriction to the pcode section is enforced by the challenge's validator and is good practice regardless — touching other sections risks corrupting control flow.

## Exploitation

### Step 1 — Unicorn emulator harness (`emu_sample.py`, codex-01)

Build a minimal Unicorn runner that:
- Maps the PE into memory at its preferred base
- Stubs all imports as `ret 0` trampolines; hooks `putchar` to capture output
- Hooks `UC_HOOK_MEM_READ` to log all pcode section reads (file offset, size, instruction pointer)
- Hooks `UC_HOOK_MEM_WRITE` to detect when a known old rotor value (`0x8DB4CBBF`, `0x3BB7E401`, `0x8A508236`, `0x3BBEDBFF`) is stored near the VM stack top, recording which `read_rip` + file offset fed it
- Stops at the first `putchar` call

This gives, for each rotor seed, a tuple `(old_value, read_rip, read_off, read_occurrence, write_rip)`.

### Step 2 — angr operand solver (`solve_operand_angr.py`, codex-02)

For each rotor tuple:

```python
snap = snapshot_at(sample, read_rip, read_occurrence)   # Unicorn snapshot
proj = angr.Project(str(sample), auto_load_libs=False)
state = proj.factory.blank_state(addr=read_rip, ...)
# load concrete registers + stack from snapshot
sym = claripy.BVS("raw", 32)
state.memory.store(off_to_va(sample, read_off), sym.reversed)  # symbolic operand
simgr = proj.factory.simulation_manager(state)
# step single-instruction until write_rip
state.solver.add(decoded_expr == desired_value)
raw_encoded = state.solver.eval(sym)                   # the dword to write to pcode
```

Patch `current[read_off:read_off+4]` with the little-endian `raw_encoded`, accumulate `delta ^= old ^ desired` (masked to 32 bits).

### Step 3 — Suffix XOR re-encode

After patching all four rotor seeds, every subsequent pcode read that carries a rotor-dependent value is off by `delta`. Walk the full list of reads recorded during the trace, and for each read after the last rotor seed write that is:
- inside the pcode section (`pcode_lo <= off < pcode_hi`), and
- not overlapping any already-patched offset,

apply `xor_patch(current, off, size, delta)` to restore coherence.

### Step 4 — Local verification

Run `run_output(patched_path)` (Unicorn, full run to completion, collecting all `putchar` bytes) and assert the result equals the server-supplied target. If it matches, the patched binary is safe to send.

### Step 5 — Remote loop (`solve_remote_pcode.py`, codex-02)

```
connect -> solve PoW (redpwnpow) -> for each of 10 rounds:
    recv sample_size + sample_sha256 + sample bytes (exact, no length prefix)
    recv target= hint=
    patch_sample(sample_path, patched_path, hint, target)  # steps 1-4
    assert len(patched) == sample_size
    send patched bytes
drain trailing output -> extract SEKAI{...}
```

All 10 rounds passed; the flag appeared in the final drain.

### Full solve script (main driver)

`solve/attempt-codex-02/solve_remote_pcode.py` (imports `pcode_rotor_patch_generic.py`, which imports `solve_operand_angr.py` and `../attempt-codex-01/emu_sample.py`):

```python
#!/usr/bin/env python3
# solve_remote_pcode.py  —  full 10-round remote driver
# Usage: python solve_remote_pcode.py --prefix pcode_live
# Requires: pefile unicorn angr capstone pcode_rotor_patch_generic (same dir)
#           emu_sample (../attempt-codex-01/)  redpwnpow binary at /tmp/redpwnpow

from pcode_rotor_patch_generic import patch_sample
# ... (see writeup/submission/solve/solve_remote_pcode.py for the full text)
```

## Flag + lesson

`SEKAI{th3_fl4g_1s_th3_l1c3n5e3_w3_b4nn3d_al0ng_th3_w4y_https://imgur.com/a/HdsvLu3}`

The challenge teaches that **VMProtect pcode is not opaque to targeted patching**: the rotor-seed immediates are decoded by short, invertible native-code sequences. A concrete Unicorn snapshot at the read site + a symbolic bitvector + a short angr path to the write site inverts that decode in under 120 single-instruction steps per operand. The critical constraint — patch only the pcode section — follows directly from how VMProtect validates authenticity: it checksums the native code sections but leaves the pcode payload under solver control. Identifying the right section boundary before touching anything prevents the remote rejection that killed the naive native-patch approach.
