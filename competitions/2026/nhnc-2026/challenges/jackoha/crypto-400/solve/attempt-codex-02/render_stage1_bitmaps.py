#!/usr/bin/env python3
import ast
from pathlib import Path

import explore_stage1_features as base


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"
OUT = HERE / "stage1_bitmaps.ppm"


def load_bits():
    rows = []
    for c, n in ast.literal_eval(DATA.read_text()):
        fs = []
        base.factor(n, fs)
        fs.sort()
        p, q = fs
        lp = base.legendre(c, p)
        lq = base.legendre(c, q)
        state = {(1, 1): 0, (1, -1): 1, (-1, 1): 2, (-1, -1): 3}[(lp, lq)]
        rows.append((c, n, p, q, lp, lq, state))
    streams = {
        "jacobi": [0 if lp * lq == 1 else 1 for _, _, _, _, lp, lq, _ in rows],
        "lp": [0 if lp == 1 else 1 for _, _, _, _, lp, _, _ in rows],
        "lq": [0 if lq == 1 else 1 for _, _, _, _, _, lq, _ in rows],
        "not_qr": [0 if state == 0 else 1 for *_, state in rows],
        "state01": [state & 1 for *_, state in rows],
        "state10": [(state >> 1) & 1 for *_, state in rows],
        "c_parity": [c & 1 for c, *_ in rows],
        "c_bit1": [(c >> 1) & 1 for c, *_ in rows],
        "c_bit2": [(c >> 2) & 1 for c, *_ in rows],
        "p_bit1": [(p >> 1) & 1 for _, _, p, *_ in rows],
        "q_bit1": [(q >> 1) & 1 for _, _, _, q, *_ in rows],
        "n_bit1": [(n >> 1) & 1 for _, n, *_ in rows],
    }
    for mapping in [0b1110, 0b0110, 0b1001, 0b1100, 0b0011]:
        streams[f"map_{mapping:04b}"] = [(mapping >> state) & 1 for *_, state in rows]
    return streams


def draw_text(img, x, y, text):
    # Tiny 3x5 block font for labels, enough to identify panels.
    font = {
        "0": ["111", "101", "101", "101", "111"], "1": ["010", "110", "010", "010", "111"],
        "2": ["111", "001", "111", "100", "111"], "3": ["111", "001", "111", "001", "111"],
        "4": ["101", "101", "111", "001", "001"], "5": ["111", "100", "111", "001", "111"],
        "6": ["111", "100", "111", "101", "111"], "7": ["111", "001", "010", "010", "010"],
        "8": ["111", "101", "111", "101", "111"], "9": ["111", "101", "111", "001", "111"],
        "_": ["000", "000", "000", "000", "111"], ":": ["000", "010", "000", "010", "000"],
    }
    cx = x
    for ch in text.lower():
        pat = font.get(ch, ["111", "100", "110", "100", "111"])
        for yy, row in enumerate(pat):
            for xx, bit in enumerate(row):
                if bit == "1" and 0 <= y + yy < len(img) and 0 <= cx + xx < len(img[0]):
                    img[y + yy][cx + xx] = (220, 0, 0)
        cx += 4


def paste_panel(img, x0, y0, bits, w, scale, invert=False):
    vals = [b ^ int(invert) for b in bits]
    h = len(vals) // w
    for y in range(h):
        for x in range(w):
            v = vals[y * w + x]
            color = (0, 0, 0) if v else (255, 255, 255)
            for dy in range(scale):
                for dx in range(scale):
                    img[y0 + y * scale + dy][x0 + x * scale + dx] = color


def main():
    streams = load_bits()
    dims = [(28, 32), (32, 28), (56, 16), (16, 56)]
    scale = 5
    panel_w = 56 * scale + 12
    panel_h = 56 * scale + 18
    cols = len(dims) * 2
    rows = len(streams)
    width = cols * panel_w
    height = rows * panel_h
    img = [[(245, 245, 245) for _ in range(width)] for _ in range(height)]
    for r, (name, bits) in enumerate(streams.items()):
        for d, (w, h) in enumerate(dims):
            for inv in [False, True]:
                c = d * 2 + int(inv)
                x0 = c * panel_w
                y0 = r * panel_h
                draw_text(img, x0 + 2, y0 + 2, f"{name[:8]}:{w}:{int(inv)}")
                paste_panel(img, x0 + 2, y0 + 12, bits, w, scale, invert=inv)
    with OUT.open("wb") as f:
        f.write(f"P6\n{width} {height}\n255\n".encode())
        for row in img:
            for r, g, b in row:
                f.write(bytes([r, g, b]))
    print(OUT)


if __name__ == "__main__":
    raise SystemExit(main())
