# Thirty-Two Steps Down — VM Instruction Set & Operator Manual

Version 1.0. Ratified by Sandbox Ops Council.

## 1. Overview

The Thirty-Two Steps Down VM is a small stack-based bytecode interpreter
written for regulated operator sessions. Each connection instantiates a
fresh VM bound to the caller's session flag. Bytecode is source text,
one instruction per line, assembled at load time and executed under a
strict sandbox.

## 2. Machine model

- **Data stack.** Holds 32-bit unsigned integers. Max depth 256.
  Arithmetic wraps modulo 2^32. `PRINT` displays the top of stack as a
  signed 32-bit value; `PRINTS` displays a run of bytes as ASCII.
- **Call stack.** Holds return addresses. Push on `CALL`, pop on `RET`.
  Depth tracked in the sandbox as `level`.
- **Program counter.** Advances by one after each instruction. `JMP`,
  `JZ`, `CALL`, and `RET` write it directly.
- **Instruction budget.** Max 20 000 instructions executed per session.
  Exhausting the budget is a runtime error.

## 3. Sandbox rules

| Rule | Value |
|---|---|
| Max data stack depth | 256 |
| Max call depth (user code) | 32 |
| Kernel level | 33 |
| Max instructions per session | 20 000 |
| Max output bytes | 4096 |

**Kernel level (33) is documented as unreachable from user code.** The
sandbox refuses any `CALL` that would take `level` past 32. Kernel-
privileged opcodes (`READ_HOST_FLAG`) verify `level` before executing
and refuse if not authorized.

## 4. Instruction reference

Syntax: one instruction per line. Comments start with `#` or `;` and
extend to end of line. Labels are `NAME:` on their own line — the
label refers to the address of the *next* instruction.

Opcodes are case-insensitive in source; the assembler normalizes to
uppercase.

| Opcode | Operand | Stack effect | Description |
|---|---|---|---|
| `PUSH` | int | — → n | Push a literal int (base 10 or `0x` hex) |
| `POP` | — | n → — | Discard top of stack |
| `DUP` | — | n → n n | Duplicate top |
| `ADD` | — | a b → (a+b) | Signed/unsigned wrap on overflow |
| `SUB` | — | a b → (a−b) | |
| `MUL` | — | a b → (a·b) | |
| `PRINT` | — | n → — | Print top as signed 32-bit int, newline |
| `PRINTS` | — | c₁…cₙ n → — | Pop n, then pop n chars, print as ASCII |
| `JMP` | label | — | Unconditional jump |
| `JZ` | label | n → — | Jump if top-of-stack is 0 |
| `CALL` | label | — | Push return addr, jump, `level += 1` |
| `RET` | — | — | Pop return addr, jump, `level −= 1` |
| `READ_HOST_FLAG` | — | — | Kernel privilege. Prints the session's `POCTF{...}` marker |
| `HALT` | — | — | Stop execution |

## 5. Session flow

1. Connect via `nc <host> <port>`.
2. Present your team session token when prompted.
3. Upload bytecode source, terminated by a single `.` on its own line.
4. The assembler parses labels + instructions.
5. If assembly succeeds, the VM executes.
6. Output and final state are printed. Session ends.

## 6. Example — legitimate use

```
# Print "hi" and halt.
main:
    PUSH 105       ; 'i'
    PUSH 104       ; 'h'
    PUSH 2         ; length
    PRINTS
    HALT
```

Expected output:

```
hi
```

## 7. Example — legitimate CALL/RET

```
# Print 42 by way of a subroutine.
main:
    CALL forty_two
    PRINT
    HALT
forty_two:
    PUSH 42
    RET
```

Expected output:

```
42
```

## 8. Notes for reviewers

- The sandbox is enforced entirely in `service.py` (source available
  on the challenge page). It's a small file — read it end to end.
- The `CALL` bounds check happens *before* the level is incremented,
  which is the standard order.
- Each kernel-privileged opcode performs its own level check. The
  authors note in comments that the `READ_HOST_FLAG` check contains a
  "legacy carve-out" preserved for compatibility with earlier
  operator ranks. Reviewers should evaluate whether the carve-out
  matches the manual.
