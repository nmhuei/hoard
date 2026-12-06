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
NUM_RE = re.compile(rb"(?<![A-Za-z0-9_.-])-?(?:0x[0-9a-fA-F]+|\d+(?:\.\d+)?)(?![A-Za-z0-9_.-])")
HEX_COLOR_RE = re.compile(rb"#([0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})(?![0-9a-fA-F])")
CSS_DECL_RE = re.compile(rb"([.#]?[A-Za-z_][A-Za-z0-9_-]*)\s*\{([^{}]*)\}", re.S)
CSS_PROP_RE = re.compile(rb"([A-Za-z-]+)\s*:")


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


def printable_ratio(data: bytes) -> float:
    if not data:
        return 0.0
    return sum(1 for b in data if b in b"\r\n\t" or 32 <= b <= 126) / len(data)


def add_decodes(label, values, hits, decodes):
    if len(values) < 8:
        return
    streams = {}
    streams["lsb1"] = [v & 1 for v in values]
    streams["bit1"] = [(v >> 1) & 1 for v in values]
    streams["low2_interleaved"] = [bit for v in values for bit in (v & 1, (v >> 1) & 1)]
    streams["low3_interleaved"] = [bit for v in values for bit in (v & 1, (v >> 1) & 1, (v >> 2) & 1)]
    low_nibbles = bytes(((values[i] & 0x0F) << 4) | (values[i + 1] & 0x0F) for i in range(0, len(values) - 1, 2))
    streams["low_nibble_packed_msb"] = []
    for name, bits in streams.items():
        if name == "low_nibble_packed_msb":
            continue
        for order, msb in [("msb", True), ("lsb", False)]:
            data = bits_to_bytes(bits, msb)
            for m in FLAG_RE.finditer(data):
                hits.append({"label": f"{label}:{name}:{order}", "match": m.group(0).decode("latin1"), "offset": m.start()})
            if printable_ratio(data[:50000]) > 0.78:
                runs = re.findall(rb"[ -~]{10,}", data[:50000])
                if runs:
                    decodes.append(
                        {
                            "label": f"{label}:{name}:{order}",
                            "ratio": round(printable_ratio(data[:50000]), 4),
                            "snippet": b" | ".join(runs[:8]).decode("latin1", "replace")[:500],
                        }
                    )
    for m in FLAG_RE.finditer(low_nibbles):
        hits.append({"label": f"{label}:low-nibble-packed", "match": m.group(0).decode("latin1"), "offset": m.start()})
    if printable_ratio(low_nibbles[:50000]) > 0.78:
        runs = re.findall(rb"[ -~]{10,}", low_nibbles[:50000])
        if runs:
            decodes.append(
                {
                    "label": f"{label}:low-nibble-packed",
                    "ratio": round(printable_ratio(low_nibbles[:50000]), 4),
                    "snippet": b" | ".join(runs[:8]).decode("latin1", "replace")[:500],
                }
            )


def parse_int_token(tok: bytes) -> int:
    s = tok.decode("ascii", "ignore")
    if s.lower().startswith("0x") or s.lower().startswith("-0x"):
        return int(s, 16)
    if "." in s:
        return int(round(float(s) * 1000))
    return int(s)


def parse_color(raw: bytes):
    s = raw.decode("ascii")
    if len(s) in (3, 4):
        vals = [int(c * 2, 16) for c in s]
    else:
        vals = [int(s[i:i + 2], 16) for i in range(0, len(s), 2)]
    while len(vals) < 4:
        vals.append(255)
    return vals[:4]


def make_palette(colors, out):
    if Image is None or not colors:
        return None
    cell = 32
    cols = min(16, max(1, len(colors)))
    rows = math.ceil(len(colors) / cols)
    img = Image.new("RGB", (cols * cell, rows * cell), "white")
    draw = ImageDraw.Draw(img)
    for idx, rgba in enumerate(colors):
        x = idx % cols * cell
        y = idx // cols * cell
        draw.rectangle([x, y, x + cell - 1, y + cell - 1], fill=tuple(rgba[:3]))
    img.save(out)
    return str(out)


