import json
import os
import re
import socket
import struct
import sys
from urllib.parse import urlparse


def find_elf_path():
    candidates = []
    env_dir = os.environ.get("CTF_CHALLENGE_DIR")
    if env_dir:
        candidates.append(os.path.join(env_dir, "challenge", "tempo.elf"))
        candidates.append(os.path.join(env_dir, "tempo.elf"))
    script_dir = os.path.dirname(os.path.abspath(__file__))
    candidates.append(os.path.join(script_dir, "challenge", "tempo.elf"))
    candidates.append(os.path.join(script_dir, "tempo.elf"))
    candidates.append(os.path.join(os.getcwd(), "challenge", "tempo.elf"))
    candidates.append(os.path.join(os.getcwd(), "tempo.elf"))
    candidates.append(os.path.join("/home/light/Workspace/CTF/bi0sctf-2026/hardware/Tempo", "challenge", "tempo.elf"))
    for p in candidates:
        if os.path.isfile(p):
            return p
    raise FileNotFoundError("challenge/tempo.elf not found")


def parse_elf32(elf_path):
    with open(elf_path, "rb") as f:
        blob = f.read()
    if blob[:4] != b"\x7fELF" or blob[4] != 1 or blob[5] != 1:
        raise ValueError("Expected little-endian ELF32")
    e_entry, e_phoff, e_shoff = struct.unpack_from("<III", blob, 24)
    e_phentsize, e_phnum, e_shentsize, e_shnum, e_shstrndx = struct.unpack_from("<HHHHH", blob, 42)

    load_segments = []
    for i in range(e_phnum):
        off = e_phoff + i * e_phentsize
        p_type, p_offset, p_vaddr, p_paddr, p_filesz, p_memsz, p_flags, _ = struct.unpack_from("<IIIIIIII", blob, off)
        if p_type == 1:
            load_segments.append(
                {
                    "vaddr": p_vaddr,
                    "paddr": p_paddr,
                    "filesz": p_filesz,
                    "memsz": p_memsz,
                    "flags": p_flags,
                }
            )

    raw_sections = []
    for i in range(e_shnum):
        off = e_shoff + i * e_shentsize
        fields = struct.unpack_from("<IIIIIIIIII", blob, off)
        raw_sections.append(fields)

    shstr_off = raw_sections[e_shstrndx][4]
    shstr_size = raw_sections[e_shstrndx][5]
    shstr_blob = blob[shstr_off : shstr_off + shstr_size]

    sections = {}
    progbits_ranges = []
    for sh_name, sh_type, sh_flags, sh_addr, sh_offset, sh_size, _, _, _, _ in raw_sections:
        end = shstr_blob.find(b"\x00", sh_name)
        name = shstr_blob[sh_name:end].decode("ascii", errors="replace")
        data = b"" if sh_type == 8 else blob[sh_offset : sh_offset + sh_size]
        sections[name] = {
            "type": sh_type,
            "flags": sh_flags,
            "addr": sh_addr,
            "size": sh_size,
            "data": data,
        }
        if sh_type != 8 and (sh_flags & 0x2) and sh_size > 0:
            progbits_ranges.append((name, sh_addr, sh_addr + sh_size))

    return {
        "entry": e_entry,
        "load_segments": load_segments,
        "sections": sections,
        "progbits_ranges": progbits_ranges,
    }


def mix32(x):
    x &= 0xFFFFFFFF
    x ^= x >> 16
    x = (x * 0x7FEB352D) & 0xFFFFFFFF
    x ^= x >> 15
    x = (x * 0x846CA68B) & 0xFFFFFFFF
    x ^= x >> 16
    return x


def inv_mix32(y):
    inv_c2 = pow(0x846CA68B, -1, 1 << 32)
    inv_c1 = pow(0x7FEB352D, -1, 1 << 32)
    x = y & 0xFFFFFFFF
    x ^= x >> 16
    x = (x * inv_c2) & 0xFFFFFFFF
    x ^= (x >> 15) ^ (x >> 30)
    x = (x * inv_c1) & 0xFFFFFFFF
    x ^= x >> 16
    return x


def ror32(x, n):
    x &= 0xFFFFFFFF
    return ((x >> n) | (x << (32 - n))) & 0xFFFFFFFF


def fnv_cmd_pre(cmd):
    sb = 0x811C9DC5
    for ch in cmd[:-1]:
        sb = ((ord(ch) ^ sb) * 0x01000193) & 0xFFFFFFFF
    return (ord(cmd[-1]) ^ sb) & 0xFFFFFFFF


