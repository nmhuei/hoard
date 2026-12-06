import os
import struct
import pefile
import capstone


MASK64 = 0xFFFFFFFFFFFFFFFF
MASK32 = 0xFFFFFFFF


def rol64(x, r):
    return ((x << r) | (x >> (64 - r))) & MASK64


def find_exe():
    cdir = os.environ.get("CTF_CHALLENGE_DIR", "")
    paths = []
    if cdir:
        paths.append(os.path.join(cdir, "challenge", "DR34M.exe"))
        paths.append(os.path.join(cdir, "DR34M.exe"))
    paths.append(os.path.join("challenge", "DR34M.exe"))
    paths.append("DR34M.exe")
    for p in paths:
        if os.path.isfile(p):
            return p
    raise FileNotFoundError("DR34M.exe not found")


def next_hash(pc, d0, k):
    w8 = pc
    for _ in range(10):
        w8 = (w8 * k + d0) & MASK32
    return w8


def hensellift_k(pc0, d0, candidates):
    def f(pc, d, k, mod):
        w = pc
        for _ in range(10):
            w = (w * k + d) % mod
        return w

    found = []
    for tgt in candidates:
        sols = [0, 1]
        for bit in range(1, 32):
            mod = 1 << (bit + 1)
            tmod = tgt % mod
            nsols = []
            for s in sols:
                for hi in (0, 1 << bit):
                    k = s | hi
                    if f(pc0, d0, k, mod) == tmod:
                        nsols.append(k)
            sols = nsols
            if not sols:
                break
        for k in sols:
            if k != 0xFFFFFFFF:
                found.append(k)
    return found


def trace_cfg(table, start_pc, k):
    visited = {}
    stack = [start_pc]
    while stack:
        pc = stack.pop()
        if pc in visited or pc not in table:
            continue
        d0, d1 = table[pc]
        if (d0 & 0xFC000000) == 0x14000000:
            succs = [] if d1 == pc else [d1]
        elif (d0 & 0xFF000010) == 0x54000000 and (d0 & 0xF) != 0xF:
            succs = [next_hash(pc, d0, k), d1]
        else:
            succs = [next_hash(pc, d0, k)]
        visited[pc] = (d0, d1, succs)
        for s in succs:
            if s not in visited:
                stack.append(s)
    return visited


def extract_exe_params(exe):
    eimg = exe.get_memory_mapped_image()
    ebase = exe.OPTIONAL_HEADER.ImageBase
    mdx = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    entry_rva = exe.OPTIONAL_HEADER.AddressOfEntryPoint
    init_pc = 0x11223344
    init_k = 0x85EBCA6B
    insns = list(mdx.disasm(eimg[0x1070:0x1367], ebase + 0x1070))
    for i, ins in enumerate(insns):
        if ins.mnemonic == "call" and ins.op_str == "rdi" and i >= 4:
            for prev in insns[max(0, i - 6):i]:
                if prev.mnemonic == "mov" and prev.op_str.startswith("ecx, "):
                    init_pc = int(prev.op_str.split(", ")[1], 0)
                elif prev.mnemonic == "mov" and prev.op_str.startswith("r9d, "):
                    init_k = int(prev.op_str.split(", ")[1], 0)
            break
    dll_bytes = b""
    for entry in exe.DIRECTORY_ENTRY_RESOURCE.entries:
        if entry.id == 10:
            for res in entry.directory.entries:
                if res.id == 101:
                    d = res.directory.entries[0].data.struct
                    dll_bytes = eimg[d.OffsetToData:d.OffsetToData + d.Size]
    return init_pc, init_k, dll_bytes