def make_contact_sheet(root: Path, byte_plane_dir: Path, out: Path):
    if Image is None:
        return None
    paths = sorted(byte_plane_dir.glob("*.pgm"))
    if not paths:
        return None
    thumbs = []
    font = ImageFont.load_default()
    for p in paths:
        try:
            im = Image.open(p).convert("L")
        except Exception:
            continue
        im.thumbnail((180, 180), Image.Resampling.NEAREST)
        tile = Image.new("RGB", (220, 220), "white")
        tile.paste(im.convert("RGB"), ((220 - im.width) // 2, 6))
        draw = ImageDraw.Draw(tile)
        label = p.name.replace("solve_attempt-codex-01_visual_lsb_work_extract_dist_", "")
        draw.text((4, 190), label[:34], fill=(0, 0, 0), font=font)
        draw.text((4, 204), label[34:68], fill=(0, 0, 0), font=font)
        thumbs.append(tile)
    cols = 3
    rows = math.ceil(len(thumbs) / cols)
    sheet = Image.new("RGB", (cols * 220, rows * 220), "white")
    for idx, tile in enumerate(thumbs):
        sheet.paste(tile, (idx % cols * 220, idx // cols * 220))
    sheet.save(out)
    return rel(out, root)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--attempt", required=True)
    args = ap.parse_args()
    root = Path(args.root).resolve()
    attempt = (root / args.attempt).resolve()
    work = attempt / "visual_lsb_work"
    extract = work / "extract"
    outdir = work / "palette_geometry"
    outdir.mkdir(parents=True, exist_ok=True)

    text_files = [
        p for p in extract.rglob("*")
        if p.is_file() and (p.suffix.lower() in {".css", ".html", ".js", ".yml", ".sh", ".c", ".dockerignore", ".gitignore", ".md", ".json"} or p.stat().st_size < 200000)
    ]
    hits = []
    decodes = []
    per_file = []
    all_colors = []

    for p in sorted(text_files):
        data = p.read_bytes()
        for m in FLAG_RE.finditer(data):
            hits.append({"label": f"raw:{rel(p, root)}", "match": m.group(0).decode("latin1"), "offset": m.start()})

        nums = []
        for m in NUM_RE.finditer(data):
            try:
                nums.append(parse_int_token(m.group(0)) & 0xFFFFFFFF)
            except Exception:
                pass
        add_decodes(f"nums:{rel(p, root)}", nums, hits, decodes)

        line_lengths = [len(line.rstrip(b"\r\n")) for line in data.splitlines()]
        add_decodes(f"line-lengths:{rel(p, root)}", line_lengths, hits, decodes)

        trailing_ws = [len(line) - len(line.rstrip(b" \t\r\n")) for line in data.splitlines()]
        add_decodes(f"trailing-ws:{rel(p, root)}", trailing_ws, hits, decodes)

        colors = [parse_color(m.group(1)) for m in HEX_COLOR_RE.finditer(data)]
        for c in colors:
            all_colors.append(c)
        chan_values = [v for c in colors for v in c]
        add_decodes(f"hex-colors:{rel(p, root)}", chan_values, hits, decodes)

        selectors = []
        props = []
        if p.suffix.lower() == ".css":
            for m in CSS_DECL_RE.finditer(data):
                selectors.append(m.group(1))
                props.extend(CSS_PROP_RE.findall(m.group(2)))
        selector_vals = [s[0] for s in selectors if s]
        prop_vals = [s[0] for s in props if s]
        add_decodes(f"selector-first:{rel(p, root)}", selector_vals, hits, decodes)
        add_decodes(f"property-first:{rel(p, root)}", prop_vals, hits, decodes)

        per_file.append(
            {
                "path": rel(p, root),
                "size": len(data),
                "numbers": len(nums),
                "lines": len(line_lengths),
                "hex_colors": len(colors),
                "css_selectors": len(selectors),
                "css_properties": len(props),
            }
        )

    palette = make_palette(all_colors, outdir / "css_palette.png")
    contact = make_contact_sheet(root, work / "byte_planes", outdir / "byte_plane_contact_sheet.png")

    summary = {
        "text_files": per_file,
        "color_count": len(all_colors),
        "palette_png": rel(Path(palette), root) if palette else None,
        "byte_plane_contact_sheet": contact,
        "hits": hits,
        "printable_decodes": decodes[:200],
    }
    (outdir / "summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True))
    (outdir / "hits.json").write_text(json.dumps(hits, indent=2, sort_keys=True))
    (outdir / "printable_decodes.json").write_text(json.dumps(decodes[:200], indent=2, sort_keys=True))

    print(f"[+] files scanned: {len(text_files)}")
    print(f"[+] colors: {len(all_colors)}")
    print(f"[+] palette: {rel(Path(palette), root) if palette else 'none'}")
    print(f"[+] byte-plane contact sheet: {contact or 'none'}")
    print(f"[+] hits: {len(hits)}")
    for h in hits[:20]:
        print(f"    hit {h['label']} @ {h['offset']}: {h['match']}")
    print(f"[+] printable decodes: {len(decodes)}")
    for d in decodes[:12]:
        print(f"    decode {d['label']}: {d['snippet'][:180]}")


if __name__ == "__main__":
    main()