def compute_hw_hash(mmio_vals, tea_delta=0x9E3779B9):
    r2 = tea_delta & 0xFFFFFFFF
    for val in mmio_vals:
        r0 = mix32(val ^ r2)
        r2 = (r0 + ((r2 << 5) & 0xFFFFFFFF) + val) & 0xFFFFFFFF
    return r2


def candidate_lm3s6965_hw_hashes(tea_delta=0x9E3779B9):
    env_val = os.environ.get("CTF_HW_HASH")
    if env_val:
        return [int(env_val, 0) & 0xFFFFFFFF]
    did1 = 0x1073402E
    dc0 = 0x00FF007F
    dc1 = 0x001133FF
    dc2 = 0x030F5317
    dc3 = 0x0F0F87FF
    gpioa_pid0 = 0x00000061
    ssi0_pid0 = 0x00000022
    ssi0_pid1 = 0x00000010
    dc4_options = (0x5000007F, 0x0000007F, 0x000000FF, 0x0000001F, 0x00000000)
    wdt_options = ((0x00000005, 0x00000018), (0x00000024, 0x000000B8), (0x00000000, 0x00000000))
    hashes = []
    seen = set()
    for wdt_pid0, wdt_pid1 in wdt_options:
        for dc4 in dc4_options:
            mmio_vals = [
                did1,
                dc0,
                dc1,
                dc2,
                dc3,
                dc4,
                gpioa_pid0,
                ssi0_pid0,
                ssi0_pid1,
                wdt_pid0,
                wdt_pid1,
            ]
            h = compute_hw_hash(mmio_vals, tea_delta)
            if h not in seen:
                seen.add(h)
                hashes.append(h)
    return hashes


def build_sbox(hw_hash, tea_delta=0x9E3779B9):
    sbox = list(range(256))
    r0 = hw_hash & 0xFFFFFFFF
    for n in range(256, 1, -1):
        r0 = mix32((r0 + tea_delta) & 0xFFFFFFFF)
        j = r0 % n
        sbox[n - 1], sbox[j] = sbox[j], sbox[n - 1]
    return sbox


def apply_sbox(val, sbox):
    b0 = sbox[val & 0xFF]
    b1 = sbox[(val >> 8) & 0xFF]
    b2 = sbox[(val >> 16) & 0xFF]
    b3 = sbox[(val >> 24) & 0xFF]
    return (b3 << 24) | (b2 << 16) | (b1 << 8) | b0


def derive_keys(hw_hash, w, tea_delta=0x9E3779B9):
    keys = []
    for i in range(6):
        inner = mix32(hw_hash ^ w[i])
        k = mix32((tea_delta * i + inner) & 0xFFFFFFFF)
        keys.append(k)
    return keys


class TempoProtocolClient:
    def __init__(self, hw_hash, tea_delta=0x9E3779B9):
        self.hw_hash = hw_hash & 0xFFFFFFFF
        self.tea_delta = tea_delta & 0xFFFFFFFF
        self.sbox = build_sbox(self.hw_hash, self.tea_delta)

    def make_sync(self, nonce):
        resp = mix32(((nonce * 0x85EBCA6B) & 0xFFFFFFFF) ^ self.hw_hash ^ 0x27D4EB2D)
        return f"sync {resp:08x}", resp

    def recover_salt(self, nonce, sync_ack):
        return inv_mix32(sync_ack) ^ nonce ^ 0xA1A1A1A1

    def make_bind(self, sync_resp, sync_ack):
        resp = mix32(self.hw_hash ^ ((0xC2B2AE35 * ror32(sync_ack ^ sync_resp, 19)) & 0xFFFFFFFF))
        return f"bind {resp:08x}", resp

    def make_open(self, bind_resp, bind_ack):
        raw = self.hw_hash ^ bind_ack ^ ror32(bind_resp, 23)
        resp = mix32((0x7F4A7C15 + apply_sbox(raw, self.sbox)) & 0xFFFFFFFF)
        return f"open {resp:08x}", resp


