import os
import re
import struct
import zipfile


def find_challenge_dir():
    env_dir = os.environ.get("CTF_CHALLENGE_DIR")
    if env_dir and os.path.isdir(env_dir):
        sub = os.path.join(env_dir, "challenge")
        if os.path.isfile(os.path.join(sub, "classes3.dex")) or os.path.isfile(os.path.join(sub, "blinds.apk")):
            return sub
        return env_dir
    for cand in (".", "challenge", "/home/light/Workspace/CTF/bi0sctf-2026/mobile/Blinds/challenge"):
        if os.path.exists(os.path.join(cand, "classes3.dex")) or os.path.exists(os.path.join(cand, "blinds.apk")):
            return cand
    raise FileNotFoundError("challenge directory not found")


def read_artifact(base_dir, rel_path):
    p = os.path.join(base_dir, rel_path)
    if os.path.isfile(p):
        with open(p, "rb") as f:
            return f.read()
    apk_path = os.path.join(base_dir, "blinds.apk")
    if os.path.isfile(apk_path):
        with zipfile.ZipFile(apk_path, "r") as zf:
            return zf.read(rel_path)
    norm_rel = rel_path.replace("\\", "/")
    apk_candidates = []
    for root, _, files in os.walk(base_dir):
        for fn in files:
            full = os.path.join(root, fn)
            if full.replace("\\", "/").endswith("/" + norm_rel):
                with open(full, "rb") as f:
                    return f.read()
            if fn.endswith(".apk"):
                apk_candidates.append(full)
    for ap in apk_candidates:
        with zipfile.ZipFile(ap, "r") as zf:
            if norm_rel in zf.namelist():
                return zf.read(norm_rel)
    raise FileNotFoundError(rel_path)


def extract_dex_params(dex_bytes):
    p50 = b"\x00\x03\x01\x00\x32\x00\x00\x00"
    arrays_50 = []
    idx = 0
    while True:
        hit = dex_bytes.find(p50, idx)
        if hit == -1:
            break
        arrays_50.append(dex_bytes[hit + len(p50):hit + len(p50) + 50])
        idx = hit + len(p50)
    if len(arrays_50) < 2:
        raise ValueError("expected 50-byte DEX arrays not found")
    mask_table = arrays_50[0]
    raw_key_seed = arrays_50[1]

    p_col = b"\x00\x03\x04\x00\x0a\x00\x00\x00"
    col_pos = dex_bytes.find(p_col)
    if col_pos == -1:
        raise ValueError("column order array not found")
    col_order = list(struct.unpack("<10i", dex_bytes[col_pos + len(p_col):col_pos + len(p_col) + 40]))

    clinit_window = dex_bytes[max(0, col_pos - 128):col_pos]
    fna_idx = clinit_window.find(b"\x24\x51")
    if fna_idx == -1:
        raise ValueError("row order filled-new-array not found")
    regs = {}
    pos = max(0, fna_idx - 10)
    while pos + 1 < fna_idx:
        if clinit_window[pos] == 0x12:
            b = clinit_window[pos + 1]
            reg = b & 0x0F
            val = (b >> 4) & 0x0F
            if val >= 8:
                val -= 16
            regs[reg] = val
            pos += 2
        else:
            pos += 1
    args_w = struct.unpack("<HH", clinit_window[fna_idx + 2:fna_idx + 6])
    arg_regs = [
        args_w[1] & 0xF,
        (args_w[1] >> 4) & 0xF,
        (args_w[1] >> 8) & 0xF,
        (args_w[1] >> 12) & 0xF,
        clinit_window[fna_idx + 1] & 0xF,
    ]
    row_order = [regs[r] for r in arg_regs]
    return mask_table, raw_key_seed, row_order, col_order


