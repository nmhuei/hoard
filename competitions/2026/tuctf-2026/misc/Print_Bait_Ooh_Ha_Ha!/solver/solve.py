import concurrent.futures
import math
import os
import re
import socket
import sys
import time
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ALPHABET = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789{}_-"
DEFAULT_FONT = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"


def find_endpoint():
    env_host = os.environ.get("HOST") or os.environ.get("CTF_HOST")
    env_port = os.environ.get("PORT") or os.environ.get("CTF_PORT")
    if env_host and env_port:
        return env_host.strip(), int(env_port)
    candidates = []
    if len(sys.argv) > 1:
        arg = sys.argv[1]
        candidates.append(os.path.join(arg, "challenge", "README.md"))
        candidates.append(os.path.join(arg, "README.md"))
    cdir = os.environ.get("CHALLENGE_DIR")
    if cdir:
        candidates.append(os.path.join(cdir, "challenge", "README.md"))
        candidates.append(os.path.join(cdir, "README.md"))
    here = os.path.dirname(os.path.abspath(__file__))
    candidates.extend([
        os.path.join(os.getcwd(), "challenge", "README.md"),
        os.path.join(os.getcwd(), "README.md"),
        os.path.join(here, "challenge", "README.md"),
        os.path.join(here, "README.md"),
        "/home/light/Downloads/tuctf-ws/misc/Print_Bait_Ooh_Ha_Ha!/challenge/README.md",
    ])
    pat = re.compile(r"\bnc\s+([A-Za-z0-9._-]+)\s+(\d+)\b")
    for path in candidates:
        if os.path.isfile(path):
            with open(path, "r", encoding="utf-8", errors="replace") as f:
                m = pat.search(f.read())
            if m:
                return m.group(1), int(m.group(2))
    return "chal.tuctf.com", 30003


def find_font():
    if os.path.isfile(DEFAULT_FONT):
        return DEFAULT_FONT
    for root, _, files in os.walk("/usr/share/fonts"):
        for fn in sorted(files):
            if fn.lower() == "notoserif-regular.ttf":
                return os.path.join(root, fn)
    for root, _, files in os.walk("/usr/share/fonts"):
        for fn in sorted(files):
            fl = fn.lower()
            if "serif" in fl and "regular" in fl and fl.endswith(".ttf"):
                return os.path.join(root, fn)
    raise FileNotFoundError("No Serif TrueType font available")


def connect_init(host, port, retries=8):
    last_err = None
    for attempt in range(retries):
        s = None
        try:
            s = socket.create_connection((host, port), timeout=6.0)
            s.settimeout(6.0)
            s.sendall(b"\n")
            buf = b""
            while b"ok\n" not in buf[-16:] and b"ok\r\n" not in buf[-16:]:
                chunk = s.recv(4096)
                if not chunk:
                    raise EOFError("EOF during banner")
                buf += chunk
            return s
        except Exception as exc:
            last_err = exc
            if s is not None:
                try:
                    s.close()
                except OSError:
                    pass
            time.sleep(0.8 + 0.4 * attempt)
    raise RuntimeError(f"Failed to connect to {host}:{port}: {last_err}")


def list_gcode_files(host, port):
    for attempt in range(5):
        s = connect_init(host, port)
        try:
            s.settimeout(10.0)
            s.sendall(b"M20\n")
            buf = b""
            while b"End file list" not in buf:
                chunk = s.recv(4096)
                if not chunk:
                    break
                buf += chunk
            files = []
            in_list = False
            for line in buf.decode("utf-8", errors="replace").splitlines():
                line = line.strip()
                if line == "Begin file list":
                    in_list = True
                elif line == "End file list":
                    break
                elif in_list and line:
                    files.append(line)
            if files:
                return files
        finally:
            s.close()
        time.sleep(1.0)
    raise RuntimeError("M20 returned empty file list")


