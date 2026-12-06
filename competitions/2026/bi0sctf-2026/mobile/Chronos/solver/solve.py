import hashlib
import hmac
import os
import sqlite3
import struct
import tempfile
import zipfile
from pathlib import Path
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def read_challenge_asset(rel_path):
    base = Path(
        os.environ.get(
            "CTF_CHALLENGE_DIR",
            "/home/light/Workspace/CTF/bi0sctf-2026/mobile/Chronos/challenge",
        )
    )
    for root in (base, base / "challenge"):
        candidate = root / rel_path
        if candidate.exists():
            return candidate.read_bytes()
    for root in (base, base / "challenge"):
        apk_path = root / "chronos.apk"
        if apk_path.exists():
            with zipfile.ZipFile(apk_path, "r") as apk:
                return apk.read(rel_path)
    raise FileNotFoundError(rel_path)


def extract_engine_bytes():
    imy_bytes = read_challenge_asset("assets/chaquopy/app.imy")
    with tempfile.NamedTemporaryFile(suffix=".imy") as tmp:
        tmp.write(imy_bytes)
        tmp.flush()
        with zipfile.ZipFile(tmp.name, "r") as zf:
            return zf.read("chronos_engine.py").decode("utf-8")


def solve_runes(engine_src):
    ns = {}
    exec(engine_src, ns)
    st_table = ns["_ST"]
    init_s = ns["_INIT"]
    step_fn = ns["_step"]

    def dfs(stage, s, log):
        if stage == len(st_table):
            return [(s, bytes(log))]
        k, r, sh, t = st_table[stage]
        sols = []
        for rune in range(256):
            cand_s = step_fn(s, rune, stage, k, r)
            if ((cand_s >> sh) & 0xFFFF) == t:
                sols.extend(dfs(stage + 1, cand_s, log + [rune]))
        return sols

    sols = dfs(0, init_s, [])
    _, runes = sols[0]
    recovered = ns["recover"](runes.hex())
    p0, p1, p2 = recovered.split(":")
    return bytes.fromhex(p0), bytes.fromhex(p1), bytes.fromhex(p2)


def derive_material(st):
    s_box = list(range(256))
    w10 = 0xC0FFEE17
    for w9 in range(255, 0, -1):
        w10 ^= (w10 << 13) & 0xFFFFFFFF
        w10 ^= w10 >> 17
        w10 ^= (w10 << 5) & 0xFFFFFFFF
        w12 = w10 % (w9 + 1)
        s_box[w9], s_box[w12] = s_box[w12], s_box[w9]

    init_xor = [(0x9E + 0x25 * i) & 0xFF for i in range(16)]
    out = [st[i % 4] ^ init_xor[i] for i in range(16)]
    v18 = [0x0F, 0x0B, 0x09, 0x0D, 0x0E, 0x0C, 0x0A, 0x03, 0x02, 0x04, 0x00, 0x07, 0x08, 0x06, 0x01, 0x05]
    v19 = [0x08, 0x0C, 0x05, 0x0F, 0x00, 0x0A, 0x06, 0x0D, 0x03, 0x07, 0x0B, 0x01, 0x0E, 0x04, 0x09, 0x02]

    for rnd in range(4):
        x9 = rnd * 0x11
        out = [s_box[(out[i] + x9 + i) & 0xFF] for i in range(16)]
        rot = []
        for i in range(16):
            sh = ((rnd + i) % 7) + 1
            b = out[i]
            rot.append(((b << sh) | (b >> (8 - sh))) & 0xFF)
        tmp = [(rot[i] + rot[v18[i]]) & 0xFF for i in range(16)]
        out = [tmp[v19[i]] for i in range(16)]
    return bytes(out)


def sigil_kdf(m, ch):
    ink = b"julius-novachrono-grimoire-seal"
    mark = b"chronos/grimoire/v1"
    tag = hmac.new(ink, m, hashlib.sha256).digest()
    joined = m + tag
    prk = hmac.new(ch, joined, hashlib.sha256).digest()
    okm = b""
    prev = b""
    i = 0
    while len(okm) < 32:
        prev = hmac.new(prk, prev + mark + bytes([i + 1]), hashlib.sha256).digest()
        okm += prev
        i += 1
    return okm[:32]


