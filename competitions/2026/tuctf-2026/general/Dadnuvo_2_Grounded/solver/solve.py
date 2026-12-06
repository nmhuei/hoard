import hashlib
import math
import os
import re
import socket
import struct
import sys
import time
import urllib.parse
import zlib

P = 2**255 - 19
L = 2**252 + 27742317777372353535851937790883648493
D = (-121665 * pow(121666, P - 2, P)) % P
BY = (4 * pow(5, P - 2, P)) % P
BX = 15112221349535400772501151409588531511454012693041857206046113283949847762202
BASE = (BX, BY, 1, (BX * BY) % P)

MAGIC = b"cG"
VERSION = 2
MSG_JOIN = 1
MSG_CHALLENGE = 2
MSG_WELCOME = 3
MSG_BUS_FRAMES = 4
MSG_PING = 5
MSG_PONG = 6
MSG_LEAVE = 7
MSG_REJECT = 8
MSG_READY = 9
MSG_TICKET = 14

FLAG_RE = re.compile(r"TUCTF\{[A-Za-z0-9_-]+\}")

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


def crc32c(data):
    crc = 0xFFFFFFFF
    for b in data:
        crc ^= b
        for _ in range(8):
            crc = (0x82F63B78 ^ (crc >> 1)) if (crc & 1) else (crc >> 1)
    return crc ^ 0xFFFFFFFF


def refresh_ticket(ticket_raw, rx_mono, now):
    if len(ticket_raw) < 16 or ticket_raw[:2] != b"DN":
        return ticket_raw
    ver = ticket_raw[2]
    flags = ticket_raw[3]
    base_ts, ttl, extra = struct.unpack_from("<IHH", ticket_raw, 4)
    elapsed = max(0, int(now - rx_mono) - 2)
    new_ts = base_ts + elapsed
    new_ttl = min(ttl if ttl > 0 else 120, 120)
    body = struct.pack("<2sBBIHH", b"DN", ver, flags, new_ts, new_ttl, extra)
    csum = zlib.crc32(body) if ver == 1 else crc32c(body)
    return body + struct.pack("<I", csum & 0xFFFFFFFF)


def wrap_angle(a):
    return (a + math.pi) % (2.0 * math.pi) - math.pi


def encode_header(msg_type, session_id, seq):
    return struct.pack("<2sBBQI", MAGIC, VERSION, msg_type, session_id, seq)


def pack_str(s):
    b = s.encode("utf-8")
    return bytes([len(b)]) + b


def encode_join(key_tuple, nonce, name, room):
    a, prefix, pk = key_tuple
    sig = ed_sign(a, prefix, pk, b"car-game join v1" + nonce)
    return encode_header(MSG_JOIN, 0, 0) + nonce + pk + sig + pack_str(name) + pack_str(room)


def encode_bus_frames(frames, direction, session_id, seq):
    out = bytearray(encode_header(MSG_BUS_FRAMES, session_id, seq))
    out.append(direction)
    out.append(len(frames))
    for can_id, data in frames:
        hdr = (can_id & 0x7FF) | ((len(data) & 0xF) << 12)
        out += struct.pack("<H", hdr) + data
    return bytes(out)


def decode_bus_frames(body):
    if len(body) < 2:
        return []
    count = body[1]
    off = 2
    frames = []
    for _ in range(count):
        if off + 2 > len(body):
            break
        hdr = struct.unpack_from("<H", body, off)[0]
        off += 2
        can_id = hdr & 0x7FF
        dlc = hdr >> 12
        if off + dlc > len(body):
            break
        frames.append((can_id, body[off : off + dlc]))
        off += dlc
    return frames


def resolve_target():
    raw_url = os.environ.get("CTF_TARGET_URL") or os.environ.get("TARGET_URL") or ""
    if raw_url:
        if "://" in raw_url:
            parsed = urllib.parse.urlparse(raw_url)
            host = parsed.hostname or "chal.tuctf.com"
            port = parsed.port or int(os.environ.get("CTF_PORT") or 7402)
            return host, port
        if ":" in raw_url:
            host, port_str = raw_url.rsplit(":", 1)
            return host, int(port_str)
        return raw_url, int(os.environ.get("CTF_PORT") or 7402)
    host = os.environ.get("CTF_HOST") or "chal.tuctf.com"
    port = int(os.environ.get("CTF_PORT") or 7402)
    return host, port


def decode_cluster(pts):
    if not pts:
        return ""
    y_max = max(y for _, y in pts)
    xs_sorted = sorted({x for x, _ in pts})
    groups = []
    cur = []
    for x in xs_sorted:
        if cur and x - cur[-1] > 1000:
            groups.append(cur)
            cur = [x]
        else:
            cur.append(x)
    if cur:
        groups.append(cur)
    out = []
    for g in groups:
        x0 = g[0]
        rows = [0] * 7
        for x, y in pts:
            if g[0] <= x <= g[-1]:
                r = 6 - round((x - x0) / 500)
                c = round((y_max - y) / 500)
                if 0 <= r < 7 and 0 <= c < 5:
                    rows[r] |= 1 << (4 - c)
        pat = tuple(rows)
        ch = REV_FONT.get(pat)
        if ch is None:
            best_ch, best_d = "?", 99
            for k, v in FONT.items():
                d = sum((a ^ b).bit_count() for a, b in zip(pat, v))
                if d < best_d:
                    best_d, best_ch = d, k
            ch = best_ch if best_d <= 2 else "?"
        out.append(ch)
    return "".join(out)


