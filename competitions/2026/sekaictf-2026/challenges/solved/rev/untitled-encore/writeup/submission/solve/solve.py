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
        "memcmp": 0x5000000,
        "memcpy": 0x5000008,
        "memmove": 0x5000010,
        "memset": 0x5000018,
        "free": 0x5000020,
        "malloc": 0x5000028,
        "strlen": 0x5000030,
    }
    mu.mem_map(0x5000000, 0x1000)
    for slot, name in [
        (T_MEMCMP, "memcmp"),
        (T_MEMCPY, "memcpy"),
        (T_MEMMOVE, "memmove"),
        (T_MEMSET, "memset"),
        (T_FREE, "free"),
        (T_MALLOC, "malloc"),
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
            ret()
            return
        if addr == SECCK:
            ret()
            return
        if addr == FAIL:
            result["fail"] = True
            mu_obj.emu_stop()
            return
        if addr not in sentinel_names:
            return

        name = sentinel_names[addr]
        rcx = mu_obj.reg_read(UC_X86_REG_RCX)
        rdx = mu_obj.reg_read(UC_X86_REG_RDX)
        r8 = mu_obj.reg_read(UC_X86_REG_R8)
        if name in {"memcpy", "memmove"}:
            if r8:
                mu_obj.mem_write(rcx, bytes(mu_obj.mem_read(rdx, r8)))
            mu_obj.reg_write(UC_X86_REG_RAX, rcx)
        elif name == "memset":
            if r8:
                mu_obj.mem_write(rcx, bytes([rdx & 0xFF]) * r8)
            mu_obj.reg_write(UC_X86_REG_RAX, rcx)
        elif name == "memcmp":
            left = bytes(mu_obj.mem_read(rcx, r8))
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