def decrypt_sqlcipher4(db_bytes, pw):
    salt = db_bytes[:16]
    key = hashlib.pbkdf2_hmac("sha512", pw, salt, 256000, 32)
    mac_key = hashlib.pbkdf2_hmac(
        "sha512", key, bytes(b ^ 0x3A for b in salt), 2, 32
    )
    page_size = 4096
    reserve = 80
    pages = []
    for pno in range(len(db_bytes) // page_size):
        page = db_bytes[pno * page_size : (pno + 1) * page_size]
        enc_offset = 16 if pno == 0 else 0
        ct_end = page_size - reserve
        ct = page[enc_offset:ct_end]
        iv = page[ct_end : ct_end + 16]
        mac = page[ct_end + 16 : ct_end + 80]
        digest = hmac.new(
            mac_key,
            page[enc_offset : ct_end + 16] + (pno + 1).to_bytes(4, "little"),
            hashlib.sha512,
        ).digest()
        if not hmac.compare_digest(digest, mac):
            raise ValueError("Invalid database MAC")
        dec = Cipher(algorithms.AES(key), modes.CBC(iv)).decryptor().update(ct)
        if pno == 0:
            dec = b"SQLite format 3\x00" + dec
        pages.append(dec + b"\x00" * reserve)
    return b"".join(pages)


def rol32(val, r):
    r &= 31
    if r == 0:
        return val & 0xFFFFFFFF
    return ((val << r) | (val >> (32 - r))) & 0xFFFFFFFF


def run_vm(sd, m, prog, blob):
    w8 = struct.unpack(">I", sd)[0] ^ 0xA5A5A5A5
    w9 = 0x6D2B79F5 if w8 == 0 else w8
    s_op = list(range(256))
    for i in range(255, 0, -1):
        w9 ^= (w9 << 13) & 0xFFFFFFFF
        w9 ^= w9 >> 17
        w9 ^= (w9 << 5) & 0xFFFFFFFF
        j = w9 % (i + 1)
        s_op[i], s_op[j] = s_op[j], s_op[i]

    opmap = [0xFF] * 256
    for k in range(16):
        opmap[s_op[k]] = k

    buf = bytearray(256)
    buf[:16] = m
    buf[16:20] = sd
    blob_len = min(len(blob), 0xC0)
    buf[0x40 : 0x40 + blob_len] = blob[:blob_len]

    regs = [0] * 8
    pc = 0
    n_insns = len(prog) // 4
    steps = 0

    while pc < n_insns and steps < 200000:
        b0, b1, b2, b3 = prog[pc * 4 : pc * 4 + 4]
        pc += 1
        steps += 1
        op = opmap[b0]
        r_a = b1 & 7
        r_b = b2 & 7
        r_c = b3 & 7
        imm16 = b2 | (b3 << 8)
        simm16 = imm16 - 0x10000 if (imm16 & 0x8000) else imm16
        if op == 0xFF:
            regs[7] ^= 0xDEADBEEF
            regs[0] = (regs[0] + 0x9E3779B9) & 0xFFFFFFFF
        elif op == 0:
            pass
        elif op == 1:
            regs[r_a] = imm16
        elif op == 2:
            regs[r_a] = regs[r_b]
        elif op == 3:
            regs[r_a] = (regs[r_c] + regs[r_b]) & 0xFFFFFFFF
        elif op == 4:
            regs[r_a] = (regs[r_b] - regs[r_c]) & 0xFFFFFFFF
        elif op == 5:
            regs[r_a] = regs[r_c] ^ regs[r_b]
        elif op == 6:
            regs[r_a] = rol32(regs[r_b], b3)
        elif op == 7:
            regs[r_a] = (regs[r_c] * regs[r_b]) & 0xFFFFFFFF
        elif op == 8:
            regs[r_a] = regs[r_c] & regs[r_b]
        elif op == 9:
            regs[r_a] = (regs[r_b] >> (b3 & 31)) & 0xFFFFFFFF
        elif op == 10:
            regs[r_a] = buf[regs[r_b] & 0xFF]
        elif op == 11:
            buf[regs[r_a] & 0xFF] = regs[r_b] & 0xFF
        elif op == 12:
            if regs[r_a] != 0:
                pc += simm16
        elif op == 13:
            pc += simm16
        elif op == 14:
            break
        elif op == 15:
            regs[r_a] = rol32(regs[r_b], regs[r_c])

    return bytes(buf[0x40 : 0x40 + blob_len])


def main():
    engine_src = extract_engine_bytes()
    st, ch, sd = solve_runes(engine_src)
    m = derive_material(st)
    k = sigil_kdf(m, ch)

    enc_blob = read_challenge_asset("assets/grimoire.enc")
    pw = AESGCM(k).decrypt(enc_blob[:12], enc_blob[12:], b"CHRONOS1")

    db_bytes = read_challenge_asset("assets/grimoire.db")
    plain_db = decrypt_sqlcipher4(db_bytes, pw)
    with tempfile.NamedTemporaryFile(suffix=".db") as tmp:
        tmp.write(plain_db)
        tmp.flush()
        conn = sqlite3.connect(tmp.name)
        prog = b"".join(
            row[0]
            for row in conn.execute(
                "SELECT glyphs FROM scrolls WHERE ward='arcane' ORDER BY page"
            ).fetchall()
        )
        blob = conn.execute("SELECT essence FROM relics WHERE id=1").fetchone()[0]
        conn.close()

    flag = run_vm(sd, m, prog, blob).decode("utf-8")
    print(flag)


if __name__ == "__main__":
    main()