def parse_qjs_script(script_bytes):
    pos = 1
    n_atoms = 0
    shift = 0
    while True:
        b = script_bytes[pos]
        pos += 1
        n_atoms |= (b & 0x7F) << shift
        if not (b & 0x80):
            break
        shift += 7
    for _ in range(n_atoms):
        l_tag = 0
        shift = 0
        while True:
            b = script_bytes[pos]
            pos += 1
            l_tag |= (b & 0x7F) << shift
            if not (b & 0x80):
                break
            shift += 7
        l = l_tag >> 1
        pos += l * 2 if (l_tag & 1) else l
    fn_chunks = script_bytes[pos:].split(b"\x0e\x43\x06")
    if len(fn_chunks) < 4:
        raise ValueError("expected QuickJS hook functions not found")
    apply_chunk = fn_chunks[-1]
    m_prev = re.search(rb"\x24\x00\x00\xcb\xbf(.)\xcc", apply_chunk, re.S)
    if not m_prev:
        raise ValueError("apply_mask initial previous byte not found")
    init_prev = m_prev.group(1)[0]
    m_idx = re.search(rb"\xbf(.)\xc9\x9b\xbf(.)\x9e\xbf\x32\x9d\xce", apply_chunk, re.S)
    if not m_idx:
        raise ValueError("apply_mask index parameters not found")
    mul_idx = m_idx.group(1)[0]
    add_idx = m_idx.group(2)[0]
    return init_prev, mul_idx, add_idx


