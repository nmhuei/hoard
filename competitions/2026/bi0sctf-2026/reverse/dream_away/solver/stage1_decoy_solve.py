import os
import struct
import capstone
import pefile

M64 = 0xFFFFFFFFFFFFFFFF
M32 = 0xFFFFFFFF


def ror64(x, n):
    return ((x >> n) | (x << (64 - n))) & M64


def rol64(x, n):
    return ((x << n) | (x >> (64 - n))) & M64


def find_binary():
    chal_dir = os.environ.get(
        "CTF_CHALLENGE_DIR",
        "/home/light/Workspace/CTF/bi0sctf-2026/reverse/dream_away",
    )
    candidates = [
        os.path.join(chal_dir, "challenge", "DR34M.exe"),
        os.path.join(chal_dir, "DR34M.exe"),
    ]
    for path in candidates:
        if os.path.isfile(path):
            return path
    raise FileNotFoundError("DR34M.exe not found")


def extract_exe_params(exe):
    text = next(s for s in exe.sections if b".text" in s.Name)
    code = text.get_data()
    base = exe.OPTIONAL_HEADER.ImageBase
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    md.detail = True
    off = 0x1070 - text.VirtualAddress
    last_ecx = None
    last_r9d = None
    for insn in md.disasm(code[off:off + 0x300], base + 0x1070):
        if insn.mnemonic == "mov" and len(insn.operands) == 2:
            op0, op1 = insn.operands
            if op0.type == capstone.x86.X86_OP_REG and op1.type == capstone.x86.X86_OP_IMM:
                reg = insn.reg_name(op0.reg)
                if reg == "ecx":
                    last_ecx = op1.imm & M32
                elif reg == "r9d":
                    last_r9d = op1.imm & M32
        elif insn.mnemonic == "call" and insn.operands[0].type == capstone.x86.X86_OP_REG:
            if insn.reg_name(insn.operands[0].reg) == "rdi" and last_ecx is not None and last_r9d is not None:
                return last_ecx, last_r9d
    raise RuntimeError("Failed to locate init_pc and mult")


def extract_dll_bytes(exe):
    for e1 in exe.DIRECTORY_ENTRY_RESOURCE.entries:
        if e1.id == 10:
            for e2 in e1.directory.entries:
                if e2.id == 101:
                    for e3 in e2.directory.entries:
                        return exe.get_data(
                            e3.data.struct.OffsetToData,
                            e3.data.struct.Size,
                        )
    raise RuntimeError("Embedded DLL resource not found")


def lcg_next(pc, w0, mult):
    w8 = pc
    for _ in range(10):
        w8 = (w8 * mult + w0) & M32
    return w8


