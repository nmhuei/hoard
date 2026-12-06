# Untitled Encore — Reverse Engineering (100 pts)

**Flag:** `SEKAI{eBPF_my_B3l0v3d}`

## Challenge

> Yes, you can no longer make PJSK content with Sonolus.
>
> No, I will not ask you to play with Sonolus...

Handout: `rev_untitled-encore.tar.gz` containing `untitled-encore.exe` — a 64-bit Windows PE
(no source). No remote service. The title riffs on the Project Sekai / Sonolus rhythm-game
ecosystem.

## Recon

```
untitled-encore.exe: PE32+ executable (console) x86-64, for MS Windows
```

Running the binary with no args opens an `UntitledEncoreWindow` Win32 window. Passing
`--check-chart <file>` triggers the interesting code path: the binary expects a 40-byte
"chart" (20 two-byte notes) and either prints a result or aborts.

Ghidra decompilation of `main` (at `0x140001000`) reveals two key branches:

1. **`fcn.1400031f0` — the parse-layer checker.** Iterates all 20 notes. Each note is two
   bytes: byte 0 packs `lane[2:0]`, `kind[4:3]`, `flick[5]`, a parity bit, and a top bit;
   byte 1 is a raw value $b \in [3, 16]$. The function maintains four 32-bit rolling
   accumulators (`off0`–`offC`) updated with multiplications, XORs, and 32-bit left-rotates
   keyed on note fields. It also maintains five `lane_sum` and three `kind_sum` 16-bit
   accumulators. All eight final values are compared against hardcoded magic constants; a
   mismatch calls `fcn.1400062a0` (abort). The chart is also serialized into a structured
   vector for the next layer.

2. **`fcn.140009d30` — the VM layer.** After the parse check, this function allocates 3000
   bytes of memory and copies in a blob from `.rdata` at `0x14000e700`. That address holds
   an **ELF64 relocatable object** (magic `\x7fELF`) for `Machine: Linux BPF` (eBPF). The
   function also runs a second, custom bytecode interpreter over the same 40-byte chart
   buffer, treating it as a sequence of 10 encrypted 4-byte VM instructions. If all checks
   pass, it calls `fcn.140003a10` which decrypts and produces the flag string; if anything
   fails, it calls abort.

### The eBPF embed

Extracting the 3000-byte blob:

```python
import pefile
pe = pefile.PE("untitled-encore.exe")
data = open("untitled-encore.exe", "rb").read()
off = pe.get_offset_from_rva(0x14000e700 - 0x140000000)
open("embedded.elf", "wb").write(data[off:off+3000])
```

`file embedded.elf` → `ELF 64-bit LSB relocatable, eBPF, version 1 (SYSV), stripped`

`llvm-objdump -d embedded.elf` produces 278 eBPF instructions in `.text` and a 428-byte
`.rodata` section. The eBPF is never actually loaded into the kernel; the Windows binary
interprets it with a hand-rolled eBPF emulator (`fcn.1400085c0`) that implements the standard
eBPF register set (r0–r9, 64-bit), load/store, ALU, and branch opcodes.

The eBPF program's register convention on entry:
- `r1` = pointer to `.rodata` payload
- `r2` = scratch buffer
- `r3` = pointer to the chart byte array
- `r4` = chart length (must be 84 = `0x54`)
- `r5` = also 84 (size sentinel)

The `.text` decrypts each 4-byte group of the chart with position-keyed XOR masks (e.g.
byte 0 of group $i$: `byte ^ ((i \cdot 17 + 163) \bmod 256)`) then dispatches on the
resulting opcode:

| Opcode | Meaning |
|--------|---------|
| `0x21` | Header check — verify a `.rodata` byte equals an expected value; update state `st` |
| `0x44` | Note check — compute a keyed hash of one chart note; compare and update `st` |
| `0x62` | Build first digest half from note fields and current `st` |
| `0x8b` | Build second digest half |
| `0xf0` | Exit success |

The chart bytes are therefore simultaneously the note fields AND a stream of encrypted eBPF
VM commands — a double-duty encoding that is the key puzzle twist.

### Custom VM interpreter in `fcn.140005ab0`

In parallel, a second custom interpreter reads the same chart again, applies the same 4-byte
decryption, and processes opcode groups `0x21`/`0x44`/`0x62`/`0x8b`/`0xf0`. For `0x44`
instructions it performs:

$$t = (b_1 \cdot 31 + b_0 \cdot 17 + st + idx \cdot 73) \bmod 65536$$

$$\text{check} = \bigl(\lfloor t/256 \rfloor \oplus t\bigr) \bmod 256$$

