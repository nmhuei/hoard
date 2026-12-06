import hashlib
import os
import random
import re
import select
import socket
import struct
import sys
import time
import zlib

P = 2**255 - 19
L = 2**252 + 27742317777372353535851937790883648493
D = (-121665 * pow(121666, P - 2, P)) % P
BY = (4 * pow(5, P - 2, P)) % P
BX = 15112221349535400772501151409588531511454012693041857206046113283949847762202
BASE = (BX, BY, 1, (BX * BY) % P)

FLAG_RE = re.compile(r"^TUCTF\{[^}?]+\}$")
RAW_FLAG_RE = re.compile(rb"TUCTF\{[^}]+\}")

FONT = {
    "A": (0x0E, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    "B": (0x1E, 0x11, 0x11, 0x1E, 0x11, 0x11, 0x1E),
    "C": (0x0E, 0x11, 0x10, 0x10, 0x10, 0x11, 0x0E),
    "D": (0x1E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x1E),
    "E": (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x1F),
    "F": (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x10),
    "G": (0x0E, 0x11, 0x10, 0x17, 0x11, 0x11, 0x0E),
    "H": (0x11, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    "I": (0x0E, 0x04, 0x04, 0x04, 0x04, 0x04, 0x0E),
    "J": (0x07, 0x02, 0x02, 0x02, 0x02, 0x12, 0x0C),
    "K": (0x11, 0x12, 0x14, 0x18, 0x14, 0x12, 0x11),
    "L": (0x10, 0x10, 0x10, 0x10, 0x10, 0x10, 0x1F),
    "M": (0x11, 0x1B, 0x15, 0x15, 0x11, 0x11, 0x11),
    "N": (0x11, 0x19, 0x15, 0x13, 0x11, 0x11, 0x11),
    "O": (0x0E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    "P": (0x1E, 0x11, 0x11, 0x1E, 0x10, 0x10, 0x10),
    "Q": (0x0E, 0x11, 0x11, 0x11, 0x15, 0x12, 0x0D),
    "R": (0x1E, 0x11, 0x11, 0x1E, 0x14, 0x12, 0x11),
    "S": (0x0F, 0x10, 0x10, 0x0E, 0x01, 0x01, 0x1E),
    "T": (0x1F, 0x04, 0x04, 0x04, 0x04, 0x04, 0x04),
    "U": (0x11, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    "V": (0x11, 0x11, 0x11, 0x11, 0x11, 0x0A, 0x04),
    "W": (0x11, 0x11, 0x11, 0x15, 0x15, 0x1B, 0x11),
    "X": (0x11, 0x11, 0x0A, 0x04, 0x0A, 0x11, 0x11),
    "Y": (0x11, 0x11, 0x0A, 0x04, 0x04, 0x04, 0x04),
    "Z": (0x1F, 0x01, 0x02, 0x04, 0x08, 0x10, 0x1F),
    "0": (0x0E, 0x11, 0x13, 0x15, 0x19, 0x11, 0x0E),
    "1": (0x04, 0x0C, 0x04, 0x04, 0x04, 0x04, 0x0E),
    "2": (0x0E, 0x11, 0x01, 0x02, 0x04, 0x08, 0x1F),
    "3": (0x1E, 0x01, 0x01, 0x0E, 0x01, 0x01, 0x1E),
    "4": (0x02, 0x06, 0x0A, 0x12, 0x1F, 0x02, 0x02),
    "5": (0x1F, 0x10, 0x1E, 0x01, 0x01, 0x11, 0x0E),
    "6": (0x06, 0x08, 0x10, 0x1E, 0x11, 0x11, 0x0E),
    "7": (0x1F, 0x01, 0x02, 0x04, 0x08, 0x08, 0x08),
    "8": (0x0E, 0x11, 0x11, 0x0E, 0x11, 0x11, 0x0E),
    "9": (0x0E, 0x11, 0x11, 0x0F, 0x01, 0x02, 0x0C),
    "{": (0x03, 0x04, 0x04, 0x08, 0x04, 0x04, 0x03),
    "}": (0x18, 0x04, 0x04, 0x02, 0x04, 0x04, 0x18),
    "_": (0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x1F),
    "-": (0x00, 0x00, 0x00, 0x1F, 0x00, 0x00, 0x00),
}
REV_FONT = {v: k for k, v in FONT.items()}


def env(name, default=None):
    val = os.environ.get(name)
    return val if val else default


def parse_target():
    host = env("CTF_HOST") or env("TARGET_HOST")
    port = env("CTF_PORT") or env("TARGET_PORT")
    url = env("CTF_TARGET_URL") or env("TARGET_URL")
    if url:
        u = re.sub(r"^[a-zA-Z]+://", "", url.strip())
        if "/" in u:
            u = u.split("/", 1)[0]
        if u.startswith("[") and "]" in u:
            h, rest = u[1:].split("]", 1)
            host = host or h
            if rest.startswith(":"):
                port = port or rest[1:]
        elif ":" in u:
            h, p = u.rsplit(":", 1)
            if p.isdigit():
                host = host or h
                port = port or p
    return host or "chal.tuctf.com", int(port or "7401")


def ed_add(p1, p2):
    x1, y1, z1, t1 = p1
    x2, y2, z2, t2 = p2
    a = ((y1 - x1) * (y2 - x2)) % P
    b = ((y1 + x1) * (y2 + x2)) % P
    c = (2 * D * t1 * t2) % P
    d = (2 * z1 * z2) % P
    e = (b - a) % P
    f = (d - c) % P
    g = (d + c) % P
    h = (b + a) % P
    return ((e * f) % P, (g * h) % P, (f * g) % P, (e * h) % P)


def ed_mul(k, pt):
    res = (0, 1, 1, 0)
    cur = pt
    while k > 0:
        if k & 1:
            res = ed_add(res, cur)
        cur = ed_add(cur, cur)
        k >>= 1
    return res


def ed_enc(pt):
    x, y, z, _ = pt
    zi = pow(z, P - 2, P)
    x = (x * zi) % P
    y = (y * zi) % P
    b = bytearray(y.to_bytes(32, "little"))
    b[31] |= (x & 1) << 7
    return bytes(b)


def ed_keygen(seed):
    h = hashlib.sha512(seed).digest()
    a = int.from_bytes(h[:32], "little")
    a &= (1 << 254) - 8
    a |= 1 << 254
    pk = ed_enc(ed_mul(a, BASE))
    return a, h[32:], pk


def ed_sign(a, prefix, pk, msg):
    r = int.from_bytes(hashlib.sha512(prefix + msg).digest(), "little") % L
    rb = ed_enc(ed_mul(r, BASE))
    k = int.from_bytes(hashlib.sha512(rb + pk + msg).digest(), "little") % L
    s = (r + k * a) % L
    return rb + s.to_bytes(32, "little")


def enc_str(s):
    b = s.encode("utf-8")
    return bytes([len(b)]) + b


def enc_pkt(mt, sid, seq, pl=b""):
    return b"cG\x02" + bytes([mt]) + struct.pack("<QI", sid, seq) + pl


def enc_can(bk, frames):
    buf = bytearray([bk, len(frames)])
    for cid, d in frames:
        buf.extend(struct.pack("<H", ((len(d) & 0xF) << 12) | (cid & 0x7FF)))
        buf.extend(d)
    return bytes(buf)


def build_ticket(b3, u32, u16, tail):
    body = b"DN\x01" + struct.pack("<BIHH", b3 & 0xFF, u32 & 0xFFFFFFFF, u16 & 0xFFFF, tail & 0xFFFF)
    return body + struct.pack("<I", zlib.crc32(body) & 0xFFFFFFFF)


def decode_cones(pts):
    if not pts:
        return "", False
    y_max = max(y for _, y in pts)
    x_phase = min(x for x, _ in pts) % 5000
    slots = {}
    for x, y in pts:
        xb = ((x - x_phase) // 5000) * 5000 + x_phase
        r = 6 - (x - xb) // 500
        c = (y_max - y) // 500
        if 0 <= r < 7 and 0 <= c < 5:
            slots.setdefault(xb, [0] * 7)[r] |= 1 << (4 - c)
    ordered = sorted(slots)
    out = []
    for xb in ordered:
        pat = tuple(slots[xb])
        ch = REV_FONT.get(pat)
        if ch is None:
            best_ch, best_d = "?", 99
            for k, v in FONT.items():
                dist = sum((a ^ b).bit_count() for a, b in zip(pat, v))
                if dist < best_d:
                    best_d, best_ch = dist, k
            ch = best_ch if best_d <= 3 else "?"
        out.append(ch)
    text = "".join(out)
    closed_exact = bool(ordered) and tuple(slots[ordered[-1]]) == FONT["}"]
    return text, closed_exact


def main():
    host, port = parse_target()
    remote = (socket.gethostbyname(host), port)
    duration = float(env("SOLVE_DURATION", "175"))

    a, prefix, pk = ed_keygen(os.urandom(32))
    rnd = random.randint(100000, 999999)
    name = f"drv{rnd}"
    room = f"rm{rnd}"

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setblocking(False)

    sid = None
    seq = 1
    nonce = b"\x00" * 16
    offset = None
    tkt_meta = None
    state = None
    last_pos = (0, 0)
    last_err = ""
    recv_cnt = 0
    pts = set()
    max_540_x = 0
    last_540_ts = 0.0
    t0 = time.time()
    last_join = 0.0
    last_ready = 0.0
    last_tkt = 0.0
    last_ctrl = 0.0
    flag = None

    def next_seq():
        nonlocal seq
        v = seq
        seq += 1
        return v

    def send_join(n):
        sig = ed_sign(a, prefix, pk, b"car-game join v1" + n)
        pl = n + pk + sig + enc_str(name) + enc_str(room)
        sock.sendto(enc_pkt(1, 0, 0, pl), remote)

    try:
        send_join(nonce)
        last_join = t0
        while time.time() - t0 < duration:
            r, _, _ = select.select([sock], [], [], 0.02)
            now = time.time()
            if sid is None:
                if now - t0 >= 25.0:
                    last_err = "join_timeout"
                    break
                if now - last_join >= 1.2:
                    send_join(nonce)
                    last_join = now
            if r:
                while True:
                    try:
                        data, _ = sock.recvfrom(65536)
                    except BlockingIOError:
                        break
                    recv_cnt += 1
                    m = RAW_FLAG_RE.search(data)
                    if m:
                        flag = m.group().decode("ascii", "ignore")
                        break
                    if len(data) < 16 or data[:2] != b"cG" or data[2] != 2:
                        continue
                    mt = data[3]
                    s, _ = struct.unpack_from("<QI", data, 4)
                    body = data[16:]
                    if mt == 2 and len(body) == 16:
                        nonce = body
                        send_join(nonce)
                        last_join = now
                    elif mt == 3 and sid is None:
                        sid = s
                        sock.sendto(enc_pkt(9, sid, next_seq()), remote)
                        last_ready = now
                    elif mt == 5 and sid is not None:
                        sock.sendto(enc_pkt(6, sid, next_seq(), body), remote)
                    elif mt == 8 and body:
                        ln = body[0]
                        last_err = body[1:1 + ln].decode("utf-8", "replace")
                        break
                    elif mt == 14 and len(body) == 16 and body[:3] == b"DN\x01":
                        b3, u32, _, tail, _ = struct.unpack("<BIHHI", body[3:])
                        if offset is None:
                            offset = u32 - now
                        tkt_meta = (b3, tail)
                        if sid is not None:
                            tkt = build_ticket(b3, int(now + offset), 60000, tail)
                            sock.sendto(enc_pkt(14, sid, next_seq(), tkt), remote)
                            last_tkt = now
                    elif mt == 4 and len(body) >= 2:
                        cnt = body[1]
                        off = 2
                        for _ in range(cnt):
                            if off + 2 > len(body):
                                break
                            w = struct.unpack_from("<H", body, off)[0]
                            off += 2
                            dlc, cid = w >> 12, w & 0x7FF
                            if off + dlc > len(body):
                                break
                            cd = body[off:off + dlc]
                            off += dlc
                            if cid == 0x5F0 and len(cd) >= 8:
                                state = cd[0]
                            elif cid == 0x500 and len(cd) == 8:
                                last_pos = struct.unpack("<ii", cd)
                            elif cid == 0x540 and len(cd) == 8:
                                pt = struct.unpack("<ii", cd)
                                if pt not in pts:
                                    pts.add(pt)
                                    if pt[0] > max_540_x:
                                        max_540_x = pt[0]
                                    last_540_ts = now
                if flag or last_err:
                    break
            if sid is not None:
                if (state is None or state == 0) and now - last_ready >= 0.5:
                    sock.sendto(enc_pkt(9, sid, next_seq()), remote)
                    last_ready = now
                if tkt_meta is not None and offset is not None and now - last_tkt >= 0.5:
                    b3, tail = tkt_meta
                    tkt = build_ticket(b3, int(now + offset), 60000, tail)
                    sock.sendto(enc_pkt(14, sid, next_seq(), tkt), remote)
                    last_tkt = now
                if now - last_ctrl >= 0.05:
                    thr = 100 if state == 2 else 0
                    frames = [
                        (0xC0, bytes([thr, 0, 1, 0, 0, 0, 0, 0])),
                        (0xC4, bytes(8)),
                    ]
                    sock.sendto(enc_pkt(4, sid, next_seq(), enc_can(0, frames)), remote)
                    last_ctrl = now
            if pts and now - last_540_ts >= 2.0:
                cand, closed = decode_cones(pts)
                if FLAG_RE.fullmatch(cand) and (closed or last_pos[0] > max_540_x - 10000):
                    flag = cand
                    break
    finally:
        if sid is not None:
            for _ in range(3):
                try:
                    sock.sendto(enc_pkt(7, sid, next_seq()), remote)
                except OSError:
                    break
        sock.close()

    cand = ""
    if not flag and pts:
        cand, _ = decode_cones(pts)
        if FLAG_RE.fullmatch(cand):
            flag = cand

    if flag:
        print(flag)
        return 0
    sys.stderr.write(
        f"fail dt={time.time()-t0:.1f} rx={recv_cnt} remote={remote} sid={sid} st={state} pos={last_pos} pts={len(pts)} err={last_err!r} cand={cand!r}\n"
    )
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