def extract_dll_table(dll_bytes):
    dll = pefile.PE(data=dll_bytes)
    dimg = dll.get_memory_mapped_image()
    dbase = dll.OPTIONAL_HEADER.ImageBase
    disp_rva = None
    for exp in dll.DIRECTORY_ENTRY_EXPORT.symbols:
        if exp.name and exp.name.decode() == "dispatcher":
            disp_rva = exp.address
            break
    mdx = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    for ins in mdx.disasm(dimg[disp_rva:disp_rva + 0x20], dbase + disp_rva):
        if ins.mnemonic == "jmp":
            disp_rva = int(ins.op_str, 0) - dbase
            break

    mda = capstone.Cs(capstone.CS_ARCH_ARM64, capstone.CS_MODE_ARM)
    disp_insns = list(mda.disasm(dimg[disp_rva:disp_rva + 0xA0], dbase + disp_rva))
    regs = {}
    tbl_rva = 0x9050
    enc_rva = 0x9BD0
    count = 0x16F
    for idx, ins in enumerate(disp_insns):
        if ins.mnemonic == "adrp":
            r, imm = ins.op_str.split(", ")
            regs[r.strip()] = int(imm.strip().lstrip("#"), 0)
        elif ins.mnemonic == "add" and ", #" in ins.op_str:
            parts = [p.strip() for p in ins.op_str.split(",")]
            if len(parts) == 3 and parts[1] in regs and parts[2].startswith("#"):
                addr = regs[parts[1]] + int(parts[2][1:], 0)
                if parts[0] == "x9":
                    tbl_rva = addr - dbase
                elif parts[0] == "x8" and idx > 12:
                    enc_rva = addr - dbase
        elif ins.mnemonic == "cmp" and ins.op_str.startswith("w8, #"):
            count = int(ins.op_str.split("#")[1], 0) + 1

    table = {}
    for i in range(count):
        pc, idx = struct.unpack("<II", dimg[tbl_rva + i * 8:tbl_rva + i * 8 + 8])
        w0, w1 = struct.unpack("<II", dimg[enc_rva + idx * 8:enc_rva + idx * 8 + 8])
        table[pc] = (w0 ^ pc, w1 ^ pc)
    return table


def parse_mov_val(insns, stop_on_eor=False):
    consts = {}
    tconsts = {}
    seen_eor = False
    for ins in insns:
        if ins.mnemonic == "eor":
            seen_eor = True
        if ins.mnemonic == "mov" and ins.op_str.startswith("x"):
            dst, imm = ins.op_str.split(", ")
            if imm.startswith("#"):
                tgt = tconsts if (stop_on_eor and seen_eor) else consts
                tgt[dst] = int(imm[1:], 0)
        elif ins.mnemonic == "movk" and ins.op_str.startswith("x"):
            parts = [p.strip() for p in ins.op_str.split(",")]
            dst = parts[0]
            imm = int(parts[1][1:], 0)
            shift = int(parts[2].split("#")[1], 0)
            tgt = tconsts if (stop_on_eor and seen_eor) else consts
            tgt[dst] = (tgt.get(dst, 0) & ~(0xFFFF << shift)) | (imm << shift)
    return consts, tconsts


def xtea_decrypt(blocks, key_bytes, delta, init_sum, rounds):
    key = struct.unpack("<4I", key_bytes)
    out = bytearray()
    for blk in blocks:
        v0 = blk & MASK32
        v1 = (blk >> 32) & MASK32
        s = init_sum
        for _ in range(rounds):
            v1 = (v1 - (((((v0 << 4) ^ (v0 >> 5)) + v0) ^ (s + key[(s >> 11) & 3])) & MASK32)) & MASK32
            s = (s - delta) & MASK32
            v0 = (v0 - (((((v1 << 4) ^ (v1 >> 5)) + v1) ^ (s + key[s & 3])) & MASK32)) & MASK32
        out += struct.pack("<2I", v0, v1)
    return bytes(out).rstrip(b"\x00")


