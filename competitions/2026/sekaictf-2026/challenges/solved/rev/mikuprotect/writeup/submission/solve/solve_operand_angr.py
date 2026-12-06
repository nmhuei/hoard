#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import struct
import sys
from pathlib import Path

import angr
import claripy
import pefile
from capstone import CS_ARCH_X86, CS_MODE_64, Cs
from unicorn import UC_HOOK_CODE, UcError
from unicorn.x86_const import *  # noqa: F403

# emu_sample.py lives in the same directory in the curated submission package
sys.path.insert(0, str(Path(__file__).resolve().parent))
from emu_sample import RET_SENTINEL, STACK, STACK_SIZE, map_pe, patch_imports, ret  # noqa: E402


REG_IDS = [
    ("rax", UC_X86_REG_RAX),
    ("rbx", UC_X86_REG_RBX),
    ("rcx", UC_X86_REG_RCX),
    ("rdx", UC_X86_REG_RDX),
    ("rsi", UC_X86_REG_RSI),
    ("rdi", UC_X86_REG_RDI),
    ("rbp", UC_X86_REG_RBP),
    ("rsp", UC_X86_REG_RSP),
    ("r8", UC_X86_REG_R8),
    ("r9", UC_X86_REG_R9),
    ("r10", UC_X86_REG_R10),
    ("r11", UC_X86_REG_R11),
    ("r12", UC_X86_REG_R12),
    ("r13", UC_X86_REG_R13),
    ("r14", UC_X86_REG_R14),
    ("r15", UC_X86_REG_R15),
]


def snapshot_at(sample: Path, rip: int, occurrence: int = 1) -> dict:
    pe, uc = map_pe(sample)
    imports = patch_imports(pe, uc)
    base = pe.OPTIONAL_HEADER.ImageBase
    count = 0
    seen = 0
    snap: dict | None = None
    stack_lo = STACK
    stack_size = STACK_SIZE

    def hook(uc, addr, _size, _user):
        nonlocal count, seen, snap
        count += 1
        if addr == RET_SENTINEL:
            uc.emu_stop()
            return
        if addr in imports:
            name = imports[addr]
            if name.endswith("!putchar"):
                ch = uc.reg_read(UC_X86_REG_RCX) & 0xFF
                ret(uc, ch)
                uc.emu_stop()
            else:
                ret(uc, 0)
            return
        if addr == rip:
            seen += 1
            if seen == occurrence:
                regs = {name: uc.reg_read(reg) for name, reg in REG_IDS}
                snap = {
                    "count": count,
                    "regs": regs,
                    "stack": bytes(uc.mem_read(stack_lo, stack_size)),
                }
                uc.emu_stop()

    uc.hook_add(UC_HOOK_CODE, hook)
    try:
        uc.emu_start(base + 0x1000, RET_SENTINEL, count=1_000_000)
    except UcError as exc:
        raise RuntimeError(f"snapshot emu failed: {exc}") from exc
    if snap is None:
        raise RuntimeError(f"rip 0x{rip:x} occurrence {occurrence} not reached")
    return snap


def off_to_va(sample: Path, off: int) -> int:
    pe = pefile.PE(str(sample), fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    for sec in pe.sections:
        lo = sec.PointerToRawData
        hi = lo + sec.SizeOfRawData
        if lo <= off < hi:
            return base + sec.VirtualAddress + (off - lo)
    raise ValueError(f"file offset 0x{off:x} outside sections")


def source_expr_at_write(state, sample: Path, write_rip: int):
    pe = pefile.PE(str(sample), fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    off = None
    for sec in pe.sections:
        lo = base + sec.VirtualAddress
        hi = lo + sec.SizeOfRawData
        if lo <= write_rip < hi:
            off = sec.PointerToRawData + (write_rip - lo)
            break
    if off is None:
        raise ValueError(f"write rip 0x{write_rip:x} outside sections")
    code = sample.read_bytes()[off : off + 16]
    ins = next(Cs(CS_ARCH_X86, CS_MODE_64).disasm(code, write_rip))
    parts = [p.strip() for p in ins.op_str.split(",", 1)]
    if ins.mnemonic != "mov" or len(parts) != 2:
        raise ValueError(f"unsupported write insn: {ins.mnemonic} {ins.op_str}")
    src = parts[1]
    reg_map = {
        "eax": state.regs.eax,
        "ebx": state.regs.ebx,
        "ecx": state.regs.ecx,
        "edx": state.regs.edx,
        "esi": state.regs.esi,
        "edi": state.regs.edi,
        "ebp": state.regs.ebp,
        "r8d": state.regs.r8[31:0],
        "r9d": state.regs.r9[31:0],
        "r10d": state.regs.r10[31:0],
        "r11d": state.regs.r11[31:0],
    }
    if src not in reg_map:
        raise ValueError(f"unsupported write source {src!r} in {ins.mnemonic} {ins.op_str}")
    return reg_map[src], f"{ins.mnemonic} {ins.op_str}"


def solve(sample: Path, read_rip: int, read_off: int, read_occurrence: int, write_rip: int, desired: int) -> int:
    snap = snapshot_at(sample, read_rip, read_occurrence)
    proj = angr.Project(str(sample), auto_load_libs=False)
    state = proj.factory.blank_state(
        addr=read_rip,
        add_options={
            angr.options.ZERO_FILL_UNCONSTRAINED_MEMORY,
            angr.options.ZERO_FILL_UNCONSTRAINED_REGISTERS,
        },
    )
    for name, val in snap["regs"].items():
        setattr(state.regs, name, val)
    state.memory.store(STACK, snap["stack"])
    sym = claripy.BVS("raw", 32)
    state.memory.store(off_to_va(sample, read_off), sym.reversed)
    simgr = proj.factory.simulation_manager(state)
    found = None
    for _ in range(120):
        for st in simgr.active:
            if st.addr == write_rip:
                found = st
                simgr.active = [st]
                break
        if found is not None:
            break
        simgr.step(num_inst=1)
        if not simgr.active:
            break
    if found is None:
        raise RuntimeError(f"write rip 0x{write_rip:x} not reached from 0x{read_rip:x}")
    expr, ins = source_expr_at_write(found, sample, write_rip)
    found.solver.add(expr == (desired & 0xFFFFFFFF))
    if not found.solver.satisfiable():
        raise RuntimeError(f"unsat for {ins} == 0x{desired:08x}")
    return found.solver.eval(sym, cast_to=int)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("sample", type=Path)
    ap.add_argument("--read-rip", type=lambda s: int(s, 0), required=True)
    ap.add_argument("--read-off", type=lambda s: int(s, 0), required=True)
    ap.add_argument("--read-occurrence", type=int, default=1)
    ap.add_argument("--write-rip", type=lambda s: int(s, 0), required=True)
    ap.add_argument("--desired", type=lambda s: int(s, 0), required=True)
    args = ap.parse_args()
    raw = solve(args.sample, args.read_rip, args.read_off, args.read_occurrence, args.write_rip, args.desired)
    print(json.dumps({"raw": raw, "raw_hex": f"0x{raw:08x}"}))


if __name__ == "__main__":
    main()
