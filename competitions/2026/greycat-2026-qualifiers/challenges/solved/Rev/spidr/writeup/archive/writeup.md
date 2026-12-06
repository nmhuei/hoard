# spidr — rev

**Flag:** `grey{4022823573008984730}`

## Challenge

Offline handout: `chal` (ELF x86-64 PIE, **not stripped**, ~500 KB) and `spidr.png`
(a 1838×522 RGB image). No network service.

## TL;DR

The binary reads a single unsigned 64-bit integer, runs it through a long chain of
invertible 64-bit arithmetic operations, and compares the result to a fixed target.
If they match it prints `grey{<your input>}`. So solving = **inverting a bijection**:
take the target, undo every op in reverse, and the recovered integer *is* the flag
body. `spidr.png` is a red herring — the binary never opens it.

## Reversing `main`

`main` (vaddr `0x76eed`) is tiny:

```c
printf(">> ");
scanf("%llu", &x);                 // read one unsigned 64-bit integer
orig = x;                          // keep a copy of the raw input
tjlfs(&x);                         // mutate x in place
if (x == 0x67696d65666c6167)       // little-endian bytes = "gimeflag"
    printf("grey{%llu}\n", orig);  // success -> flag = grey{ the input }
else
    puts("...");                   // failure
```

The comparison constant `0x67696d65666c6167` decodes (LE) to the ASCII string
`gimeflag` ("gimme flag") — a nice confirmation we're on the right track.

The crucial point: on success the program prints **the original input integer**,
not anything derived. So the entire challenge is "find the input `x` such that
`transform(x) == 0x67696d65666c6167`", and the flag is `grey{x}`.

## The obfuscation: 100 flattened state-machine VMs

`tjlfs` (`_Z5tjlfsPy`, i.e. `tjlfs(unsigned long long*)`) is the head of a chain of
**100** exported functions, all named `_Z5<5 letters>Py` — each taking a pointer to
the running value. Each function is **control-flow-flattened**: a local state
variable at `[rbp-4]` starts at a per-function constant, and a dispatcher loop
repeatedly matches the current state, picks the next state, applies **one**
invertible 64-bit operation to `*x`, and loops. The function's terminal state does a
`call` to the next function in the chain.

Following the terminal calls from `tjlfs` walks through all 100 functions for a total
of **9900 operations**. Each op (with `rax = *x` and `rdx` a 64-bit `movabs`
constant `c`) is one of:

| Instruction      | Effect on `x`         | Inverse                                  |
|------------------|-----------------------|------------------------------------------|
| `imul rdx, rax`  | `x = x * c` (c odd)   | `x = y * c^-1 (mod 2^64)`                 |
| `add  rdx, rax`  | `x = x + c`           | `x = y - c`                              |
| `xor  rdx, rax`  | `x = x ^ c`           | `x = y ^ c`                              |
| `sub  rdx, rax`  | `x = c - x`           | `x = c - y`                              |

All ops are bijections on 64-bit integers (the `imul` constants are always odd, so
they're invertible mod 2^64), hence the whole transform is a bijection and the
preimage of the target is **unique**.

(Op histogram for this build: `add`=4940, `xor`=2507, `imul`=2453, `sub`=0.)

## Solve

`solve/solve.py`:

1. Disassembles `chal` (objdump).
2. For each of the 100 VM functions, parses the dispatcher: recovers the
   start state, the state->state transitions, and the op applied at each state.
3. Follows the chain from `tjlfs` across all 100 functions, producing the full
   ordered list of 9900 ops.
4. Inverts the list (last->first) applied to the target `0x67696d65666c6167`,
   yielding `x = 4022823573008984730`.
5. **Self-check:** asserts `forward(x) == target` before writing the flag.

```
$ python3 solve.py
[+] FLAG = grey{4022823573008984730}
```

## Verification

- `solve.py` asserts `forward(x) == target` (in-model round-trip).
- An independent re-implementation (separate disassembly parse + inverse + forward)
  reproduced the **same** `x` and the same forward check.
- **Ground truth:** running the real binary on an amd64 Linux box with input
  `4022823573008984730` prints `grey{4022823573008984730}`; any other input prints
  the failure message.

## Gotchas

- Two earlier attempts (other sessions) modeled `tjlfs` **in isolation**, missing the
  99 chained functions, and produced wrong integers (`7451607340738699574`,
  `7451607340738699623`). The full cross-function chain is essential.
- `sub` is `c - x`, **not** `x - c` — get the operand order right or the inverse drifts.
- `spidr.png` is decoy theme art (a "spider" crawling a *web* of functions); the
  binary links only libc and never touches the PNG.

## Flag

```
grey{4022823573008984730}
```
(25 chars: `grey{` + a decimal u64 + `}`; all ASCII digits, no ambiguous glyphs.)
