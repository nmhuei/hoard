import hashlib
import math
import os
import re
import socket
import struct
import sys
import time

Q = (1 << 255) - 19
L_ORD = (1 << 252) + 27742317777372353535851937790883648493
D_CURVE = (-121665 * pow(121666, Q - 2, Q)) % Q
I_SQRT = pow(2, (Q - 1) // 4, Q)


def xrecover(y):
    xx = (y * y - 1) * pow(D_CURVE * y * y + 1, Q - 2, Q) % Q
    x = pow(xx, (Q + 3) // 8, Q)
    if (x * x - xx) % Q != 0:
        x = (x * I_SQRT) % Q
    if x & 1:
        x = Q - x
    return x


BY = 4 * pow(5, Q - 2, Q) % Q
BX = xrecover(BY)
BASE_PT = (BX, BY, 1, BX * BY % Q)


def pt_add(p1, p2):
    x1, y1, z1, t1 = p1
    x2, y2, z2, t2 = p2
    a = (y1 - x1) * (y2 - x2) % Q
    b = (y1 + x1) * (y2 + x2) % Q
    c = 2 * D_CURVE * t1 * t2 % Q
    d = 2 * z1 * z2 % Q
    e = (b - a) % Q
    f = (d - c) % Q
    g = (d + c) % Q
    h = (b + a) % Q
    return (e * f % Q, g * h % Q, f * g % Q, e * h % Q)


def pt_mul(s, p):
    r = (0, 1, 1, 0)
    q = p
    while s > 0:
        if s & 1:
            r = pt_add(r, q)
        q = pt_add(q, q)
        s >>= 1
    return r


def pt_enc(p):
    x, y, z, _ = p
    zi = pow(z, Q - 2, Q)
    xp = x * zi % Q
    yp = y * zi % Q
    b = bytearray(yp.to_bytes(32, "little"))
    b[31] |= (xp & 1) << 7
    return bytes(b)


def ed25519_keypair(seed32):
    h = bytearray(hashlib.sha512(seed32).digest())
    h[0] &= 248
    h[31] &= 127
    h[31] |= 64
    a = int.from_bytes(h[:32], "little")
    pk = pt_enc(pt_mul(a, BASE_PT))
    return a, bytes(h[32:]), pk


def ed25519_sign(a, prefix, pk, msg):
    r = int.from_bytes(hashlib.sha512(prefix + msg).digest(), "little") % L_ORD
    r_enc = pt_enc(pt_mul(r, BASE_PT))
    k = int.from_bytes(hashlib.sha512(r_enc + pk + msg).digest(), "little") % L_ORD
    s = (r + k * a) % L_ORD
    return r_enc + s.to_bytes(32, "little")


def find_challenge_dir():
    cands = []
    if len(sys.argv) > 1:
        cands.append(os.path.join(sys.argv[1], "challenge"))
        cands.append(sys.argv[1])
    env_dir = os.environ.get("CHALLENGE_DIR")
    if env_dir:
        cands.append(os.path.join(env_dir, "challenge"))
        cands.append(env_dir)
    cands.extend([
        os.path.join(os.getcwd(), "challenge"),
        os.getcwd(),
        "/home/light/Workspace/CTF/tuctf-2026/general/Vice_City_Circuit/challenge",
    ])
    for d in cands:
        if os.path.isfile(os.path.join(d, "vcar.dbc")) and os.path.isfile(os.path.join(d, "car-game-connect")):
            return d
    raise FileNotFoundError("challenge artifacts not found")


def load_artifacts(cdir):
    dbc_text = open(os.path.join(cdir, "vcar.dbc"), "r", encoding="utf-8").read()
    bo_map = {}
    for m in re.finditer(r"^BO_\s+(\d+)\s+(\w+)\s*:", dbc_text, re.MULTILINE):
        bo_map[m.group(2)] = int(m.group(1))
    cid_pedals = bo_map["PEDALS"]
    cid_steer = bo_map["STEERING"]
    cid_env = bo_map["ENVIRONMENT"]

    cgc_data = open(os.path.join(cdir, "car-game-connect"), "rb").read()
    pat = b"\x48\xb9\x54\x13\x7a\x32\x12\x73\x60\x40"
    pos = cgc_data.find(pat)
    if pos != -1:
        diag_s = struct.unpack_from("<d", cgc_data, pos + 2)[0]
    else:
        diag_s = struct.unpack("<d", bytes.fromhex("54137a3212736040"))[0]

    host = os.environ.get("HOST") or os.environ.get("CHALLENGE_HOST") or os.environ.get("REMOTE_HOST")
    port_str = os.environ.get("PORT") or os.environ.get("CHALLENGE_PORT") or os.environ.get("REMOTE_PORT")
    readme_path = os.path.join(cdir, "README.md")
    if not host and os.path.isfile(readme_path):
        rm = open(readme_path, "r", encoding="utf-8", errors="replace").read()
        hm = re.search(r"car-game-connect\s+([A-Za-z0-9._-]+)(?::(\d+))?", rm)
        if hm:
            host = hm.group(1)
            if hm.group(2) and not port_str:
                port_str = hm.group(2)
    if not host:
        host = "chal.tuctf.com"
    port = int(port_str) if port_str else 7400
    return host, port, cid_pedals, cid_steer, cid_env, diag_s


def build_racing_line(diag_s):
    segs = [
        ("S", 100.0),
        ("A", 50.0, math.radians(20.0)),
        ("A", 50.0, math.radians(-40.0)),
        ("A", 50.0, math.radians(20.0)),
        ("S", diag_s),
        ("A", 60.0, math.pi / 2.0),
        ("S", 150.0),
        ("A", 30.0, math.pi / 2.0),
        ("S", 260.0),
        ("A", 90.0, math.pi / 2.0),
        ("S", 130.0),
        ("A", 20.0, math.pi / 2.0),
    ]
    pts = []
    x = 0.0
    y = 0.0
    th = 0.0
    s_acc = 0.0
    step = 0.5
    for seg in segs:
        if seg[0] == "S":
            ln = seg[1]
            n = max(1, int(round(ln / step)))
            ds = ln / n
            for i in range(n):
                pts.append((x + i * ds * math.cos(th), y + i * ds * math.sin(th), s_acc + i * ds, 0.0, th))
            x += ln * math.cos(th)
            y += ln * math.sin(th)
            s_acc += ln
        else:
            r, a = seg[1], seg[2]
            ln = r * abs(a)
            n = max(1, int(round(ln / step)))
            sgn = 1.0 if a >= 0 else -1.0
            cx = x - sgn * r * math.sin(th)
            cy = y + sgn * r * math.cos(th)
            for i in range(n):
                thi = th + a * (i / n)
                pts.append((cx + sgn * r * math.sin(thi), cy - sgn * r * math.cos(thi), s_acc + i * (ln / n), sgn / r, thi))
            th += a
            x = cx + sgn * r * math.sin(th)
            y = cy - sgn * r * math.cos(th)
            s_acc += ln

    cnt = len(pts)
    offsets = [0.0] * cnt
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    nx = [-math.sin(p[4]) for p in pts]
    ny = [math.cos(p[4]) for p in pts]
    rx = list(xs)
    ry = list(ys)
    half_w = 4.5
    for _ in range(250):
        no = list(offsets)
        for i in range(cnt):
            im = (i - 1) % cnt
            ip = (i + 1) % cnt
            mx = 0.5 * (rx[im] + rx[ip])
            my = 0.5 * (ry[im] + ry[ip])
            proj = (mx - xs[i]) * nx[i] + (my - ys[i]) * ny[i]
            no[i] = max(-half_w, min(half_w, offsets[i] + 0.8 * (proj - offsets[i])))
        offsets = no
        for i in range(cnt):
            rx[i] = xs[i] + offsets[i] * nx[i]
            ry[i] = ys[i] + offsets[i] * ny[i]
    out = []
    for i in range(cnt):
        im = (i - 2) % cnt
        ip = (i + 2) % cnt
        v1x = rx[i] - rx[im]
        v1y = ry[i] - ry[im]
        v2x = rx[ip] - rx[i]
        v2y = ry[ip] - ry[i]
        l1 = math.hypot(v1x, v1y) + 1e-9
        l2 = math.hypot(v2x, v2y) + 1e-9
        cross = (v1x * v2y - v1y * v2x) / (l1 * l2)
        dot = max(-1.0, min(1.0, (v1x * v2x + v1y * v2y) / (l1 * l2)))
        out.append((rx[i], ry[i], abs(math.atan2(cross, dot)) / (0.5 * (l1 + l2))))
    return out


def compute_ctrl(rl, px, py, hdg, spd, ph, a_lat, a_brk, li_ref):
    if ph == 1:
        return 0, 100, 0
    n = len(rl)
    li = li_ref[0]
    bi = li
    bd2 = 1e18
    for dk in range(-40, 120):
        i = (li + dk) % n
        tx, ty, _ = rl[i]
        d2 = (tx - px) ** 2 + (ty - py) ** 2
        if d2 < bd2:
            bd2 = d2
            bi = i
    if bd2 > 225.0:
        for i, (tx, ty, _) in enumerate(rl):
            d2 = (tx - px) ** 2 + (ty - py) ** 2
            if d2 < bd2:
                bd2 = d2
                bi = i
    li_ref[0] = bi
    ld = max(6.5, min(28.0, 4.0 + 0.45 * spd))
    tx, ty, _ = rl[(bi + int(round(ld / 0.5))) % n]
    alpha = (math.atan2(ty - py, tx - px) - hdg + math.pi) % (2.0 * math.pi) - math.pi
    kap_cmd = 2.0 * math.sin(alpha) / ld
    if spd > 3.0:
        mk = (a_lat * 1.02) / (spd * spd)
        kap_cmd = max(-mk, min(mk, kap_cmd))
    wrad = math.atan(max(-0.577, min(0.577, 2.7 * kap_cmd)))
    sdeg = max(-450.0, min(450.0, math.degrees(wrad) * 15.0))
    vc = 75.0
    for k in range(0, 550, 2):
        kap = rl[(bi + k) % n][2]
        if kap > 1e-4:
            vh = math.sqrt(a_lat / kap + 2.0 * a_brk * max(0.0, k * 0.5 - 2.0))
            if vh < vc:
                vc = vh
    if spd < vc - 0.5:
        thr = 100
        brk = 0
    elif spd < vc + 0.3:
        thr = 30
        brk = 0
    else:
        thr = 0
        brk = min(100, max(20, int((spd - vc) * 45.0)))
    return thr, brk, int(round(sdeg * 10.0))


def pack_frames(ch, frames):
    b = bytearray([ch, len(frames)])
    for cid, d in frames:
        b += struct.pack("<H", (len(d) << 12) | (cid & 0x7FF)) + d
    return bytes(b)


def parse_frames(body):
    ch = body[0]
    cnt = body[1]
    pos = 2
    out = []
    for _ in range(cnt):
        hdr = struct.unpack_from("<H", body, pos)[0]
        pos += 2
        dlc = hdr >> 12
        cid = hdr & 0x7FF
        out.append((cid, body[pos : pos + dlc]))
        pos += dlc
    return ch, out


def connect_udp(host, port):
    srv = (socket.gethostbyname(host), port)
    for _ in range(4):
        a, prefix, pk = ed25519_keypair(os.urandom(32))
        name = ("v" + os.urandom(4).hex()).encode("ascii")
        room = ("r" + os.urandom(5).hex()).encode("ascii")
        tail = bytes([len(name)]) + name + bytes([len(room)]) + room
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.settimeout(0.6)
        ch = b"\x00" * 16
        for _ in range(12):
            sig = ed25519_sign(a, prefix, pk, b"car-game join v1" + ch)
            sock.sendto(struct.pack("<2sBBQI", b"cG", 2, 1, 0, 0) + ch + pk + sig + tail, srv)
            try:
                d, _ = sock.recvfrom(4096)
            except socket.timeout:
                continue
            if len(d) >= 16 and d[:2] == b"cG":
                mt = d[3]
                ps = struct.unpack_from("<Q", d, 4)[0]
                if mt == 2 and len(d) >= 32:
                    ch = d[16:32]
                elif mt == 3:
                    return sock, srv, ps
                elif mt == 8:
                    break
        sock.close()
    raise RuntimeError("join failed")


def run_once(host, port, cid_pedals, cid_steer, cid_env, rl):
    sock, srv, sid = connect_udp(host, port)
    sock.settimeout(0.01)
    tx_seq = 0

    def send_cg(mt, body=b""):
        nonlocal tx_seq
        tx_seq += 1
        sock.sendto(struct.pack("<2sBBQI", b"cG", 2, mt, sid, tx_seq) + body, srv)

    car = [0.0, 0.0, 0.0, 0.0]
    li = [0]
    ph = 0
    t0 = time.time()
    last_tx = 0.0
    last_ready = 0.0
    best_lap = 0
    last_q = 0.0
    iso_full = bytearray()
    iso_len = None
    iso_sn = 1

    try:
        while time.time() - t0 < 70.0:
            now = time.time()
            try:
                d, _ = sock.recvfrom(4096)
            except socket.timeout:
                d = None
            if d and len(d) >= 16 and d[:2] == b"cG":
                mt = d[3]
                body = d[16:]
                if mt == 5:
                    send_cg(6, body)
                elif mt == 4 and len(body) >= 2:
                    _, fr = parse_frames(body)
                    for cid, raw in fr:
                        if cid == 0x500 and len(raw) == 8:
                            ix, iy = struct.unpack("<ii", raw)
                            car[0] = ix / 100.0
                            car[1] = iy / 100.0
                        elif cid == 0x501 and len(raw) >= 6:
                            hdg, spd, _, _ = struct.unpack("<HHBB", raw[:6])
                            car[2] = hdg / 100.0 * math.pi / 180.0
                            car[3] = spd / 100.0 / 3.6
                        elif cid == 0x5F0 and len(raw) >= 5:
                            ph = raw[0]
                        elif cid == 0x560 and len(raw) == 8:
                            _, bm = struct.unpack("<II", raw)
                            if bm and (best_lap == 0 or bm < best_lap):
                                best_lap = bm
                        elif cid == 0x7EB and len(raw) >= 2:
                            pci = raw[0] >> 4
                            msg_bytes = None
                            if pci == 0:
                                msg_bytes = raw[1 : 1 + (raw[0] & 0xF)]
                            elif pci == 1:
                                iso_len = ((raw[0] & 0xF) << 8) | raw[1]
                                iso_full = bytearray(raw[2:])
                                iso_sn = 1
                                send_cg(4, pack_frames(2, [(0x7E3, b"\x30\x00\x00\x00\x00\x00\x00\x00")]))
                            elif pci == 2 and (raw[0] & 0xF) == (iso_sn & 0xF):
                                iso_full.extend(raw[1:])
                                iso_sn += 1
                                if iso_len is not None and len(iso_full) >= iso_len:
                                    msg_bytes = bytes(iso_full[:iso_len])
                            if msg_bytes and msg_bytes.startswith(b"\x62\xf1\xa1"):
                                txt = msg_bytes[3:].decode("utf-8", errors="ignore").strip()
                                m = re.search(r"[A-Z0-9_]+\{[^}]+\}", txt)
                                if m:
                                    return m.group(0)
            if ph == 0 and best_lap == 0 and now - last_ready >= 0.5:
                last_ready = now
                send_cg(9)
            if ph in (1, 2) and now - last_tx >= 0.02:
                last_tx = now
                thr, brk, st10 = compute_ctrl(rl, car[0], car[1], car[2], car[3], ph, 20.8, 25.0, li)
                cur_grade = (-128 if thr >= 90 else (127 if brk >= 30 else 0)) if ph == 2 else 0
                send_cg(
                    4,
                    pack_frames(
                        0,
                        [
                            (cid_pedals, bytes([thr, brk, 1, 0, 0, 0, 0, 0])),
                            (cid_steer, struct.pack("<h6x", st10)),
                        ],
                    ),
                )
                if ph == 2:
                    send_cg(4, pack_frames(2, [(cid_env, struct.pack("<BBBBBBb", 255, 255, 255, 255, 0, 0, cur_grade))]))
            if 0 < best_lap < 39000 and now - last_q >= 0.45:
                last_q = now
                send_cg(4, pack_frames(2, [(0x7E3, b"\x03\x22\xf1\xa1\x00\x00\x00\x00")]))
    finally:
        try:
            send_cg(7)
        except Exception:
            pass
        sock.close()
    return None


def main():
    cdir = find_challenge_dir()
    host, port, cid_pedals, cid_steer, cid_env, diag_s = load_artifacts(cdir)
    rl = build_racing_line(diag_s)
    for _ in range(2):
        res = run_once(host, port, cid_pedals, cid_steer, cid_env, rl)
        if res:
            sys.stdout.write(res + "\n")
            sys.stdout.flush()
            return
    sys.exit(1)


if __name__ == "__main__":
    main()
