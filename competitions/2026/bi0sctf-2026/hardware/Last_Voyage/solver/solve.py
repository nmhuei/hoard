import hashlib
import os
import struct
import subprocess
import warnings
import cv2
import numpy as np
import scipy.io.wavfile as wavfile
from scipy import signal
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

warnings.filterwarnings("ignore", category=wavfile.WavFileWarning)

STD_LUMINANCE_Q = np.array([
    16, 11, 10, 16, 24, 40, 51, 61,
    12, 12, 14, 19, 26, 58, 60, 55,
    14, 13, 16, 24, 40, 57, 69, 56,
    14, 17, 22, 29, 51, 87, 80, 62,
    18, 22, 37, 56, 68, 109, 103, 77,
    24, 35, 55, 64, 81, 104, 113, 92,
    49, 64, 78, 87, 103, 121, 120, 101,
    72, 92, 95, 98, 112, 100, 103, 99,
], dtype=np.float64)

ZIGZAG = [
    0, 1, 8, 16, 9, 2, 3, 10,
    17, 24, 32, 25, 18, 11, 4, 5,
    12, 19, 26, 33, 40, 48, 41, 34,
    27, 20, 13, 6, 7, 14, 21, 28,
    35, 42, 49, 56, 57, 50, 43, 36,
    29, 22, 15, 23, 30, 37, 44, 51,
    58, 59, 52, 45, 38, 31, 39, 46,
    53, 60, 61, 54, 47, 55, 62, 63,
]

DC_BITS = [0, 1, 5, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0]
DC_VALS = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
AC_BITS = [0, 2, 1, 3, 3, 2, 4, 3, 5, 5, 4, 4, 0, 0, 1, 125]
AC_VALS = [
    0x01, 0x02, 0x03, 0x00, 0x04, 0x11, 0x05, 0x12,
    0x21, 0x31, 0x41, 0x06, 0x13, 0x51, 0x61, 0x07,
    0x22, 0x71, 0x14, 0x32, 0x81, 0x91, 0xA1, 0x08,
    0x23, 0x42, 0xB1, 0xC1, 0x15, 0x52, 0xD1, 0xF0,
    0x24, 0x33, 0x62, 0x72, 0x82, 0x09, 0x0A, 0x16,
    0x17, 0x18, 0x19, 0x1A, 0x25, 0x26, 0x27, 0x28,
    0x29, 0x2A, 0x34, 0x35, 0x36, 0x37, 0x38, 0x39,
    0x3A, 0x43, 0x44, 0x45, 0x46, 0x47, 0x48, 0x49,
    0x4A, 0x53, 0x54, 0x55, 0x56, 0x57, 0x58, 0x59,
    0x5A, 0x63, 0x64, 0x65, 0x66, 0x67, 0x68, 0x69,
    0x6A, 0x73, 0x74, 0x75, 0x76, 0x77, 0x78, 0x79,
    0x7A, 0x83, 0x84, 0x85, 0x86, 0x87, 0x88, 0x89,
    0x8A, 0x92, 0x93, 0x94, 0x95, 0x96, 0x97, 0x98,
    0x99, 0x9A, 0xA2, 0xA3, 0xA4, 0xA5, 0xA6, 0xA7,
    0xA8, 0xA9, 0xAA, 0xB2, 0xB3, 0xB4, 0xB5, 0xB6,
    0xB7, 0xB8, 0xB9, 0xBA, 0xC2, 0xC3, 0xC4, 0xC5,
    0xC6, 0xC7, 0xC8, 0xC9, 0xCA, 0xD2, 0xD3, 0xD4,
    0xD5, 0xD6, 0xD7, 0xD8, 0xD9, 0xDA, 0xE1, 0xE2,
    0xE3, 0xE4, 0xE5, 0xE6, 0xE7, 0xE8, 0xE9, 0xEA,
    0xF1, 0xF2, 0xF3, 0xF4, 0xF5, 0xF6, 0xF7, 0xF8,
    0xF9, 0xFA,
]


def build_huff(bits, vals):
    table = {}
    code = 0
    k = 0
    for length in range(1, 17):
        for _ in range(bits[length - 1]):
            table[(length, code)] = vals[k]
            code += 1
            k += 1
        code <<= 1
    return table


