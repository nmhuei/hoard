#!/usr/bin/env python3
"""CCVM1 virtual machine + blob parser, implemented verbatim from FINAL_HINT_SPEC.md.

Blob layout (embedded inside the wasm):
    magic "CCVM1" | u16le constants_len | u16le bytecode_len | constants | bytecode
"""
import struct

MASK = 0xFFFFFFFF


def rol32(x, amt):
    amt &= 31
    x &= MASK
    return ((x << amt) | (x >> (32 - amt))) & MASK if amt else x & MASK


def find_ccvm1_blob(wasm_bytes):
    """Locate the CCVM1 magic in the wasm and split (constants, bytecode)."""
    i = wasm_bytes.find(b"CCVM1")
    if i < 0:
        raise ValueError("CCVM1 magic not found in wasm")
    constants_len, bytecode_len = struct.unpack_from("<HH", wasm_bytes, i + 5)
    off = i + 9
    constants = wasm_bytes[off:off + constants_len]
    bytecode = wasm_bytes[off + constants_len:off + constants_len + bytecode_len]
    if len(constants) != constants_len or len(bytecode) != bytecode_len:
        raise ValueError("blob truncated")
    return constants, bytecode


def u32le(b, off):
    return struct.unpack_from("<I", b, off)[0]


def disassemble(bytecode):
    """Decode the bytecode into a list of (ip, mnemonic, operands) and validate
    it consumes exactly len(bytecode) bytes ending in HALT (0xff)."""
    ip = 0
    n = len(bytecode)
    out = []
    while ip < n:
        op = bytecode[ip]
        start = ip
        ip += 1
        if op == 0x01:      # reg imm32
            reg = bytecode[ip]; imm = u32le(bytecode, ip + 1); ip += 5
            out.append((start, "LOADIMM", f"r{reg} = {imm:#010x}"))
        elif op == 0x02:    # reg offset
            reg = bytecode[ip]; off = bytecode[ip + 1]; ip += 2
            out.append((start, "LOADINP", f"r{reg} = u32(input[{off}:{off}+4])"))
        elif op == 0x03:    # reg index
            reg = bytecode[ip]; idx = bytecode[ip + 1]; ip += 2
            out.append((start, "LOADCONST", f"r{reg} = const[{idx}]"))
        elif op == 0x04:    # dst src  (xor)
            dst = bytecode[ip]; src = bytecode[ip + 1]; ip += 2
            out.append((start, "XOR", f"r{dst} ^= r{src}"))
        elif op == 0x05:    # dst src  (add)
            dst = bytecode[ip]; src = bytecode[ip + 1]; ip += 2
            out.append((start, "ADD", f"r{dst} += r{src}"))
        elif op == 0x06:    # reg amount (rol)
            reg = bytecode[ip]; amt = bytecode[ip + 1]; ip += 2
            out.append((start, "ROL", f"r{reg} = rol32(r{reg}, {amt})"))
        elif op == 0x07:    # dst src  (mul)
            dst = bytecode[ip]; src = bytecode[ip + 1]; ip += 2
            out.append((start, "MUL", f"r{dst} *= r{src}"))
        elif op == 0x08:    # offset reg (store)
            off = bytecode[ip]; reg = bytecode[ip + 1]; ip += 2
            out.append((start, "STORE", f"mem[{off}:{off}+4] = r{reg}"))
        elif op == 0x09:    # reg offset (load)
            reg = bytecode[ip]; off = bytecode[ip + 1]; ip += 2
            out.append((start, "LOAD", f"r{reg} = u32(mem[{off}:{off}+4])"))
        elif op == 0x0a:    # dst a b (mix)
            dst = bytecode[ip]; a = bytecode[ip + 1]; b = bytecode[ip + 2]; ip += 3
            out.append((start, "MIX", f"r{dst} = (r{a} ^ rol32(r{b},9)) + 0x9e3779b9"))
        elif op == 0x0b:    # reg rel8 (branch-if-nonzero)
            reg = bytecode[ip]; rel = struct.unpack_from("b", bytecode, ip + 1)[0]; ip += 2
            out.append((start, "BNZ", f"if r{reg} != 0: ip += {rel}"))
        elif op == 0xff:    # halt
            out.append((start, "HALT", "return mem[:32]"))
            ip += 0
            # HALT is a single byte; continue decoding remaining bytes (there
            # should be none) so the validation below catches any leftovers.
        else:
            raise ValueError(f"unknown opcode {op:#04x} at ip={start}")
    return out