class TempoFirmwareSim:
    def __init__(self, mmio_vals, salt, w, ct_blocks, mode_table, tea_delta=0x9E3779B9):
        self.tea_delta = tea_delta
        self.hw_hash = compute_hw_hash(mmio_vals, tea_delta)
        self.salt = salt & 0xFFFFFFFF
        self.keys = derive_keys(self.hw_hash, w, tea_delta)
        self.sbox = build_sbox(self.hw_hash, tea_delta)
        self.ct_blocks = ct_blocks
        self.mode_table = mode_table
        self.curr_nonce = 0
        self.prev_nonce = 0
        self.state = 0
        self.deadline = 0
        self.sync_resp = 0
        self.sync_ack = 0
        self.bind_resp = 0
        self.bind_ack = 0
        self.unlocked_ts = 0

    def tick_nonce(self, uptime):
        self.prev_nonce = self.curr_nonce
        self.curr_nonce = mix32(uptime ^ self.hw_hash ^ self.salt ^ 0x5BD1E995) | 1
        return self.curr_nonce

    def handle_line(self, line, uptime):
        if " " not in line:
            self.state = 0
            return "?"
        cmd, arg_s = line.split(" ", 1)
        if not (1 <= len(arg_s) <= 8):
            self.state = 0
            return "?"
        try:
            arg = int(arg_s, 16)
        except ValueError:
            self.state = 0
            return "?"
        if self.state != 0 and (uptime - self.deadline) > 0:
            self.state = 0
        h = fnv_cmd_pre(cmd)
        if h == 0xC0589A3E:
            matched_nonce = None
            for cand in (self.curr_nonce, self.prev_nonce):
                expected = mix32(((cand * 0x85EBCA6B) & 0xFFFFFFFF) ^ self.hw_hash ^ 0x27D4EB2D)
                if arg == expected:
                    matched_nonce = cand
                    break
            if matched_nonce is None:
                self.state = 0
                return "?"
            self.sync_resp = arg
            self.sync_ack = mix32(self.salt ^ matched_nonce ^ 0xA1A1A1A1)
            self.state = 1
            self.deadline = uptime + 1500
            return f"ACK: {self.sync_ack:08x}"
        if h == 0x5ACAD8DA and self.state == 1:
            expected = mix32(self.hw_hash ^ ((0xC2B2AE35 * ror32(self.sync_ack ^ self.sync_resp, 19)) & 0xFFFFFFFF))
            if arg != expected:
                self.state = 0
                return "?"
            self.bind_resp = arg
            self.bind_ack = mix32(self.sync_ack ^ self.salt ^ self.sync_resp ^ 0x5C5C5C5C)
            self.state = 2
            self.deadline = uptime + 1500
            return f"ACK: {self.bind_ack:08x}"
        if h == 0xAE2289B3 and self.state == 2:
            raw = self.hw_hash ^ self.bind_ack ^ ror32(self.bind_resp, 23)
            expected = mix32((0x7F4A7C15 + apply_sbox(raw, self.sbox)) & 0xFFFFFFFF)
            if arg != expected:
                self.state = 0
                return "?"
            self.state = 0
            self.unlocked_ts = uptime
            return None
        self.state = 0
        return "?"

    def collect(self, uptime):
        mode = 1 if (self.unlocked_ts != 0 and (uptime - self.unlocked_ts) <= 0x95) else 0
        out = bytearray()
        for task in range(5):
            m = mode if task == 1 else 0
            idx = self.mode_table[task * 2 + m]
            pt = self.ct_blocks[idx] ^ self.keys[idx]
            out.extend(struct.pack("<I", pt))
        return mode == 1, bytes(out)


def extract_firmware_params(elf_info):
    ro = elf_info["sections"]["rodata"]
    ro_addr = ro["addr"]
    ro_data = ro["data"]
    tx = elf_info["sections"]["text"]
    tx_addr = tx["addr"]
    tx_data = tx["data"]

    mmio_addrs = [
        struct.unpack_from("<I", ro_data, (0x337C - ro_addr) + 4 * i)[0]
        for i in range(11)
    ]
    mode_table = list(ro_data[0x3993 - ro_addr : 0x3993 - ro_addr + 10])
    ct_blocks = [
        struct.unpack_from("<I", ro_data, (0x399D - ro_addr) + 4 * i)[0]
        for i in range(6)
    ]

    tea_delta = struct.unpack_from("<I", tx_data, 0x04E8 - tx_addr)[0]
    fnv_init = struct.unpack_from("<I", tx_data, 0x09A4 - tx_addr)[0]
    h_sync = struct.unpack_from("<I", tx_data, 0x09A8 - tx_addr)[0]
    h_bind = struct.unpack_from("<I", tx_data, 0x09AC - tx_addr)[0]
    h_open = struct.unpack_from("<I", tx_data, 0x0994 - tx_addr)[0]

    assert tea_delta == 0x9E3779B9
    assert fnv_init == 0x811C9DC5
    assert fnv_cmd_pre("sync") == h_sync
    assert fnv_cmd_pre("bind") == h_bind
    assert fnv_cmd_pre("open") == h_open
    assert mode_table == [0, 0, 1, 2, 3, 3, 4, 4, 5, 5]

    secret_lo, secret_hi = 0x2000FFE0, 0x2000FFFC
    covered_by_load = any(
        not (seg["vaddr"] + seg["memsz"] <= secret_lo or seg["vaddr"] >= secret_hi)
        for seg in elf_info["load_segments"]
    )
    covered_by_progbits = any(
        not (hi <= secret_lo or lo >= secret_hi)
        for _, lo, hi in elf_info["progbits_ranges"]
    )

    return {
        "entry": hex(elf_info["entry"]),
        "tea_delta": tea_delta,
        "mmio_addrs": [hex(a) for a in mmio_addrs],
        "mode_table": mode_table,
        "ct_blocks": ct_blocks,
        "secret_covered_by_load": covered_by_load,
        "secret_covered_by_progbits": covered_by_progbits,
    }