DC_TAB = build_huff(DC_BITS, DC_VALS)
AC_TAB = build_huff(AC_BITS, AC_VALS)

IDCT_M = np.zeros((8, 8), dtype=np.float64)
for u in range(8):
    cu = 1.0 / np.sqrt(2.0) if u == 0 else 1.0
    for x in range(8):
        IDCT_M[x, u] = 0.5 * cu * np.cos((2 * x + 1) * u * np.pi / 16.0)


class BitReader:
    def __init__(self, data):
        self.data = data
        self.bitpos = 0

    def read_bit(self):
        b = (self.data[self.bitpos >> 3] >> (7 - (self.bitpos & 7))) & 1
        self.bitpos += 1
        return b

    def read_bits(self, n):
        v = 0
        for _ in range(n):
            v = (v << 1) | self.read_bit()
        return v

    def read_huff(self, tab):
        code = 0
        for length in range(1, 17):
            code = (code << 1) | self.read_bit()
            val = tab.get((length, code))
            if val is not None:
                return val
        raise ValueError("Invalid Huffman code")

    def read_signed(self, cat):
        if cat == 0:
            return 0
        v = self.read_bits(cat)
        if v < (1 << (cat - 1)):
            v -= (1 << cat) - 1
        return v


def rrc_taps(sps, alpha, num_taps):
    t = np.arange(-(num_taps // 2), num_taps // 2 + 1) / sps
    h = np.zeros_like(t, dtype=np.float64)
    for i, ti in enumerate(t):
        if ti == 0.0:
            h[i] = 1.0 - alpha + 4 * alpha / np.pi
        elif alpha != 0 and abs(abs(4 * alpha * ti) - 1.0) < 1e-9:
            h[i] = (alpha / np.sqrt(2)) * (
                (1 + 2 / np.pi) * np.sin(np.pi / (4 * alpha))
                + (1 - 2 / np.pi) * np.cos(np.pi / (4 * alpha))
            )
        else:
            num = np.sin(np.pi * ti * (1 - alpha)) + 4 * alpha * ti * np.cos(np.pi * ti * (1 + alpha))
            den = np.pi * ti * (1 - (4 * alpha * ti) ** 2)
            h[i] = num / den
    return (h / np.sqrt(np.sum(h**2))).astype(np.float32)


def resolve_wav_path():
    chal_dir = os.environ.get("CTF_CHALLENGE_DIR")
    if chal_dir:
        for rel in (("challenge", "last_voyage.wav"), ("last_voyage.wav",)):
            p = os.path.join(chal_dir, *rel)
            if os.path.isfile(p):
                return p
        for root, _, files in os.walk(chal_dir):
            for fn in sorted(files):
                if fn.endswith(".wav"):
                    return os.path.join(root, fn)
        raise FileNotFoundError("Could not locate wav in CTF_CHALLENGE_DIR")
    for p in (
        os.path.join(os.getcwd(), "challenge", "last_voyage.wav"),
        os.path.join(os.getcwd(), "last_voyage.wav"),
        "/home/light/Workspace/CTF/bi0sctf-2026/hardware/Last_Voyage/challenge/last_voyage.wav",
    ):
        if os.path.isfile(p):
            return p
    raise FileNotFoundError("Could not locate last_voyage.wav")


def demodulate_cadu_packets(wav_path):
    _, data = wavfile.read(wav_path, mmap=True)
    h = rrc_taps(4, 0.50, 33)
    chunk = 2000000
    zi_i = np.zeros(len(h) - 1, dtype=np.float32)
    zi_q = np.zeros(len(h) - 1, dtype=np.float32)
    one = np.float32([1.0])
    bi_list, bq_list = [], []
    for pos in range(0, data.shape[0], chunk):
        seg = data[pos : pos + chunk].astype(np.float32)
        If, zi_i = signal.lfilter(h, one, seg[:, 0], zi=zi_i)
        Qf, zi_q = signal.lfilter(h, one, seg[:, 1], zi=zi_q)
        bi_list.append((If[2::4] > 0).astype(np.uint8))
        bq_list.append((Qf[0::4] > 0).astype(np.uint8))
    bI_all = np.concatenate(bi_list)
    bQ_all = np.concatenate(bq_list)
    n_syms = min(len(bI_all), len(bQ_all) - 1)
    pairs = (bI_all[4:n_syms] << 1) | bQ_all[5 : n_syms + 1]

    g1, g2 = 0x79, 0x5B
    next_st = [[0, 0] for _ in range(64)]
    out_pair = [[0, 0] for _ in range(64)]
    match_tbl = [[-1] * 4 for _ in range(64)]
    for st in range(64):
        for inp in range(2):
            reg = (inp << 6) | st
            b1 = (reg & g1).bit_count() & 1
            b2 = (reg & g2).bit_count() & 1
            ns = reg >> 1
            next_st[st][inp] = ns
            pair = (b1 << 1) | b2
            out_pair[st][inp] = pair
            match_tbl[st][pair] = inp

    prev_st = np.zeros((64, 2), dtype=np.int32)
    prev_inp = np.zeros((64, 2), dtype=np.uint8)
    prev_p = np.zeros((64, 2), dtype=np.uint8)
    cnt = [0] * 64
    for st in range(64):
        for inp in range(2):
            ns = next_st[st][inp]
            k = cnt[ns]
            prev_st[ns, k] = st
            prev_inp[ns, k] = inp
            prev_p[ns, k] = out_pair[st][inp]
            cnt[ns] += 1
    hd = np.array([[bin(a ^ b).count("1") for b in range(4)] for a in range(4)], dtype=np.int32)

    def viterbi_win(start_idx, length):
        pm = np.zeros(64, dtype=np.int32)
        tb = np.zeros((length, 64), dtype=np.uint8)
        for t in range(length):
            bm = hd[prev_p, int(pairs[start_idx + t])]
            cand = pm[prev_st] + bm
            best = np.argmin(cand, axis=1)
            pm = cand[np.arange(64), best]
            tb[t] = best
        st = int(np.argmin(pm))
        end_st = st
        out = [0] * length
        for t in range(length - 1, -1, -1):
            b = int(tb[t, st])
            out[t] = int(prev_inp[st, b])
            st = int(prev_st[st, b])
        return out, end_st

    n_pairs = len(pairs)
    dec = bytearray(n_pairs)
    init_dec, st = viterbi_win(0, 200)
    dec[:200] = init_dec
    idx = 200
    pairs_py = pairs.tolist()
    while idx < n_pairs:
        inp = match_tbl[st][pairs_py[idx]]
        if inp != -1:
            dec[idx] = inp
            st = next_st[st][inp]
            idx += 1
        else:
            wlen = min(128, n_pairs - idx)
            wdec, st = viterbi_win(idx, wlen)
            dec[idx : idx + wlen] = wdec
            idx += wlen

    dec_arr = np.frombuffer(dec, dtype=np.uint8)
    diff_bits = dec_arr[1:] ^ dec_arr[:-1]

    hits = []
    for align in range(8):
        sub = diff_bits[align:]
        length_bits = (len(sub) // 8) * 8
        packed = np.packbits(sub[:length_bits]).tobytes()
        pos = packed.find(b"\x1a\xcf\xfc\x1d")
        while pos != -1:
            hits.append(align + pos * 8)
            pos = packed.find(b"\x1a\xcf\xfc\x1d", pos + 1)
    hits.sort()

    reg = 0xFF
    pn = bytearray(1020)
    for i in range(1020):
        val = 0
        for _ in range(8):
            val = (val << 1) | (reg & 1)
            fb = ((reg >> 0) ^ (reg >> 3) ^ (reg >> 5) ^ (reg >> 7)) & 1
            reg = (reg >> 1) | (fb << 7)
        pn[i] = val
    pn_arr = np.frombuffer(pn, dtype=np.uint8)

    packets = []
    stream_buf = bytearray()
    started = False
    for h_bit in hits:
        if h_bit + 8192 > len(diff_bits):
            continue
        fbytes = np.packbits(diff_bits[h_bit : h_bit + 8192])
        fr = (fbytes[4:] ^ pn_arr).tobytes()
        fhp = struct.unpack(">H", fr[8:10])[0] & 0x7FF
        zone = fr[10:892]
        if not started:
            if fhp == 0x7FF:
                continue
            stream_buf.extend(zone[fhp:])
            started = True
        else:
            stream_buf.extend(zone)
        while len(stream_buf) >= 6:
            pkt_id, pkt_seq, pkt_len = struct.unpack(">HHH", stream_buf[:6])
            total_len = 6 + pkt_len + 1
            if len(stream_buf) < total_len:
                break
            packets.append((pkt_id & 0x7FF, (pkt_seq >> 14) & 3, bytes(stream_buf[6:total_len])))
            del stream_buf[:total_len]
    return packets


def decode_msumr_image(p64_packets):
    rows = len(p64_packets) // 14
    img = np.zeros((rows * 8, 196 * 8), dtype=np.uint8)
    for idx, pkt in enumerate(p64_packets):
        row = idx // 14
        mcu_start = pkt[8]
        q = pkt[13]
        scale = 5000.0 / q if 20 < q < 50 else 200.0 - 2.0 * q
        qt = np.clip(np.floor((STD_LUMINANCE_Q * max(scale, 1.0) + 50.0) / 100.0), 1.0, 255.0)
        br = BitReader(pkt[14:])
        prev_dc = 0
        for m in range(14):
            zz = np.zeros(64, dtype=np.float64)
            prev_dc += br.read_signed(br.read_huff(DC_TAB))
            zz[0] = prev_dc
            k = 1
            while k < 64:
                sym = br.read_huff(AC_TAB)
                if sym == 0x00:
                    break
                if sym == 0xF0:
                    k += 16
                    continue
                k += (sym >> 4) & 0xF
                if k >= 64:
                    break
                zz[k] = br.read_signed(sym & 0xF)
                k += 1
            blk_zz = zz * qt
            blk = np.zeros(64, dtype=np.float64)
            for zi, pos in enumerate(ZIGZAG):
                blk[pos] = blk_zz[zi]
            pix = IDCT_M @ blk.reshape((8, 8)) @ IDCT_M.T + 128.0
            col_mcu = mcu_start + m
            img[row * 8 : (row + 1) * 8, col_mcu * 8 : (col_mcu + 1) * 8] = np.clip(
                np.round(pix), 0, 255
            ).astype(np.uint8)
    return img


def read_der_tlv(buf, pos):
    tag = buf[pos]
    pos += 1
    length = buf[pos]
    pos += 1
    if length & 0x80:
        nbytes = length & 0x7F
        length = int.from_bytes(buf[pos : pos + nbytes], "big")
        pos += nbytes
    return tag, buf[pos : pos + length], pos + length


def parse_apid71_der(der):
    _, seq_body, _ = read_der_tlv(der, 0)
    _, _, p = read_der_tlv(seq_body, 0)
    _, pbes2_body, p = read_der_tlv(seq_body, p)
    _, _, p2 = read_der_tlv(pbes2_body, 0)
    _, pbes2_params, _ = read_der_tlv(pbes2_body, p2)
    _, kdf_seq, p3 = read_der_tlv(pbes2_params, 0)
    _, _, p4 = read_der_tlv(kdf_seq, 0)
    _, kdf_params, _ = read_der_tlv(kdf_seq, p4)
    _, salt, pk = read_der_tlv(kdf_params, 0)
    _, iters_b, pk = read_der_tlv(kdf_params, pk)
    _, dklen_b, _ = read_der_tlv(kdf_params, pk)
    _, enc_seq, _ = read_der_tlv(pbes2_params, p3)
    _, _, pe = read_der_tlv(enc_seq, 0)
    _, gcm_params, _ = read_der_tlv(enc_seq, pe)
    _, nonce, _ = read_der_tlv(gcm_params, 0)
    _, ctx0_body, p = read_der_tlv(seq_body, p)
    _, aad, _ = read_der_tlv(ctx0_body, 0)
    _, ctx1_body, _ = read_der_tlv(seq_body, p)
    _, loc_seq, _ = read_der_tlv(ctx1_body, 0)
    _, apid_b, pl = read_der_tlv(loc_seq, 0)
    _, off_b, pl = read_der_tlv(loc_seq, pl)
    _, len_b, _ = read_der_tlv(loc_seq, pl)
    return {
        "salt": salt,
        "iterations": int.from_bytes(iters_b, "big"),
        "dklen": int.from_bytes(dklen_b, "big"),
        "nonce": nonce,
        "aad": aad,
        "target_apid": int.from_bytes(apid_b, "big"),
        "offset": int.from_bytes(off_b, "big"),
        "length": int.from_bytes(len_b, "big"),
    }


def extract_star_sequences(img):
    mask = (img > 185).astype(np.uint8)
    n_labels, labels, stats, _ = cv2.connectedComponentsWithStats(mask, connectivity=8)
    boxes = []
    for i in range(1, n_labels):
        x, y, w, h, area = stats[i]
        if 31 <= h <= 39 and 6 <= w <= 28 and area >= 90 and x > 100:
            boxes.append((i, x, y, w, h, area))
    boxes.sort(key=lambda b: (b[2], b[1]))
    groups = []
    used = [False] * len(boxes)
    for i, b in enumerate(boxes):
        if used[i]:
            continue
        grp = [b]
        used[i] = True
        changed = True
        while changed:
            changed = False
            for j, b2 in enumerate(boxes):
                if used[j]:
                    continue
                for gb in grp:
                    if abs(b2[2] - gb[2]) < 8 and (
                        0 <= b2[1] - (gb[1] + gb[3]) < 15
                        or 0 <= gb[1] - (b2[1] + b2[3]) < 15
                    ):
                        grp.append(b2)
                        used[j] = True
                        changed = True
                        break
        grp.sort(key=lambda g: g[1])
        groups.append((
            min(g[1] for g in grp),
            min(g[2] for g in grp),
            max(g[1] + g[3] for g in grp),
            max(g[2] + g[4] for g in grp),
            grp,
        ))

    def ocr_band(band):
        nums = []
        for g in band:
            x0, y0, x1, y1, grp = g
            pm = np.zeros((y1 - y0 + 4, x1 - x0 + 4), dtype=np.uint8)
            for lbl, bx, by, bw, bh, _ in grp:
                pm[2 + (by - y0) : 2 + (by - y0) + bh, 2 + (bx - x0) : 2 + (bx - x0) + bw] |= (
                    labels[by : by + bh, bx : bx + bw] == lbl
                ).astype(np.uint8)
            pm = cv2.dilate(pm, np.ones((3, 3), np.uint8), iterations=1)
            crop = img[y0 - 2 : y1 + 2, x0 - 2 : x1 + 2].copy()
            crop[pm == 0] = 0
            inv = 255 - crop
            canvas = np.full((inv.shape[0] + 40, inv.shape[1] + 40), 255, dtype=np.uint8)
            canvas[20 : 20 + inv.shape[0], 20 : 20 + inv.shape[1]] = inv
            big = cv2.resize(canvas, (0, 0), fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
            _, buf = cv2.imencode(".png", big)
            res = subprocess.run(
                ["tesseract", "stdin", "stdout", "--psm", "7", "-c", "tessedit_char_whitelist=0123456789"],
                input=buf.tobytes(),
                capture_output=True,
            )
            nums.append(int(res.stdout.decode().strip()))
        return nums

    top = sorted([g for g in groups if g[1] < 600], key=lambda g: g[0])
    bot = sorted([g for g in groups if g[1] >= 600], key=lambda g: g[0])
    return ocr_band(top) + ocr_band(bot)


def main():
    wav_path = resolve_wav_path()
    packets = demodulate_cadu_packets(wav_path)
    p64 = [p[2] for p in packets if p[0] == 64]
    p71 = [p for p in packets if p[0] == 71]

    der_buf = bytearray()
    for _, fl, data in p71:
        if fl == 1:
            der_buf = bytearray(data)
        elif fl == 0:
            der_buf.extend(data)
        elif fl == 2:
            der_buf.extend(data)
            break
    meta = parse_apid71_der(bytes(der_buf))
    p_target = [p[2] for p in packets if p[0] == meta["target_apid"]]
    ct = p_target[0][meta["offset"] : meta["offset"] + meta["length"]]

    img = decode_msumr_image(p64)
    seq_indices = extract_star_sequences(img)
    password = "".join(chr(64 + n) for n in seq_indices).encode("ascii")

    key = hashlib.pbkdf2_hmac("sha256", password, meta["salt"], meta["iterations"], dklen=meta["dklen"])
    plaintext = AESGCM(key).decrypt(meta["nonce"], ct, meta["aad"]).decode("utf-8").strip()
    print(plaintext)


if __name__ == "__main__":
    main()