def solve_part1(dex_bytes, script_bytes):
    mask_table, raw_key_seed, row_order, col_order = extract_dex_params(dex_bytes)
    init_prev, mul_idx, add_idx = parse_qjs_script(script_bytes)
    prev = init_prev
    unmasked = [0] * 50
    for i in range(50):
        out_b = raw_key_seed[i]
        mixed = (out_b - prev) & 0xFF
        unmasked[i] = mixed ^ mask_table[(mul_idx * i + add_idx) % 50]
        prev = out_b
    orig = [0] * 50
    for i in range(50):
        row = row_order[i % 5]
        col = col_order[i // 5]
        orig[10 * row + col] = unmasked[i]
    return bytes(orig).rstrip(b"\x00").decode("utf-8")


def find_jni_onload_offset(elf_bytes):
    e_shoff = struct.unpack_from("<Q", elf_bytes, 40)[0]
    e_shentsize, e_shnum, e_shstrndx = struct.unpack_from("<HHH", elf_bytes, 58)
    sections = []
    for i in range(e_shnum):
        off = e_shoff + i * e_shentsize
        sh = struct.unpack_from("<IIQQQQIIQQ", elf_bytes, off)
        sections.append(sh)
    shstr_off = sections[e_shstrndx][4]
    by_name = {}
    for sh in sections:
        end = elf_bytes.find(b"\x00", shstr_off + sh[0])
        name = elf_bytes[shstr_off + sh[0]:end].decode("ascii", "ignore")
        by_name[name] = sh
    dynsym = by_name[".dynsym"]
    dynstr = by_name[".dynstr"]
    str_data = elf_bytes[dynstr[4]:dynstr[4] + dynstr[5]]
    for off in range(dynsym[4], dynsym[4] + dynsym[5], 24):
        st_name, st_info, st_other, st_shndx, st_value, st_size = struct.unpack_from("<IBBHQQ", elf_bytes, off)
        end = str_data.find(b"\x00", st_name)
        if str_data[st_name:end] == b"JNI_OnLoad":
            return st_value
    raise ValueError("JNI_OnLoad not found")


def decode_adr(insn, pc):
    if (insn & 0x9F000000) == 0x10000000:
        immlo = (insn >> 29) & 0x3
        immhi = (insn >> 5) & 0x7FFFF
        imm = (immhi << 2) | immlo
        if imm & (1 << 20):
            imm -= 1 << 21
        rd = insn & 0x1F
        return rd, pc + imm
    return None


def decode_bl(insn, pc):
    if (insn & 0xFC000000) == 0x94000000:
        imm = insn & 0x3FFFFFF
        if imm & (1 << 25):
            imm -= 1 << 26
        return pc + (imm << 2)
    return None


def collect_calls_and_adrs(elf_bytes, start, max_insns=220):
    calls = []
    adrs = []
    for k in range(max_insns):
        pc = start + k * 4
        if pc + 4 > len(elf_bytes):
            break
        insn = struct.unpack_from("<I", elf_bytes, pc)[0]
        if insn == 0xD65F03C0:
            break
        bl_t = decode_bl(insn, pc)
        if bl_t is not None:
            calls.append((pc, bl_t))
        adr_t = decode_adr(insn, pc)
        if adr_t is not None:
            adrs.append((pc, adr_t[0], adr_t[1]))
    return calls, adrs


def solve_part2(elf_bytes):
    jni_off = find_jni_onload_offset(elf_bytes)
    jni_calls, _ = collect_calls_and_adrs(elf_bytes, jni_off, 160)
    init_hooks_fn = None
    for idx in range(2, len(jni_calls)):
        if jni_calls[idx - 1][1] == jni_calls[idx - 2][1] and jni_calls[idx][1] != jni_calls[idx - 1][1]:
            init_hooks_fn = jni_calls[idx][1]
            break
    if init_hooks_fn is None:
        raise ValueError("hook setup function not found")

    _, hook_adrs = collect_calls_and_adrs(elf_bytes, init_hooks_fn, 80)
    hook_fns = [target for (_, rd, target) in hook_adrs if rd == 8]
    if len(hook_fns) < 5:
        raise ValueError("expected 5 hook handlers not found")
    hook_rand_fn, hook_random_fn, hook_memcmp_fn = hook_fns[1], hook_fns[3], hook_fns[4]

    rand_calls, _ = collect_calls_and_adrs(elf_bytes, hook_rand_fn, 90)
    rand_gen_fn = rand_calls[-2][1]
    _, rand_adrs = collect_calls_and_adrs(elf_bytes, rand_gen_fn, 70)
    key_off = rand_adrs[0][2]
    dfec_off = rand_adrs[1][2]

    random_calls, _ = collect_calls_and_adrs(elf_bytes, hook_random_fn, 90)
    random_gen_fn = random_calls[-2][1]
    _, random_adrs = collect_calls_and_adrs(elf_bytes, random_gen_fn, 70)
    e0b0_off = random_adrs[1][2]

    memcmp_calls, _ = collect_calls_and_adrs(elf_bytes, hook_memcmp_fn, 110)
    memcmp_gen_fn = None
    for _, target in memcmp_calls:
        _, g_adrs = collect_calls_and_adrs(elf_bytes, target, 40)
        if len(g_adrs) == 2 and g_adrs[1][2] == key_off:
            memcmp_gen_fn = target
            target_enc_off = g_adrs[0][2]
            break
    if memcmp_gen_fn is None:
        raise ValueError("memcmp target generator not found")

    key16 = elf_bytes[key_off:key_off + 16]
    dfec = struct.unpack_from("<49I", elf_bytes, dfec_off)
    e0b0 = struct.unpack_from("<50I", elf_bytes, e0b0_off)
    enc_target = elf_bytes[target_enc_off:target_enc_off + 50]

    buf = [enc_target[i] ^ key16[i % 16] for i in range(50)]
    for i in range(49):
        buf[i] = (buf[i] - buf[i + 1]) & 0xFF
    for i in range(49, 0, -1):
        buf[i] = (buf[i] - buf[i - 1]) & 0xFF
    inv151 = pow(151, -1, 256)
    for i in range(50):
        buf[i] = ((buf[i] - (i ^ 0xA5)) * inv151) & 0xFF
    for i in range(50):
        k32 = struct.unpack("<I", bytes(key16[(i * 4 + m) % 16] for m in range(4)))[0]
        rval = (e0b0[i] ^ k32) & 0x7FFFFFFF
        buf[i] ^= rval & 0xFF
    for i in range(1, 50):
        idx = 49 - i
        k32 = struct.unpack("<I", bytes(key16[(idx * 4 + m) % 16] for m in range(4)))[0]
        rval = (dfec[idx] ^ k32) & 0x7FFFFFFF
        j = rval % (i + 1)
        buf[i], buf[j] = buf[j], buf[i]
    return bytes(buf).rstrip(b"\x00").decode("utf-8")


def main():
    base_dir = find_challenge_dir()
    dex_bytes = read_artifact(base_dir, "classes3.dex")
    script_bytes = read_artifact(base_dir, "lib/arm64-v8a/libfridagadget.script.so")
    elf_bytes = read_artifact(base_dir, "lib/arm64-v8a/libblinds.so")
    part1 = solve_part1(dex_bytes, script_bytes)
    part2 = solve_part2(elf_bytes)
    print(part1 + part2)


if __name__ == "__main__":
    main()