def resolve_remote_endpoint():
    host = os.environ.get("CTF_HOST") or os.environ.get("REMOTE_HOST")
    port = os.environ.get("CTF_PORT") or os.environ.get("REMOTE_PORT")
    if host and port:
        return host.strip(), int(port.strip())
    if host and ":" in host:
        h, p = host.rsplit(":", 1)
        if h.strip() and p.strip().isdigit():
            return h.strip(), int(p.strip())
    url = os.environ.get("CTF_TARGET_URL")
    if url:
        raw = url.strip()
        parts = raw.split()
        if len(parts) >= 2 and parts[-1].isdigit() and "://" not in parts[-2]:
            return parts[-2], int(parts[-1])
        target = raw if "://" in raw else f"tcp://{raw}"
        parsed = urlparse(target)
        if parsed.hostname and parsed.port:
            return parsed.hostname, int(parsed.port)
    return None, None


def read_until_reply(f, max_lines=24):
    last_nonce = None
    for _ in range(max_lines):
        resp_line = f.readline()
        if not resp_line:
            return "eof", None, last_nonce
        stripped = resp_line.strip()
        if stripped == "?":
            return "nak", None, last_nonce
        am = re.search(r"ACK:\s*([0-9a-fA-F]{8})", resp_line)
        if am:
            return "ack", int(am.group(1), 16), last_nonce
        fm = re.search(r"FLAG:\s*([^\r\n]+)", resp_line)
        if fm:
            return "flag", fm.group(1).strip(), last_nonce
        nm = re.search(r"NONCE:\s*([0-9a-fA-F]{8})", resp_line)
        if nm:
            last_nonce = int(nm.group(1), 16)
    return "timeout", None, last_nonce


def solve_remote(host, port, params):
    clients = [TempoProtocolClient(h, params["tea_delta"]) for h in candidate_lm3s6965_hw_hashes(params["tea_delta"])]
    locked_client = clients[0] if len(clients) == 1 else None

    with socket.create_connection((host, port), timeout=10.0) as sock:
        f = sock.makefile("r", encoding="ascii", errors="replace")
        pending_nonce = None
        while True:
            if pending_nonce is not None:
                nonce = pending_nonce
                pending_nonce = None
            else:
                line = f.readline()
                if not line:
                    break
                fm = re.search(r"FLAG:\s*([^\r\n]+)", line)
                if fm:
                    print(fm.group(1).strip())
                    return True
                nm = re.search(r"NONCE:\s*([0-9a-fA-F]{8})", line)
                if not nm:
                    continue
                nonce = int(nm.group(1), 16)

            probe_list = [locked_client] if locked_client is not None else clients
            active_client = None
            sync_resp = None
            sync_ack = None

            for cand_client in probe_list:
                sync_cmd, cand_resp = cand_client.make_sync(nonce)
                sock.sendall((sync_cmd + "\n").encode("ascii"))
                kind, val, newer_nonce = read_until_reply(f)
                if newer_nonce is not None:
                    nonce = newer_nonce
                if kind == "flag":
                    print(val)
                    return True
                if kind == "ack":
                    active_client = cand_client
                    locked_client = cand_client
                    sync_resp = cand_resp
                    sync_ack = val
                    break
                if kind == "eof":
                    return False

            if active_client is None or sync_ack is None:
                continue

            bind_cmd, bind_resp = active_client.make_bind(sync_resp, sync_ack)
            sock.sendall((bind_cmd + "\n").encode("ascii"))
            kind, bind_ack, newer_nonce = read_until_reply(f)
            if kind == "flag":
                print(bind_ack)
                return True
            if kind != "ack":
                pending_nonce = newer_nonce
                continue

            open_cmd, _ = active_client.make_open(bind_resp, bind_ack)
            sock.sendall((open_cmd + "\n").encode("ascii"))
            seen_nonces = 0
            for _ in range(48):
                out_line = f.readline()
                if not out_line:
                    return False
                if out_line.strip() == "?":
                    break
                fm = re.search(r"FLAG:\s*([^\r\n]+)", out_line)
                if fm:
                    print(fm.group(1).strip())
                    return True
                nm = re.search(r"NONCE:\s*([0-9a-fA-F]{8})", out_line)
                if nm:
                    pending_nonce = int(nm.group(1), 16)
                    seen_nonces += 1
                    if seen_nonces >= 2:
                        break
    return False