def fetch_file_layer0(host, port, filename, stagger=0.0):
    if stagger > 0.0:
        time.sleep(stagger)
    for attempt in range(5):
        s = connect_init(host, port)
        try:
            s.settimeout(10.0)
            s.sendall(f"M23 {filename}\n".encode("ascii"))
            ack = b""
            while b"ok\n" not in ack[-16:] and b"ok\r\n" not in ack[-16:]:
                chunk = s.recv(4096)
                if not chunk:
                    raise EOFError("EOF during M23")
                ack += chunk
            s.sendall(b"M24\n")
            s.settimeout(15.0)
            data = b""
            maxz = None
            while True:
                chunk = s.recv(65536)
                if not chunk:
                    break
                data += chunk
                if maxz is None and b";MAXZ:" in data:
                    for raw_ln in data.splitlines():
                        if raw_ln.startswith(b";MAXZ:"):
                            maxz = float(raw_ln.split(b":", 1)[1].strip())
                            break
                    if maxz is not None and maxz > 5.0:
                        return filename, ""
                if b";LAYER:1\n" in data or b";LAYER:1\r\n" in data or b"Done printing file" in data[-512:]:
                    return filename, data.decode("utf-8", errors="replace")
            if b";LAYER:0" in data:
                return filename, data.decode("utf-8", errors="replace")
        except Exception:
            pass
        finally:
            try:
                s.close()
            except OSError:
                pass
        time.sleep(1.0 + 0.5 * attempt)
    return filename, ""


def parse_layer0(text):
    segs = []
    hdr = {}
    x = 0.0
    y = 0.0
    z = 0.0
    e = 0.0
    abs_e = True
    abs_xyz = True
    in_l0 = False
    for line in text.splitlines():
        if line.startswith(";") and ":" in line and not in_l0:
            k, _, v = line[1:].partition(":")
            hdr[k.strip()] = v.strip()
        if line.startswith(";LAYER:0"):
            in_l0 = True
            continue
        if line.startswith(";LAYER:1"):
            break
        s = line.split(";")[0].strip()
        if not s:
            continue
        parts = s.split()
        cmd = parts[0]
        if cmd == "M82":
            abs_e = True
        elif cmd == "M83":
            abs_e = False
        elif cmd == "G90":
            abs_xyz = True
        elif cmd == "G91":
            abs_xyz = False
        elif cmd == "G92":
            for p in parts[1:]:
                if len(p) < 2:
                    continue
                axis = p[0]
                if axis == "E":
                    e = float(p[1:])
                elif axis == "X":
                    x = float(p[1:])
                elif axis == "Y":
                    y = float(p[1:])
                elif axis == "Z":
                    z = float(p[1:])
        elif cmd in ("G0", "G1"):
            nx, ny, nz, ne = x, y, z, e
            for p in parts[1:]:
                if len(p) < 2:
                    continue
                axis = p[0]
                if axis == "X":
                    val = float(p[1:])
                    nx = val if abs_xyz else x + val
                elif axis == "Y":
                    val = float(p[1:])
                    ny = val if abs_xyz else y + val
                elif axis == "Z":
                    val = float(p[1:])
                    nz = val if abs_xyz else z + val
                elif axis == "E":
                    val = float(p[1:])
                    ne = val if abs_e else e + val
            if cmd == "G1" and in_l0 and ne > e and (nx != x or ny != y):
                segs.append((x, y, nx, ny))
            x, y, z, e = nx, ny, nz, ne
    return hdr, segs


def pt_seg_dist(px, py, ax, ay, bx, by):
    dx = bx - ax
    dy = by - ay
    l2 = dx * dx + dy * dy
    if l2 == 0.0:
        return math.hypot(px - ax, py - ay)
    t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / l2))
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))


def seg_dist(s1, s2):
    ax, ay, bx, by = s1
    cx, cy, dx, dy = s2
    return min(
        pt_seg_dist(ax, ay, cx, cy, dx, dy),
        pt_seg_dist(bx, by, cx, cy, dx, dy),
        pt_seg_dist(cx, cy, ax, ay, bx, by),
        pt_seg_dist(dx, dy, ax, ay, bx, by),
    )