def trace_vm(dll, init_pc, mult):
    data_sec = next(s for s in dll.sections if b".data" in s.Name)
    d = data_sec.get_data()
    t1 = {}
    for i in range(367):
        k, idx = struct.unpack_from("<II", d, 0x50 + i * 8)
        t1[k] = idx
    t2 = [struct.unpack_from("<Q", d, 0xBD0 + i * 8)[0] for i in range(368)]

    md = capstone.Cs(capstone.CS_ARCH_ARM64, capstone.CS_MODE_ARM)
    md.detail = True

    def decode_pc(pc):
        dec = t2[t1[pc]] ^ ((pc << 32) | pc)
        return dec & M32, (dec >> 32) & M32

    pc = init_pc
    regs = {}
    arx_constants = []
    arx_rots = []
    arx_targets = []
    ct_qwords = []
    xtea_delta = None
    xtea_sum = None
    xtea_rounds = None
    step = 0
    in_xtea = False

    while pc in t1 and step < 2000:
        step += 1
        w0, w1 = decode_pc(pc)
        if (w0 & 0xFC000000) == 0x14000000:
            if w1 == pc:
                break
            pc = w1
            continue
        if (w0 & 0xFF000010) == 0x54000000:
            if len(arx_targets) == 2 and not in_xtea:
                pc = lcg_next(pc, w0, mult)
                in_xtea = True
                continue
            break

        insn = next(md.disasm(w0.to_bytes(4, "little"), 0x180001000))
        mn = insn.mnemonic
        ops = insn.operands
        if mn == "mov" and len(ops) == 2 and ops[1].type == capstone.arm64.ARM64_OP_IMM:
            rname = insn.reg_name(ops[0].reg)
            regs[rname] = ops[1].imm & M64
            if in_xtea and rname == "w26" and xtea_rounds is None:
                xtea_rounds = regs[rname]
        elif mn == "movk" and len(ops) == 2 and ops[1].type == capstone.arm64.ARM64_OP_IMM:
            rname = insn.reg_name(ops[0].reg)
            shift = ops[1].shift.value
            imm = ops[1].imm & 0xFFFF
            cur = regs.get(rname, 0) & ~(0xFFFF << shift)
            regs[rname] = (cur | (imm << shift)) & M64
            if shift == 48 and not in_xtea:
                if rname in ("x7", "x8", "x9") and len(arx_constants) < 3:
                    arx_constants.append(regs[rname])
                elif rname in ("x7", "x8") and len(arx_targets) < 2:
                    arx_targets.append(regs[rname])
            elif in_xtea and shift == 16:
                if rname == "w25" and xtea_delta is None:
                    xtea_delta = regs[rname] & M32
                elif rname == "w24" and xtea_sum is None:
                    xtea_sum = regs[rname] & M32
        elif mn == "ror" and not in_xtea and len(ops) == 3:
            arx_rots.append(ops[2].imm)
        elif mn == "str" and in_xtea and len(ops) == 2:
            if insn.reg_name(ops[0].reg) == "x5" and len(ct_qwords) < 5:
                ct_qwords.append(regs["x5"])
        elif mn == "subs" and in_xtea and insn.reg_name(ops[0].reg) == "w26":
            break

        pc = lcg_next(pc, w0, mult)

    return arx_constants, arx_rots, arx_targets, ct_qwords, xtea_delta, xtea_sum, xtea_rounds


def invert_arx(arx_constants, arx_rots, arx_targets):
    k0, k1, k2 = arx_constants
    r0, r1, r2 = arx_rots
    x5, x6 = arx_targets

    x5 = (x5 - k2) & M64
    x5 = rol64(x5, r2)
    x5 ^= x6

    x6 = (x6 - k1) & M64
    x6 = rol64(x6, r1)
    x6 ^= x5

    x5 = (x5 - k0) & M64
    x5 = rol64(x5, r0)
    x5 ^= x6

    inp = struct.pack("<QQ", x5, x6)

    a, b = struct.unpack("<QQ", inp)
    a ^= b
    a = ror64(a, r0)
    a = (a + k0) & M64
    b ^= a
    b = ror64(b, r1)
    b = (b + k1) & M64
    a ^= b
    a = ror64(a, r2)
    a = (a + k2) & M64
    assert a == arx_targets[0] and b == arx_targets[1]
    return inp


def decrypt_xtea(ct_qwords, key_bytes, delta, init_sum, rounds):
    key = struct.unpack("<4I", key_bytes)
    ct = b"".join(struct.pack("<Q", q) for q in ct_qwords)
    pt = bytearray()
    for off in range(0, len(ct), 8):
        v0, v1 = struct.unpack_from("<2I", ct, off)
        s = init_sum
        for _ in range(rounds):
            v1 = (v1 - ((((v0 << 4) ^ (v0 >> 5)) + v0) ^ (s + key[(s >> 11) & 3]))) & M32
            s = (s - delta) & M32
            v0 = (v0 - ((((v1 << 4) ^ (v1 >> 5)) + v1) ^ (s + key[s & 3]))) & M32
        pt.extend(struct.pack("<2I", v0, v1))
    return bytes(pt).rstrip(b"\x00").decode("ascii")


def solve():
    exe_path = find_binary()
    exe = pefile.PE(exe_path)
    init_pc, mult = extract_exe_params(exe)
    dll = pefile.PE(data=extract_dll_bytes(exe))
    arx_constants, arx_rots, arx_targets, ct_qwords, delta, init_sum, rounds = trace_vm(
        dll, init_pc, mult
    )
    key_bytes = invert_arx(arx_constants, arx_rots, arx_targets)
    body = decrypt_xtea(ct_qwords, key_bytes, delta, init_sum, rounds)
    print(f"bi0sCTF{{{body}}}")


if __name__ == "__main__":
    solve()