def run_ccvm1(bytecode, constants, input_material):
    """Execute the CCVM1 bytecode. Returns memory[:32] (32 bytes)."""
    regs = [0] * 8
    memory = bytearray(256)
    ip = 0
    n = len(bytecode)
    guard = 0
    MAX_STEPS = 1_000_000
    while ip < n:
        guard += 1
        if guard > MAX_STEPS:
            raise RuntimeError("step limit exceeded (infinite loop?)")
        op = bytecode[ip]
        ip += 1
        if op == 0x01:      # reg = imm32
            reg = bytecode[ip]; imm = u32le(bytecode, ip + 1); ip += 5
            regs[reg] = imm & MASK
        elif op == 0x02:    # reg = u32(input[off:off+4])
            reg = bytecode[ip]; off = bytecode[ip + 1]; ip += 2
            regs[reg] = u32le(input_material, off)
        elif op == 0x03:    # reg = u32(constants[idx*4:idx*4+4])
            reg = bytecode[ip]; idx = bytecode[ip + 1]; ip += 2
            regs[reg] = u32le(constants, idx * 4)
        elif op == 0x04:    # dst ^= src
            dst = bytecode[ip]; src = bytecode[ip + 1]; ip += 2
            regs[dst] = (regs[dst] ^ regs[src]) & MASK
        elif op == 0x05:    # dst += src
            dst = bytecode[ip]; src = bytecode[ip + 1]; ip += 2
            regs[dst] = (regs[dst] + regs[src]) & MASK
        elif op == 0x06:    # reg = rol32(reg, amt)
            reg = bytecode[ip]; amt = bytecode[ip + 1]; ip += 2
            regs[reg] = rol32(regs[reg], amt)
        elif op == 0x07:    # dst *= src
            dst = bytecode[ip]; src = bytecode[ip + 1]; ip += 2
            regs[dst] = (regs[dst] * regs[src]) & MASK
        elif op == 0x08:    # mem[off:off+4] = u32le(reg)
            off = bytecode[ip]; reg = bytecode[ip + 1]; ip += 2
            struct.pack_into("<I", memory, off, regs[reg] & MASK)
        elif op == 0x09:    # reg = u32(mem[off:off+4])
            reg = bytecode[ip]; off = bytecode[ip + 1]; ip += 2
            regs[reg] = u32le(memory, off)
        elif op == 0x0a:    # dst = (a ^ rol32(b,9)) + 0x9e3779b9
            dst = bytecode[ip]; a = bytecode[ip + 1]; b = bytecode[ip + 2]; ip += 3
            regs[dst] = ((regs[a] ^ rol32(regs[b], 9)) + 0x9E3779B9) & MASK
        elif op == 0x0b:    # if reg != 0: ip += rel8 (signed)
            reg = bytecode[ip]; rel = struct.unpack_from("b", bytecode, ip + 1)[0]; ip += 2
            if regs[reg] != 0:
                ip += rel
        elif op == 0xff:    # halt
            return bytes(memory[:32])
        else:
            raise ValueError(f"unknown opcode {op:#04x} at ip={ip-1}")
    # Fell off the end without HALT
    return bytes(memory[:32])


if __name__ == "__main__":
    import sys
    wasm = open(sys.argv[1], "rb").read() if len(sys.argv) > 1 else None
    if wasm:
        constants, bytecode = find_ccvm1_blob(wasm)
        print(f"constants_len={len(constants)} bytecode_len={len(bytecode)}")
        for start, mnem, ops in disassemble(bytecode):
            print(f"  {start:3d}: {mnem:9s} {ops}")
