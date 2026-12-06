#!/usr/bin/env python3
import argparse
import json
import math
import re
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except Exception:
    Image = None
    ImageDraw = None
    ImageFont = None


FLAG_RE = re.compile(rb"(?i)(?:grey|nhnc|flag)\{[ -~]{0,200}?\}")


def rel(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


def bits_to_bytes(bits, msb_first):
    out = bytearray()
    usable = len(bits) - len(bits) % 8
    for i in range(0, usable, 8):
        v = 0
        if msb_first:
            for b in bits[i:i + 8]:
                v = (v << 1) | (b & 1)
        else:
            for j, b in enumerate(bits[i:i + 8]):
                v |= (b & 1) << j
        out.append(v)
    return bytes(out)


def render_bitplane(data: bytes, bit: int, width: int, max_pixels: int = 786_432):
    if Image is None:
        return None
    usable = min(len(data), max_pixels)
    height = usable // width
    usable = height * width
    if height < 8 or usable <= 0:
        return None
    pixels = bytes(255 if ((b >> bit) & 1) else 0 for b in data[:usable])
    return Image.frombytes("L", (width, height), pixels)


def sample_windows(data: bytes, size: int = 786_432):
    if len(data) <= size:
        return [("all", data)]
    mid = max(0, len(data) // 2 - size // 2)
    return [
        ("head", data[:size]),
        ("mid", data[mid:mid + size]),
        ("tail", data[-size:]),
    ]


def make_sheet(root: Path, label: str, data: bytes, out: Path):
    if Image is None:
        return None
    font = ImageFont.load_default()
    widths = [64, 96, 128, 160, 256, 320, 512, 768]
    tiles = []
    for wname, wdata in sample_windows(data):
        for bit in [0, 1, 7]:
            for width in widths:
                im = render_bitplane(wdata, bit, width)
                if im is None:
                    continue
                thumb = im.convert("RGB")
                thumb.thumbnail((180, 180), Image.Resampling.NEAREST)
                tile = Image.new("RGB", (220, 218), "white")
                tile.paste(thumb, ((220 - thumb.width) // 2, 4))
                draw = ImageDraw.Draw(tile)
                draw.text((4, 186), f"{wname} bit {bit} w {width}", fill=(0, 0, 0), font=font)
                draw.text((4, 201), f"{label[:32]}", fill=(0, 0, 0), font=font)
                tiles.append(tile)
    cols = 4
    rows = math.ceil(len(tiles) / cols)
    sheet = Image.new("RGB", (cols * 220, rows * 218), "white")
    for idx, tile in enumerate(tiles):
        sheet.paste(tile, (idx % cols * 220, idx // cols * 218))
    sheet.save(out)
    return rel(out, root)


def scan_projection_decodes(label: str, data: bytes, hits: list, decodes: list):
    widths = [64, 96, 128, 160, 256, 320, 512, 768]
    for wname, wdata in sample_windows(data):
        for bit in [0, 1, 7]:
            bits = [(b >> bit) & 1 for b in wdata]
            for width in widths:
                rows = len(bits) // width
                if rows < 8:
                    continue
                row_parity = [sum(bits[r * width:(r + 1) * width]) & 1 for r in range(rows)]
                col_parity = [sum(bits[c::width]) & 1 for c in range(width)]
                for name, stream in [("row-parity", row_parity), ("col-parity", col_parity)]:
                    for order, msb in [("msb", True), ("lsb", False)]:
                        out = bits_to_bytes(stream, msb)
                        for m in FLAG_RE.finditer(out):
                            hits.append(
                                {
                                    "label": f"{label}:{wname}:bit{bit}:w{width}:{name}:{order}",
                                    "offset": m.start(),
                                    "match": m.group(0).decode("latin1", "replace"),
                                }
                            )
                        sample = out[:200000]
                        runs = re.findall(rb"[ -~]{12,}", sample)
                        ratio = sum(1 for b in sample if b in b"\r\n\t" or 32 <= b <= 126) / max(1, len(sample))
                        if runs and ratio > 0.76:
                            decodes.append(
                                {
                                    "label": f"{label}:{wname}:bit{bit}:w{width}:{name}:{order}",
                                    "snippet": b" | ".join(runs[:6]).decode("latin1", "replace")[:400],
                                }
                            )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--attempt", required=True)
    args = ap.parse_args()
    root = Path(args.root).resolve()
    attempt = (root / args.attempt).resolve()
    work = attempt / "visual_lsb_work"
    extract = work / "extract"
    outdir = work / "multiwidth_planes"
    outdir.mkdir(parents=True, exist_ok=True)

    targets = [root / "handout" / "dist.zip"]
    targets.extend(sorted((extract / "dist" / "bin").glob("*")))
    targets.extend(sorted((extract / "dist" / "public" / "assets").glob("*")))
    targets = [p for p in targets if p.is_file()]

    hits = []
    decodes = []
    sheets = []
    for p in targets:
        data = p.read_bytes()
        label = rel(p, root).replace("/", "_")
        print(f"[+] target {label} size={len(data)}")
        sheet = make_sheet(root, label, data, outdir / f"{label}.multiwidth.png")
        if sheet:
            sheets.append(sheet)
        scan_projection_decodes(label, data, hits, decodes)

    summary = {"targets": [rel(p, root) for p in targets], "sheets": sheets, "hits": hits, "decodes": decodes[:100]}
    (outdir / "summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True))
    (outdir / "hits.json").write_text(json.dumps(hits, indent=2, sort_keys=True))
    (outdir / "decodes.json").write_text(json.dumps(decodes[:100], indent=2, sort_keys=True))
    print(f"[+] targets: {len(targets)}")
    print(f"[+] sheets: {len(sheets)}")
    print(f"[+] hits: {len(hits)}")
    print(f"[+] decodes: {len(decodes)}")
    for h in hits[:20]:
        print(f"    hit {h['label']}: {h['match']}")
    for d in decodes[:10]:
        print(f"    decode {d['label']}: {d['snippet'][:180]}")


if __name__ == "__main__":
    main()
