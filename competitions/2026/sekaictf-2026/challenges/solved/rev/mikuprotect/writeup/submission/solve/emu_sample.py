#!/usr/bin/env python3
import pathlib
import struct
import sys

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from unicorn import Uc, UC_ARCH_X86, UC_HOOK_CODE, UC_MODE_64, UcError
from unicorn.x86_const import *


BASE_STUB = 0x180000000
STACK = 0x7000000000
STACK_SIZE = 0x200000
RET_SENTINEL = 0x4141414141410000


def align(x, a=0x1000):
    return (x + a - 1) & ~(a - 1)


def read_cstr(uc, addr, limit=4096):
    out = bytearray()
    for i in range(limit):
        c = uc.mem_read(addr + i, 1)
        if c == b"\0":
            break
        out += c
    return bytes(out)


def ret(uc, value=0):
    rsp = uc.reg_read(UC_X86_REG_RSP)
    dst = struct.unpack("<Q", uc.mem_read(rsp, 8))[0]
    uc.reg_write(UC_X86_REG_RSP, rsp + 8)
    uc.reg_write(UC_X86_REG_RAX, value & 0xffffffffffffffff)
    uc.reg_write(UC_X86_REG_RIP, dst)


def map_pe(path):
    pe = pefile.PE(str(path))
    uc = Uc(UC_ARCH_X86, UC_MODE_64)
    base = pe.OPTIONAL_HEADER.ImageBase
    size = align(pe.OPTIONAL_HEADER.SizeOfImage)
    uc.mem_map(base, size)
    headers = pathlib.Path(path).read_bytes()[: pe.OPTIONAL_HEADER.SizeOfHeaders]
    uc.mem_write(base, headers)
    for sec in pe.sections:
        data = sec.get_data()
        va = base + sec.VirtualAddress
        uc.mem_write(va, data)
    uc.mem_map(STACK, STACK_SIZE)
    rsp = STACK + STACK_SIZE // 2
    uc.mem_write(rsp, struct.pack("<Q", RET_SENTINEL))
    uc.reg_write(UC_X86_REG_RSP, rsp)
    return pe, uc


def patch_imports(pe, uc):
    imports = {}
    idx = 0
    if not hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
        return imports
    for entry in pe.DIRECTORY_ENTRY_IMPORT:
        dll = entry.dll.decode(errors="ignore")
        for imp in entry.imports:
            name = (imp.name or f"ord_{imp.ordinal}".encode()).decode(errors="ignore")
            addr = BASE_STUB + idx * 0x100
            idx += 1
            imports[addr] = f"{dll}!{name}"
            uc.mem_write(imp.address, struct.pack("<Q", addr))
    uc.mem_map(BASE_STUB, align(max(1, idx) * 0x100 + 0x1000))
    uc.mem_write(BASE_STUB, b"\xc3" * align(max(1, idx) * 0x100 + 0x1000))
    return imports


def main():
    path = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "round1_sample.exe")
    start_rva = int(sys.argv[2], 0) if len(sys.argv) > 2 else 0x1000
    pe, uc = map_pe(path)
    imports = patch_imports(pe, uc)
    base = pe.OPTIONAL_HEADER.ImageBase
    out = bytearray()
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    count = 0
    trace_path = path.with_suffix(".trace.txt")
    trace = open(trace_path, "w")

    def hook_code(uc, addr, size, _):
        nonlocal count
        count += 1
        if count % 100000 == 0:
            trace.write(f"count={count} rip=0x{addr:x} rsp=0x{uc.reg_read(UC_X86_REG_RSP):x}\n")
            trace.flush()
        if addr == RET_SENTINEL:
            uc.emu_stop()
            return
        if addr in imports:
            name = imports[addr]
            rcx = uc.reg_read(UC_X86_REG_RCX)
            rdx = uc.reg_read(UC_X86_REG_RDX)
            r8 = uc.reg_read(UC_X86_REG_R8)
            r9 = uc.reg_read(UC_X86_REG_R9)
            trace.write(f"import {name} rcx=0x{rcx:x} rdx=0x{rdx:x} r8=0x{r8:x} r9=0x{r9:x}\n")
            trace.flush()
            if name.endswith("!putchar"):
                out.append(rcx & 0xff)
                ret(uc, rcx & 0xff)
            elif "__stdio_common_vsprintf" in name:
                # Best-effort: enough for simple "%c"/"%s" uses if they appear.
                fmt = read_cstr(uc, r9)
                trace.write(f"  fmt={fmt!r}\n")
                ret(uc, 0)
            elif name.endswith("!memcpy"):
                data = uc.mem_read(rdx, r8)
                uc.mem_write(rcx, data)
                ret(uc, rcx)
            else:
                ret(uc, 0)
            return
        if count < 2000:
            code = bytes(uc.mem_read(addr, size))
            ins = next(md.disasm(code, addr), None)
            if ins:
                trace.write(f"0x{addr:x}: {ins.mnemonic} {ins.op_str}\n")

    uc.hook_add(UC_HOOK_CODE, hook_code)
    try:
        uc.emu_start(base + start_rva, RET_SENTINEL, timeout=0, count=5_000_000)
    except UcError as e:
        rip = uc.reg_read(UC_X86_REG_RIP)
        print(f"UCERROR {e} rip=0x{rip:x} count={count}")
    finally:
        trace.close()
    print(f"count={count} output={bytes(out)!r}")
    print(f"trace={trace_path}")


if __name__ == "__main__":
    main()