where $b_0, b_1$ are the note's two bytes and $st$ is the running 32-bit state. It asserts
`check` equals the operand $b$ in the instruction word. The 20 sequential `0x44` checks
therefore constrain every note's two bytes precisely.

## Vulnerability / key insight

There is no vulnerability in the traditional sense — the challenge is a multi-layer
constraint-satisfaction problem. The key insight is recognising the **dual role** of the chart:

1. The same 40 bytes satisfy the parse-layer equations (four 32-bit magic values, five lane
   sums, three kind sums) — a system over $20 \times 4$ boolean/integer variables.
2. Those same bytes, when decrypted group-by-group, form a valid opcode stream for a second
   custom interpreter, where 20 sequential `0x44` instructions each impose an independent
   congruence on the corresponding note's bytes.

**General technique:** when a checker reads the same input at multiple layers with different
interpretations (format parser + bytecode interpreter), the set of valid inputs is the
intersection of both constraint sets. Z3 can model both layers jointly and find satisfying
assignments directly — no brute force required.

The eBPF wrapper (the extra layer of an actual Linux eBPF ELF embedded inside a Windows PE)
is a red herring / misdirection in terms of implementation: the Windows binary uses its own
emulator and never actually loads eBPF into a kernel. The misdirection is thematic — the
challenge name says "eBPF" in the flag.

## Exploitation

### Step 1 — identify parse-layer constraints

Decompile `fcn.1400031f0`. Extract:
- Magic targets: `MAGIC0 = 0xD75245E2`, `MAGIC4 = 0x3BBE10E9`, `MAGIC8 = 0x3C500F48`,
  `MAGICC = 0x01EBD885`
- Init values: `INIT0 = 0x6D697275`, `INIT4 = 0x6E656E65`, `INIT8 = 0x6B616E61`
- Lane sums: `[0x38, 0x22, 0x36, 0x21, 0x41]`
- Kind sums: `[0x61, 0x49, 0x3C]`
- Per-note update constants: `K1 = 0x119DE1F3`, `K2 = 0x45D9F3B`

### Step 2 — decode the VM command stream from `.rodata`

Extract the 428-byte `.rodata` section of `embedded.elf`. The custom interpreter decrypts
chart bytes positionally; working backwards, decode which `(opcode, a, b, c)` tuples the
chart bytes produce. The result is 12 `0x21` header commands and 20 `0x44` note commands:

```python
CMDS = [
    (0x21, 0x00, 0x25, 0x1D), (0x21, 0x01, 0x00, 0xCE), ...
    (0x44, 0x10, 0x04, 0x49), (0x44, 0x09, 0xC1, 0xE1), ...
]
```

Each `(0x44, idx, b, c)` says: for note `idx`, the following must hold:

$$t_{idx} = (b_1^{(idx)} \cdot 31 + b_0^{(idx)} \cdot 17 + st_{idx} + idx \cdot 73) \bmod 65536$$

$$\text{check} = \bigl(\lfloor t_{idx}/256 \rfloor \oplus t_{idx}\bigr) \bmod 256 = b$$

and after the rotate: $st \bmod 256 = c$.

### Step 3 — solve jointly with Z3 (`derive_chart.py`)

Encode both constraint systems in Z3:

```python
from z3 import *

N = 20
s = Solver()
s.set("timeout", 180000)

lane  = [BitVec(f"L{i}", 32) for i in range(N)]
kind  = [BitVec(f"K{i}", 32) for i in range(N)]
flick = [BitVec(f"F{i}", 32) for i in range(N)]
b1    = [BitVec(f"B{i}", 32) for i in range(N)]
b7    = [BitVec(f"Top{i}", 32) for i in range(N)]

byte0 = parse_constraints(s, lane, kind, flick, b1, b7)   # parse layer
vm44_constraints(s, byte0, b1)                             # VM/eBPF layer

while s.check() == sat:
    m = s.model()
    chart = bytes([m.eval(byte0[i]).as_long() & 0xFF,
                   m.eval(b1[i]).as_long() & 0xFF]
                  for i in range(N))
    print(chart.hex())
    # add blocking clause to enumerate more solutions
```

Z3 finds the satisfying chart within the 180-second timeout. The first (and winning) solution:

```
000c01070a072305140d0b062a06010b1008640408090105320a03050c0f6203100c740649070309
```

### Step 4 — emulate the checker and extract the flag (`solve.py`)

The chart's correctness check inside `fcn.140009d30` computes a 32-byte MAC by running the
eBPF program via the host's eBPF emulator, then calls `fcn.140003a10` to produce the flag
string. Rather than reverse the decryption in `fcn.140003a10`, map the PE into Unicorn and
emulate `fcn.140009d30` directly:

```python
import pefile, struct, re
from unicorn import Uc, UcError, UC_ARCH_X86, UC_HOOK_CODE, UC_MODE_64
from unicorn.x86_const import *

EXE   = "/work/handout/rev_untitled-encore/untitled-encore.exe"
BASE  = 0x140000000
CHECK = 0x140009D30   # fcn.140009d30 — the VM layer
FAIL  = 0x1400062A0   # abort stub

# Map PE sections, stub CRT imports (malloc/free/memcpy/memset/memcmp/strlen),
# hook allocator at 0x1400013D0, bypass secondary integrity check at 0x14000BCE0.
# Feed the chart bytes as a {begin, end, cap} vector via RCX/RDX.
# On clean return read the output vector for the flag bytes.
```

Full script: `solve/attempt-codex-01/solve.py` (included verbatim below).

Running inside the sandbox:

```
$ sandbox/box <challenge-dir> bash -lc 'python3 solve/attempt-codex-01/solve.py'
000c01070a072305140d0b062a06010b1008640408090105320a03050c0f6203100c740649070309 -> SEKAI{eBPF_my_B3l0v3d}
SEKAI{eBPF_my_B3l0v3d}
```

### Final solve script

```python
#!/usr/bin/env python3
import re
import struct

import pefile
from unicorn import Uc, UcError, UC_ARCH_X86, UC_HOOK_CODE, UC_MODE_64
from unicorn.x86_const import (
    UC_X86_REG_R8,
    UC_X86_REG_RAX,
    UC_X86_REG_RCX,
    UC_X86_REG_RDX,
    UC_X86_REG_RIP,
    UC_X86_REG_RSP,
)


EXE = "/work/handout/rev_untitled-encore/untitled-encore.exe"
BASE = 0x140000000
CHECK = 0x140009D30
NEW = 0x1400013D0
SECCK = 0x14000BCE0
FAIL = 0x1400062A0

T_MEMCMP = 0x14000E3D0
T_MEMCPY = 0x14000E408
T_MEMMOVE = 0x14000E410
T_MEMSET = 0x14000E418
T_FREE = 0x14000E468
T_MALLOC = 0x14000E470
T_STRLEN = 0x14000E5D8

STACK = 0x300000
STACK_SZ = 0x200000
HEAP = 0x20000000
HEAP_END = 0x30000000
RET_MAGIC = 0x4444440

CANDIDATE_CHARTS = [
    "000c01070a072305140d0b062a06010b1008640408090105320a03050c0f6203100c740649070309",
    "630e500a4b0301031408400a5108011008046c070a0552030a0b03060a04420412044c0e300a4410",
    "6103030324034803040501040c0d4c0e0c0f0305730d62101210420508065009200b310a20034203",
    "61038303a403c803040501040c0dcc0e0c0f0305f30d62101210420508065009200b310a20034203",
    "61038303a403c803040501040c0dcc0e0c0f0305f30d62101210420508065009a00b310a20034203",
    "61038303a403c803040501040c0d4c0e0c0f0305f30d62101210420508065009a00b310a20034203",
]


def emulate_chart(chart: bytes) -> bytes | bool | None:
    assert len(chart) == 40
    pe = pefile.PE(EXE)
    mu = Uc(UC_ARCH_X86, UC_MODE_64)
    mu.mem_map(BASE, 0x20000)
    data = open(EXE, "rb").read()
    mu.mem_write(BASE, data[:0x400])
    for section in pe.sections:
        mu.mem_write(BASE + section.VirtualAddress, section.get_data())

    mu.mem_map(STACK, STACK_SZ)
    rsp = STACK + STACK_SZ - 0x1000
    mu.mem_map(HEAP, HEAP_END - HEAP)
    state = {"hp": HEAP + 0x100}

    def alloc(size: int) -> int:
        size = (max(size, 8) + 0xF) & ~0xF
        raw = state["hp"]
        ptr = raw + 0x20
        state["hp"] += size + 0x80
        mu.mem_write(ptr - 8, struct.pack("<Q", raw))
        return ptr

    mu.mem_write(0x140016040, struct.pack("<Q", 0x2B992DDFA232))

    sentinels = {
        "memcmp": 0x5000000, "memcpy": 0x5000008, "memmove": 0x5000010,
        "memset": 0x5000018, "free": 0x5000020, "malloc": 0x5000028,
        "strlen": 0x5000030,
    }
    mu.mem_map(0x5000000, 0x1000)
    for slot, name in [
        (T_MEMCMP, "memcmp"), (T_MEMCPY, "memcpy"), (T_MEMMOVE, "memmove"),
        (T_MEMSET, "memset"), (T_FREE, "free"), (T_MALLOC, "malloc"),
        (T_STRLEN, "strlen"),
    ]:
        mu.mem_write(slot, struct.pack("<Q", sentinels[name]))
    sentinel_names = {addr: name for name, addr in sentinels.items()}
    result = {"fail": False}

    def ret() -> None:
        sp = mu.reg_read(UC_X86_REG_RSP)
        addr = struct.unpack("<Q", mu.mem_read(sp, 8))[0]
        mu.reg_write(UC_X86_REG_RSP, sp + 8)
        mu.reg_write(UC_X86_REG_RIP, addr)

    def hook_code(mu_obj, addr, size, _user_data):
        if addr == NEW:
            mu_obj.reg_write(UC_X86_REG_RAX, alloc(mu_obj.reg_read(UC_X86_REG_RCX)))
            ret(); return
        if addr == SECCK:
            ret(); return
        if addr == FAIL:
            result["fail"] = True; mu_obj.emu_stop(); return
        if addr not in sentinel_names:
            return
        name = sentinel_names[addr]
        rcx = mu_obj.reg_read(UC_X86_REG_RCX)
        rdx = mu_obj.reg_read(UC_X86_REG_RDX)
        r8  = mu_obj.reg_read(UC_X86_REG_R8)
        if name in {"memcpy", "memmove"}:
            if r8: mu_obj.mem_write(rcx, bytes(mu_obj.mem_read(rdx, r8)))
            mu_obj.reg_write(UC_X86_REG_RAX, rcx)
        elif name == "memset":
            if r8: mu_obj.mem_write(rcx, bytes([rdx & 0xFF]) * r8)
            mu_obj.reg_write(UC_X86_REG_RAX, rcx)
        elif name == "memcmp":
            left  = bytes(mu_obj.mem_read(rcx, r8))
            right = bytes(mu_obj.mem_read(rdx, r8))
            mu_obj.reg_write(UC_X86_REG_RAX, 0 if left == right else 1)
        elif name == "free":
            mu_obj.reg_write(UC_X86_REG_RAX, 0)
        elif name == "malloc":
            mu_obj.reg_write(UC_X86_REG_RAX, alloc(rcx))
        elif name == "strlen":
            length = 0
            while mu_obj.mem_read(rcx + length, 1)[0] != 0:
                length += 1
            mu_obj.reg_write(UC_X86_REG_RAX, length)
        ret()

    mu.hook_add(UC_HOOK_CODE, hook_code)

    chart_buf = alloc(40)
    mu.mem_write(chart_buf, chart)
    chart_vec = alloc(0x18)
    mu.mem_write(chart_vec, struct.pack("<QQQ", chart_buf, chart_buf + 40, chart_buf + 40))
    out_vec = alloc(0x18)
    mu.mem_write(out_vec, b"\x00" * 0x18)

    mu.reg_write(UC_X86_REG_RSP, rsp)
    mu.mem_write(rsp, struct.pack("<Q", RET_MAGIC))
    mu.reg_write(UC_X86_REG_RCX, out_vec)
    mu.reg_write(UC_X86_REG_RDX, chart_vec)

    try:
        mu.emu_start(CHECK, RET_MAGIC, count=20_000_000)
    except UcError as err:
        pc = mu.reg_read(UC_X86_REG_RIP)
        print(f"emulation-error pc={pc:#x} err={err}")
        return None
    if result["fail"]:
        return False

    begin, end = struct.unpack("<QQ", mu.mem_read(out_vec, 16))
    if begin == 0 or end <= begin:
        return None
    return bytes(mu.mem_read(begin, end - begin))


def main() -> int:
    flags = []
    for chart_hex in CANDIDATE_CHARTS:
        output = emulate_chart(bytes.fromhex(chart_hex))
        if isinstance(output, bytes):
            text = output.decode("ascii", errors="replace")
            print(f"{chart_hex} -> {text}")
            flags.extend(re.findall(r"SEKAI\{[^}]+\}", text))
        else:
            print(f"{chart_hex} -> {output}")
    for flag in sorted(set(flags)):
        print(flag)
    return 0 if flags else 1


if __name__ == "__main__":
    raise SystemExit(main())
```

## Flag + lesson

`SEKAI{eBPF_my_B3l0v3d}`

The chart bytes served a **dual role**: parsed as note fields by the first layer and as
position-XOR-encrypted VM opcodes by the second layer. Recognising this allowed both
constraint sets to be encoded simultaneously into Z3, deriving a valid chart in one SMT call
rather than requiring trial-and-error or separate reversals. The broader lesson: when a
checker applies multiple independent interpretations to the same input, model all layers
jointly — the constraint intersection is the exact solution space. The eBPF ELF embedded in
the PE's `.rdata` was a deliberate thematic misdirection (the flag itself alludes to it);
the actual execution happened through a host-side emulator, not a kernel verifier.