def decode_flag_from_cones(pts):
    if not pts:
        return None
    by_y = {}
    for x, y in pts:
        band = round(y / 20000) * 20000
        by_y.setdefault(band, []).append((x, y))
    for _, bpts in sorted(by_y.items()):
        bpts.sort()
        clusters = []
        cur = []
        for pt in bpts:
            if cur and pt[0] - cur[-1][0] > 15000:
                clusters.append(cur)
                cur = [pt]
            else:
                cur.append(pt)
        if cur:
            clusters.append(cur)
        joined_text = "".join(decode_cluster(cl) for cl in clusters)
        m = FLAG_RE.search(joined_text)
        if m:
            return m.group(0)
    return None


def main():
    host, port = resolve_target()
    addr = (socket.gethostbyname(host), port)
    key_tuple = ed_keygen(os.urandom(32))
    tag = os.urandom(4).hex()
    name = f"gd_{tag}"
    room = f"rg_{tag}"

    sock = None
    nonce = None
    for _ in range(15):
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.settimeout(0.7)
        s.sendto(encode_join(key_tuple, b"\x00" * 16, name, room), addr)
        try:
            pkt, _ = s.recvfrom(4096)
            if len(pkt) >= 32 and pkt[:2] == MAGIC and pkt[2] == VERSION and pkt[3] == MSG_CHALLENGE:
                nonce = pkt[16:32]
                sock = s
                break
        except socket.timeout:
            pass
        s.close()

    if sock is None or nonce is None:
        print(f"Error: no answer from {host}:{port}", file=sys.stderr)
        return 1

    sock.settimeout(0.02)
    sock.sendto(encode_join(key_tuple, nonce, name, room), addr)

    sess = 0
    seq = 0
    joined = False
    ticket_raw = None
    ticket_rx = 0.0
    last_join = time.monotonic()
    last_tk = 0.0
    last_ctrl = 0.0
    last_cone_ts = 0.0
    cones = set()
    st = {"x": 0.0, "y": 0.0, "hdg": 0.0}
    t0 = time.monotonic()
    flag = None

    try:
        while time.monotonic() - t0 < 180.0:
            now = time.monotonic()
            if not joined:
                if now - t0 > 12.0:
                    break
                if now - last_join >= 0.5:
                    sock.sendto(encode_join(key_tuple, nonce, name, room), addr)
                    last_join = now
            try:
                while True:
                    pkt, _ = sock.recvfrom(4096)
                    if len(pkt) < 16 or pkt[:2] != MAGIC or pkt[2] != VERSION:
                        continue
                    mt = pkt[3]
                    sid = struct.unpack_from("<Q", pkt, 4)[0]
                    body = pkt[16:]
                    if mt == MSG_CHALLENGE and not joined:
                        nonce = body[:16]
                        sock.sendto(encode_join(key_tuple, nonce, name, room), addr)
                    elif mt == MSG_WELCOME and not joined:
                        sess = sid
                        joined = True
                        seq += 1
                        sock.sendto(encode_header(MSG_READY, sess, seq), addr)
                    elif mt == MSG_PING and joined:
                        seq += 1
                        sock.sendto(encode_header(MSG_PONG, sess, seq) + body[:8], addr)
                    elif mt == MSG_TICKET and ticket_raw is None:
                        ticket_raw = body[:16]
                        ticket_rx = now
                    elif mt == MSG_REJECT:
                        break
                    elif mt == MSG_BUS_FRAMES:
                        for cid, pl in decode_bus_frames(body):
                            if cid == 0x500 and len(pl) == 8:
                                xi, yi = struct.unpack("<ii", pl)
                                st["x"], st["y"] = xi / 100.0, yi / 100.0
                            elif cid == 0x501 and len(pl) >= 2:
                                hc = struct.unpack_from("<H", pl, 0)[0]
                                st["hdg"] = math.radians(hc / 100.0)
                            elif cid == 0x540 and len(pl) == 8:
                                pt = struct.unpack("<ii", pl)
                                if pt not in cones:
                                    cones.add(pt)
                                    last_cone_ts = now
            except (socket.timeout, BlockingIOError):
                pass

            if joined and ticket_raw and now - last_tk >= 1.0:
                last_tk = now
                seq += 1
                sock.sendto(encode_header(MSG_TICKET, sess, seq) + refresh_ticket(ticket_raw, ticket_rx, now), addr)

            if joined and now - last_ctrl >= 0.02:
                last_ctrl = now
                ang = wrap_angle(math.atan2(0.0 - st["y"], 30.0) - st["hdg"])
                steer = max(-450.0, min(450.0, math.degrees(math.atan(2.0 * math.sin(ang) / 30.0 * 2.7)) * 15.0))
                f0 = struct.pack("<BBB5x", 100, 0, 1)
                f4 = struct.pack("<h6x", int(round(steer * 10.0)))
                seq += 1
                sock.sendto(encode_bus_frames([(0x0C0, f0), (0x0C4, f4)], 0, sess, seq), addr)

            if st["x"] > 6400.0 and cones and now - last_cone_ts >= 3.0:
                cand = decode_flag_from_cones(cones)
                if cand:
                    flag = cand
                    break
    finally:
        if joined:
            seq += 1
            try:
                sock.sendto(encode_header(MSG_LEAVE, sess, seq), addr)
            except OSError:
                pass
        sock.close()

    if not flag:
        flag = decode_flag_from_cones(cones)
    if flag:
        print(flag)
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