def run_offline_verification(params):
    mmio_vals = [
        0x1073402E,
        0x00FF007F,
        0x001133FF,
        0x030F5317,
        0x0F0F87FF,
        0x5000007F,
        0x00000061,
        0x00000022,
        0x00000010,
        0x00000005,
        0x00000018,
    ]
    hw_hash = compute_hw_hash(mmio_vals, params["tea_delta"])
    cand_hashes = candidate_lm3s6965_hw_hashes(params["tea_delta"])
    assert hw_hash in cand_hashes

    salt = 0xCAFEBABE
    payload = b"TEST_VECTOR_01234567"
    chunks = [struct.unpack("<I", payload[4 * i : 4 * (i + 1)])[0] for i in range(5)]
    target_indices = [0, 2, 3, 4, 5]
    w = [0] * 6
    for chunk_idx, key_idx in enumerate(target_indices):
        desired_key = params["ct_blocks"][key_idx] ^ chunks[chunk_idx]
        inner = (inv_mix32(desired_key) - (params["tea_delta"] * key_idx)) & 0xFFFFFFFF
        w[key_idx] = hw_hash ^ inv_mix32(inner)
    w[1] = 0xDEADBEEF

    sim = TempoFirmwareSim(mmio_vals, salt, w, params["ct_blocks"], params["mode_table"], params["tea_delta"])
    client = TempoProtocolClient(hw_hash, params["tea_delta"])

    n1 = sim.tick_nonce(100)
    n2 = sim.tick_nonce(200)
    wrong_client = TempoProtocolClient(hw_hash ^ 1, params["tea_delta"])
    bad_sync, _ = wrong_client.make_sync(n1)
    assert sim.handle_line(bad_sync, 205) == "?"

    sync_cmd, sync_resp = client.make_sync(n1)
    ack1 = sim.handle_line(sync_cmd, 210)
    assert ack1 and ack1.startswith("ACK: ")
    sync_ack = int(ack1[5:], 16)
    assert client.recover_salt(n1, sync_ack) == salt

    bind_cmd, bind_resp = client.make_bind(sync_resp, sync_ack)
    ack2 = sim.handle_line(bind_cmd, 220)
    assert ack2 and ack2.startswith("ACK: ")
    bind_ack = int(ack2[5:], 16)

    open_cmd, _ = client.make_open(bind_resp, bind_ack)
    assert sim.handle_line(open_cmd, 230) is None
    unlocked, assembled = sim.collect(230 + 149)
    assert unlocked and assembled == payload
    locked_after, assembled_late = sim.collect(230 + 150)
    assert (not locked_after) and assembled_late != payload
    assert all(inv_mix32(mix32(v)) == v for v in (0, 1, 0x9E3779B9, 0xFFFFFFFF, hw_hash, n2))

    report = {
        "elf_entry": params["entry"],
        "lm3s6965evb_default_hw_hash": f"0x{hw_hash:08x}",
        "lm3s6965evb_candidate_count": len(cand_hashes),
        "secret_covered_by_load": params["secret_covered_by_load"],
        "secret_covered_by_progbits": params["secret_covered_by_progbits"],
        "protocol_roundtrip_verified": True,
        "offline_flag_recovery_possible": False,
        "reason": "Runtime SRAM secrets at 0x2000ffe0-0x2000fff8 and live QEMU endpoint are not present in tempo.elf",
    }
    print(json.dumps(report))


def main():
    elf_path = find_elf_path()
    elf_info = parse_elf32(elf_path)
    params = extract_firmware_params(elf_info)
    host, port = resolve_remote_endpoint()
    if host and port:
        ok = solve_remote(host, port, params)
        sys.exit(0 if ok else 1)
    run_offline_verification(params)


if __name__ == "__main__":
    main()