def cluster_2d(segs, eps=0.42):
    n = len(segs)
    parent = list(range(n))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i in range(n):
        ax, ay, bx, by = segs[i]
        bxi0 = min(ax, bx) - eps
        bxi1 = max(ax, bx) + eps
        byi0 = min(ay, by) - eps
        byi1 = max(ay, by) + eps
        for j in range(i + 1, n):
            if find(i) == find(j):
                continue
            cx, cy, dx, dy = segs[j]
            if max(cx, dx) < bxi0 or min(cx, dx) > bxi1:
                continue
            if max(cy, dy) < byi0 or min(cy, dy) > byi1:
                continue
            if seg_dist(segs[i], segs[j]) <= eps:
                parent[find(i)] = find(j)
    groups = {}
    for i, seg in enumerate(segs):
        groups.setdefault(find(i), []).append(seg)
    comps = []
    for g in groups.values():
        xs = [c for s in g for c in (s[0], s[2])]
        ys = [c for s in g for c in (s[1], s[3])]
        slen = sum(math.hypot(s[2] - s[0], s[3] - s[1]) for s in g)
        if slen >= 0.6:
            comps.append((min(xs), max(xs), min(ys), max(ys), slen, g))
    comps.sort(key=lambda c: c[0])
    return comps


def build_unit_templates(font_path, cap_px=64.0):
    f_probe = ImageFont.truetype(font_path, 200)
    cap_200 = -f_probe.getbbox("H", anchor="ls")[1]
    fsize = int(round(200.0 * cap_px / cap_200))
    fnt = ImageFont.truetype(font_path, fsize)
    real_cap = float(-fnt.getbbox("H", anchor="ls")[1])
    templates = {}
    for ch in ALPHABET:
        bb = fnt.getbbox(ch, anchor="ls")
        if bb is None or bb[2] <= bb[0] or bb[3] <= bb[1]:
            continue
        pad = 8
        w = (bb[2] - bb[0]) + 2 * pad
        h = (bb[3] - bb[1]) + 2 * pad
        ox = -bb[0] + pad
        oy = -bb[1] + pad
        img = Image.new("L", (w, h), 0)
        ImageDraw.Draw(img).text((ox, oy), ch, fill=255, font=fnt, anchor="ls")
        arr = np.array(img) > 127
        ys, xs = np.nonzero(arr)
        crop = arr[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        bot_u = (oy - ys.max()) / real_cap
        top_u = (oy - ys.min()) / real_cap
        w_u = crop.shape[1] / real_cap
        h_u = crop.shape[0] / real_cap
        templates[ch] = (crop, bot_u, top_u, w_u, h_u)
    return templates, real_cap


def render_comp_in_cap_units(comp, base_y, cap_mm, unit_px, nozzle_r_mm=0.22, close_r_mm=0.14):
    x0, x1, y0, y1, _, segs = comp
    px_per_mm = unit_px / cap_mm
    pad_mm = nozzle_r_mm + close_r_mm + 0.15
    w = max(8, int(round((x1 - x0 + 2.0 * pad_mm) * px_per_mm)))
    h = max(8, int(round((y1 - y0 + 2.0 * pad_mm) * px_per_mm)))
    img = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(img)
    r_px = max(1, int(round(nozzle_r_mm * px_per_mm)))
    for ax, ay, bx, by in segs:
        p0 = ((ax - x0 + pad_mm) * px_per_mm, h - 1 - (ay - y0 + pad_mm) * px_per_mm)
        p1 = ((bx - x0 + pad_mm) * px_per_mm, h - 1 - (by - y0 + pad_mm) * px_per_mm)
        d.line([p0, p1], fill=255, width=2 * r_px + 1)
        for px, py in (p0, p1):
            d.ellipse([px - r_px, py - r_px, px + r_px, py + r_px], fill=255)
    c_px = int(round(close_r_mm * px_per_mm))
    if c_px >= 1:
        k = 2 * c_px + 1
        img = img.filter(ImageFilter.MaxFilter(k)).filter(ImageFilter.MinFilter(k))
    arr = np.array(img) > 127
    ys, xs = np.nonzero(arr)
    crop = arr[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    bot_mm = (y0 - pad_mm) + (h - 1 - ys.max()) / px_per_mm - base_y
    top_mm = (y0 - pad_mm) + (h - 1 - ys.min()) / px_per_mm - base_y
    return crop, bot_mm / cap_mm, top_mm / cap_mm, crop.shape[1] / unit_px, crop.shape[0] / unit_px


def centered_iou(a, b):
    ha, wa = a.shape
    hb, wb = b.shape
    h = max(ha, hb) + 6
    w = max(wa, wb) + 6
    ca = np.zeros((h, w), dtype=bool)
    ya = (h - ha) // 2
    xa = (w - wa) // 2
    ca[ya:ya + ha, xa:xa + wa] = a
    yb0 = (h - hb) // 2
    xb0 = (w - wb) // 2
    best = 0.0
    sa = int(a.sum())
    sb = int(b.sum())
    for dy in (-2, 0, 2):
        for dx in (-2, 0, 2):
            yb = yb0 + dy
            xb = xb0 + dx
            inter = int(np.logical_and(ca[yb:yb + hb, xb:xb + wb], b).sum())
            union = sa + sb - inter
            if union > 0:
                val = inter / union
                if val > best:
                    best = val
    return best


def decode_gcode_text(text, templates, unit_px):
    hdr, segs = parse_layer0(text)
    if float(hdr.get("MAXZ", "999")) > 5.0 or not segs:
        return None
    comps = cluster_2d(segs, eps=0.42)
    tall = [c for c in comps if (c[3] - c[2]) > 1.5]
    if not tall:
        return None
    base_y = float(np.median([c[2] - 0.21 for c in tall]))
    tops = sorted([c[3] + 0.21 - base_y for c in tall])
    est_min = max(3.0, min(tops) * 0.85)
    est_max = max(tops) * 1.15
    best_score = -1e9
    best_text = ""
    for cap_mm in np.linspace(est_min, est_max, 25):
        tot = 0.0
        chars = []
        for idx, comp in enumerate(comps):
            if idx > 0:
                gap = comp[0] - comps[idx - 1][1]
                if gap > 0.65 * cap_mm:
                    chars.append("_")
            g_crop, g_bot, g_top, g_w, g_h = render_comp_in_cap_units(comp, base_y, cap_mm, unit_px)
            best_ch = "?"
            best_sc = -2.0
            for ch, (t_crop, t_bot, t_top, t_w, t_h) in templates.items():
                v_diff = abs(g_bot - t_bot) + abs(g_top - t_top)
                s_diff = abs(g_w - t_w) + abs(g_h - t_h)
                if v_diff > 0.35 or s_diff > 0.45:
                    continue
                iou = centered_iou(g_crop, t_crop)
                sc = iou - 0.6 * v_diff - 0.3 * s_diff
                if sc > best_sc:
                    best_sc = sc
                    best_ch = ch
            tot += best_sc
            chars.append(best_ch)
        if tot > best_score:
            best_score = tot
            best_text = "".join(chars)
    hdr_time = float(hdr.get("TIME", "0"))
    return hdr_time, best_text


def order_fragments(decoded_items):
    def sort_key(item):
        hdr_time, text = item
        has_open = "{" in text
        has_close = "}" in text
        if has_open and not has_close:
            rank = 0
        elif has_close and not has_open:
            rank = 2
        else:
            rank = 1
        return (rank, hdr_time, text)

    ordered = sorted(decoded_items, key=sort_key)
    raw = "".join(text for _, text in ordered)
    prefix, sep, rest = raw.partition("{")
    if sep:
        return prefix.upper() + sep + rest
    return raw


def main():
    host, port = find_endpoint()
    font_path = find_font()
    templates, unit_px = build_unit_templates(font_path, cap_px=64.0)
    files = list_gcode_files(host, port)
    fetched = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(6, max(1, len(files)))) as ex:
        futs = [
            ex.submit(fetch_file_layer0, host, port, fn, 0.2 * idx)
            for idx, fn in enumerate(files)
        ]
        for fut in concurrent.futures.as_completed(futs):
            fn, text = fut.result()
            if text:
                fetched[fn] = text
    decoded = []
    for fn in sorted(fetched):
        res = decode_gcode_text(fetched[fn], templates, unit_px)
        if res is not None:
            decoded.append(res)
    flag = order_fragments(decoded)
    print(flag)


if __name__ == "__main__":
    main()