def solve():
    exe = pefile.PE(find_exe())
    init_pc1, k1, dll_bytes = extract_exe_params(exe)
    table = extract_dll_table(dll_bytes)

    vis1 = trace_cfg(table, init_pc1, k1)
    unreach = set(table.keys()) - set(vis1.keys())

    mda = capstone.Cs(capstone.CS_ARCH_ARM64, capstone.CS_MODE_ARM)
    branch_targets = set()
    for pc in unreach:
        d0, d1 = table[pc]
        if (d0 & 0xFC000000) == 0x14000000 and d1 != pc:
            branch_targets.add(d1)
        elif (d0 & 0xFF000010) == 0x54000000 and (d0 & 0xF) != 0xF:
            branch_targets.add(d1)

    pc2_start = None
    k2 = None
    for cand_pc in sorted(unreach - branch_targets):
        d0, d1 = table[cand_pc]
        ins = list(mda.disasm(struct.pack("<II", d0, d1), 0x180001000))
        if ins and ins[0].mnemonic == "sub" and ins[0].op_str.startswith("sp, sp,"):
            for k in hensellift_k(cand_pc, d0, unreach):
                if len(trace_cfg(table, cand_pc, k)) == len(unreach):
                    pc2_start = cand_pc
                    k2 = k
                    break
        if k2 is not None:
            break

    vis2 = trace_cfg(table, pc2_start, k2)
    linear_insns = []
    cur = pc2_start
    while True:
        d0, d1, succs = vis2[cur]
        ins = list(mda.disasm(struct.pack("<II", d0, d1), 0x180001000))[0]
        linear_insns.append(ins)
        if len(succs) != 1:
            break
        cur = succs[0]

    arx_consts, t_consts = parse_mov_val(linear_insns, stop_on_eor=True)
    rors = [int(ins.op_str.split("#")[1], 0) for ins in linear_insns if ins.mnemonic == "ror"]

    fall_pc = vis2[cur][2][0]
    xtea_blocks = []
    regs = {}
    delta = 0x9E3779B9
    nblocks = 4
    fcur = fall_pc
    for _ in range(30):
        d0, d1, succs = vis2[fcur]
        ins = list(mda.disasm(struct.pack("<II", d0, d1), 0x180001000))[0]
        if ins.mnemonic == "mov" and ins.op_str.startswith("x"):
            dst, imm = ins.op_str.split(", ")
            if imm.startswith("#"):
                regs[dst] = int(imm[1:], 0)
        elif ins.mnemonic == "movk" and ins.op_str.startswith("x"):
            parts = [p.strip() for p in ins.op_str.split(",")]
            dst = parts[0]
            imm = int(parts[1][1:], 0)
            shift = int(parts[2].split("#")[1], 0)
            regs[dst] = (regs.get(dst, 0) & ~(0xFFFF << shift)) | (imm << shift)
        elif ins.mnemonic == "str" and ins.op_str.startswith("x5"):
            xtea_blocks.append(regs["x5"])
        elif ins.mnemonic == "mov" and ins.op_str.startswith("w21, #"):
            nblocks = int(ins.op_str.split("#")[1], 0)
        elif ins.mnemonic == "mov" and ins.op_str.startswith("w25, #"):
            delta = int(ins.op_str.split("#")[1], 0)
        elif ins.mnemonic == "movk" and ins.op_str.startswith("w25, #"):
            parts = [p.strip() for p in ins.op_str.split(",")]
            imm = int(parts[1][1:], 0)
            shift = int(parts[2].split("#")[1], 0)
            delta = (delta & ~(0xFFFF << shift)) | (imm << shift)
        if len(succs) != 1:
            break
        fcur = succs[0]

    loop_hdr = vis2[fcur][2][0]
    init_sum = 0xC6EF3720
    rounds = 32
    lcur = loop_hdr
    lregs = {}
    for _ in range(10):
        d0, d1, succs = vis2[lcur]
        ins = list(mda.disasm(struct.pack("<II", d0, d1), 0x180001000))[0]
        if ins.mnemonic == "mov" and ins.op_str.startswith("w24, #"):
            lregs["w24"] = int(ins.op_str.split("#")[1], 0)
        elif ins.mnemonic == "movk" and ins.op_str.startswith("w24, #"):
            parts = [p.strip() for p in ins.op_str.split(",")]
            imm = int(parts[1][1:], 0)
            shift = int(parts[2].split("#")[1], 0)
            lregs["w24"] = (lregs.get("w24", 0) & ~(0xFFFF << shift)) | (imm << shift)
        elif ins.mnemonic == "mov" and ins.op_str.startswith("w26, #"):
            rounds = int(ins.op_str.split("#")[1], 0)
        if len(succs) != 1:
            break
        lcur = succs[0]
    if "w24" in lregs:
        init_sum = lregs["w24"]

    x5 = t_consts["x7"]
    x6 = t_consts["x8"]
    x5 = rol64((x5 - arx_consts["x9"]) & MASK64, rors[2]) ^ x6
    x6 = rol64((x6 - arx_consts["x8"]) & MASK64, rors[1]) ^ x5
    x5 = rol64((x5 - arx_consts["x7"]) & MASK64, rors[0]) ^ x6
    key_bytes = struct.pack("<QQ", x5, x6)

    flag = xtea_decrypt(xtea_blocks[:nblocks], key_bytes, delta, init_sum, rounds).decode()
    print(flag)


if __name__ == "__main__":
    solve()
