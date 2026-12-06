#!/usr/bin/env python3
import argparse
import base64
import binascii
import hashlib
import json
import math
import os
import re
import shutil
import struct
import sys
import zipfile
from pathlib import Path

try:
    from PIL import Image
except Exception:
    Image = None


FLAG_RE = re.compile(rb"(?i)(?:grey|nhnc|flag)\{[ -~]{0,200}?\}")
DATA_URI_RE = re.compile(
    rb"data:image/([a-zA-Z0-9.+-]+);base64,([A-Za-z0-9+/=_-]{40,})"
)
BASE64_RE = re.compile(rb"(?<![A-Za-z0-9+/=_-])([A-Za-z0-9+/=_-]{96,})(?![A-Za-z0-9+/=_-])")
HEX_COLOR_RE = re.compile(rb"#([0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})(?![0-9a-fA-F])")
RGB_COLOR_RE = re.compile(
    rb"rgba?\(\s*([0-9]{1,3})\s*,\s*([0-9]{1,3})\s*,\s*([0-9]{1,3})(?:\s*,\s*([0-9.]+))?\s*\)"
)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def rel(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


def safe_extract_zip(zpath: Path, outdir: Path) -> list[Path]:
    if outdir.exists():
        shutil.rmtree(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    extracted: list[Path] = []
    with zipfile.ZipFile(zpath) as zf:
        for info in zf.infolist():
            name = info.filename
            if name.endswith("/"):
                continue
            target = (outdir / name).resolve()
            if outdir.resolve() not in target.parents and target != outdir.resolve():
                raise RuntimeError(f"refusing zip path traversal entry: {name}")
            target.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(info) as src, open(target, "wb") as dst:
                shutil.copyfileobj(src, dst)
            extracted.append(target)
    return extracted


def file_kind(data: bytes) -> str:
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return "png"
    if data.startswith(b"\xff\xd8\xff"):
        return "jpeg"
    if data.startswith((b"GIF87a", b"GIF89a")):
        return "gif"
    if data.startswith(b"RIFF") and data[8:12] == b"WEBP":
        return "webp"
    if data.startswith(b"\x00\x00\x01\x00"):
        return "ico"
    if data.startswith(b"PK\x03\x04"):
        return "zip"
    if data.startswith(b"\x7fELF"):
        return "elf"
    if data.lstrip().startswith((b"<!DOCTYPE", b"<html", b"<svg", b"<?xml")):
        return "markup"
    if b"\x00" not in data[:4096]:
        return "text"
    return "binary"


def printable_ratio(blob: bytes) -> float:
    if not blob:
        return 0.0
    good = sum(1 for b in blob if b in b"\r\n\t" or 32 <= b <= 126)
    return good / len(blob)


def bits_to_bytes(bits: list[int], msb_first: bool) -> bytes:
    usable = len(bits) - (len(bits) % 8)
    out = bytearray()
    for i in range(0, usable, 8):
        v = 0
        if msb_first:
            for bit in bits[i : i + 8]:
                v = (v << 1) | (bit & 1)
        else:
            for j, bit in enumerate(bits[i : i + 8]):
                v |= (bit & 1) << j
        out.append(v)
    return bytes(out)


def scan_bytes_for_flags(label: str, data: bytes, hits: list[dict], max_snippets: int = 8) -> None:
    for n, m in enumerate(FLAG_RE.finditer(data)):
        if n >= max_snippets:
            break
        start = max(0, m.start() - 40)
        end = min(len(data), m.end() + 40)
        hits.append(
            {
                "label": label,
                "offset": m.start(),
                "match": m.group(0).decode("latin1", "replace"),
                "context": data[start:end].decode("latin1", "replace"),
            }
        )


def interesting_text_snippet(data: bytes, min_ratio: float = 0.82) -> str | None:
    if len(data) < 8 or printable_ratio(data) < min_ratio:
        return None
    text = data.decode("latin1", "replace")
    text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]+", " ", text)
    runs = re.findall(r"[ -~]{12,}", text)
    if not runs:
        return None
    return " | ".join(runs[:6])[:600]


def decode_bits_candidates(label: str, bits: list[int], hits: list[dict], snippets: list[dict]) -> None:
    if len(bits) < 64:
        return
    for order_name, msb_first in [("msb", True), ("lsb", False)]:
        out = bits_to_bytes(bits, msb_first)
        scan_bytes_for_flags(f"{label}:{order_name}", out, hits)
        snip = interesting_text_snippet(out[:200000])
        if snip:
            snippets.append(
                {
                    "label": f"{label}:{order_name}",
                    "bytes": len(out),
                    "printable_ratio_first_200k": round(printable_ratio(out[:200000]), 4),
                    "snippet": snip,
                }
            )


def channel_bits_from_image(img, channel: int, bit: int) -> list[int]:
    pixels = img.getdata()
    return [px[channel] >> bit & 1 for px in pixels]


def interleaved_bits_from_image(img, channels: list[int], bit: int) -> list[int]:
    bits: list[int] = []
    for px in img.getdata():
        for ch in channels:
            bits.append(px[ch] >> bit & 1)
    return bits


def save_plane_image(img, channel: int, bit: int, out: Path) -> None:
    if Image is None:
        return
    plane = Image.new("L", img.size)
    plane.putdata([255 if (px[channel] >> bit) & 1 else 0 for px in img.getdata()])
    if max(img.size) < 800:
        scale = max(1, min(8, 800 // max(img.size)))
        if scale > 1:
            plane = plane.resize((img.size[0] * scale, img.size[1] * scale), Image.Resampling.NEAREST)
    plane.save(out)


def scan_image(path: Path, base_root: Path, plane_dir: Path, hits: list[dict], snippets: list[dict]) -> dict:
    info = {"path": rel(path, base_root), "status": "not-opened"}
    if Image is None:
        info["status"] = "pillow-unavailable"
        return info
    try:
        with Image.open(path) as im:
            info["format"] = im.format
            info["mode"] = im.mode
            info["size"] = list(im.size)
            img = im.convert("RGBA")
    except Exception as e:
        info["status"] = f"open-failed: {e}"
        return info
    info["status"] = "ok"
    channels = {"r": 0, "g": 1, "b": 2, "a": 3}
    safe_stem = re.sub(r"[^A-Za-z0-9_.-]+", "_", rel(path, base_root))[-160:]
    for cname, cidx in channels.items():
        for bit in range(4):
            bits = channel_bits_from_image(img, cidx, bit)
            decode_bits_candidates(f"image:{rel(path, base_root)}:{cname}{bit}", bits, hits, snippets)
            if bit < 2:
                out = plane_dir / f"{safe_stem}.{cname}{bit}.png"
                out.parent.mkdir(parents=True, exist_ok=True)
                save_plane_image(img, cidx, bit, out)
    for bit in range(2):
        for names, chs in [("rgb", [0, 1, 2]), ("rgba", [0, 1, 2, 3])]:
            decode_bits_candidates(
                f"image:{rel(path, base_root)}:{names}{bit}-interleaved",
                interleaved_bits_from_image(img, chs, bit),
                hits,
                snippets,
            )
    return info


def parse_hex_color(raw: bytes) -> list[int]:
    s = raw.decode("ascii")
    if len(s) in (3, 4):
        return [int(c * 2, 16) for c in s]
    return [int(s[i : i + 2], 16) for i in range(0, len(s), 2)]


def scan_css_colors(label: str, data: bytes, hits: list[dict], snippets: list[dict]) -> dict:
    channels: list[int] = []
    count_hex = 0
    count_rgb = 0
    for m in HEX_COLOR_RE.finditer(data):
        try:
            vals = parse_hex_color(m.group(1))
        except Exception:
            continue
        channels.extend(v & 0xFF for v in vals)
        count_hex += 1
    for m in RGB_COLOR_RE.finditer(data):
        vals = [int(m.group(i)) for i in (1, 2, 3)]
        if all(0 <= v <= 255 for v in vals):
            channels.extend(vals)
            count_rgb += 1
    if channels:
        bits = [v & 1 for v in channels]
        decode_bits_candidates(f"colors:{label}:all-channel-lsb", bits, hits, snippets)
        for offset_name, start in [("r", 0), ("g", 1), ("b", 2), ("a", 3)]:
            sub = channels[start::4 if len(channels) % 4 == 0 else 3]
            if len(sub) >= 8:
                decode_bits_candidates(f"colors:{label}:{offset_name}-lsb", [v & 1 for v in sub], hits, snippets)
    return {"hex_colors": count_hex, "rgb_colors": count_rgb, "channel_values": len(channels)}


def try_b64_decode(blob: bytes) -> bytes | None:
    for variant in ("std", "urlsafe"):
        b = blob
        b = b + b"=" * ((4 - len(b) % 4) % 4)
        try:
            if variant == "std":
                return base64.b64decode(b, validate=False)
            return base64.urlsafe_b64decode(b)
        except (binascii.Error, ValueError):
            continue
    return None


def carve_images(label: str, data: bytes, outdir: Path) -> list[Path]:
    carved: list[Path] = []
    specs = [
        ("png", b"\x89PNG\r\n\x1a\n", b"IEND\xaeB`\x82"),
        ("jpg", b"\xff\xd8\xff", b"\xff\xd9"),
        ("gif", b"GIF8", b"\x3b"),
        ("webp", b"RIFF", None),
    ]
    safe_label = re.sub(r"[^A-Za-z0-9_.-]+", "_", label)[-120:]
    for ext, magic, trailer in specs:
        start = 0
        idx = 0
        while True:
            pos = data.find(magic, start)
            if pos < 0:
                break
            end = None
            if ext == "webp" and data[pos + 8 : pos + 12] == b"WEBP" and pos + 8 <= len(data):
                if pos + 8 <= len(data):
                    size = struct.unpack_from("<I", data, pos + 4)[0] + 8
                    end = min(len(data), pos + size)
            elif trailer:
                t = data.find(trailer, pos + len(magic))
                if t >= 0:
                    end = t + len(trailer)
            if end is None or end <= pos:
                start = pos + len(magic)
                continue
            blob = data[pos:end]
            if len(blob) >= 32:
                out = outdir / f"{safe_label}.{pos:08x}.{idx}.{ext}"
                out.write_bytes(blob)
                carved.append(out)
                idx += 1
            start = pos + max(1, len(blob))
    return carved


def save_byte_plane_images(path: Path, base_root: Path, data: bytes, outdir: Path) -> list[str]:
    outputs: list[str] = []
    max_bytes = min(len(data), 2_000_000)
    if max_bytes < 1024:
        return outputs
    side = int(math.sqrt(max_bytes))
    usable = side * side
    if usable < 1024:
        return outputs
    safe_stem = re.sub(r"[^A-Za-z0-9_.-]+", "_", rel(path, base_root))[-160:]
    for bit in range(2):
        pixels = bytes(255 if ((b >> bit) & 1) else 0 for b in data[:usable])
        out = outdir / f"{safe_stem}.bytebit{bit}.{side}x{side}.pgm"
        out.write_bytes(f"P5\n{side} {side}\n255\n".encode() + pixels)
        outputs.append(rel(out, base_root))
    return outputs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--attempt", required=True)
    args = ap.parse_args()

    root = Path(args.root).resolve()
    attempt = (root / args.attempt).resolve()
    work = attempt / "visual_lsb_work"
    extract_dir = work / "extract"
    carved_dir = work / "carved"
    decoded_dir = work / "decoded_blobs"
    planes_dir = work / "planes"
    byte_planes_dir = work / "byte_planes"
    for d in [work, carved_dir, decoded_dir, planes_dir, byte_planes_dir]:
        d.mkdir(parents=True, exist_ok=True)

    zip_path = root / "handout" / "dist.zip"
    print(f"[+] PIL available: {Image is not None}")
    print(f"[+] safe-extracting {zip_path} -> {extract_dir}")
    extracted = safe_extract_zip(zip_path, extract_dir)
    print(f"[+] extracted files: {len(extracted)}")

    files: list[Path] = [zip_path] + extracted
    for inputs in sorted((root / "solve").glob("attempt-*/inputs")):
        if inputs.is_dir():
            files.extend(p for p in inputs.rglob("*") if p.is_file())

    inventory: list[dict] = []
    image_infos: list[dict] = []
    css_infos: list[dict] = []
    b64_infos: list[dict] = []
    byte_plane_outputs: list[str] = []
    hits: list[dict] = []
    snippets: list[dict] = []
    image_candidates: list[Path] = []

    for path in files:
        try:
            data = path.read_bytes()
        except Exception as e:
            inventory.append({"path": rel(path, root), "error": str(e)})
            continue
        kind = file_kind(data)
        inventory.append(
            {
                "path": rel(path, root),
                "size": len(data),
                "sha256": sha256(data),
                "kind": kind,
            }
        )
        scan_bytes_for_flags(f"raw:{rel(path, root)}", data, hits)
        bits = [b & 1 for b in data]
        decode_bits_candidates(f"byte-lsb:{rel(path, root)}", bits, hits, snippets)
        byte_plane_outputs.extend(save_byte_plane_images(path, root, data, byte_planes_dir))

        if kind in {"text", "markup"} or path.suffix.lower() in {".css", ".html", ".js", ".json", ".svg", ".md"}:
            css_infos.append({"path": rel(path, root), **scan_css_colors(rel(path, root), data, hits, snippets)})

            for n, m in enumerate(DATA_URI_RE.finditer(data)):
                raw = try_b64_decode(m.group(2))
                if not raw:
                    continue
                out = decoded_dir / f"data_uri_{len(b64_infos):04d}.{m.group(1).decode('ascii', 'replace')}"
                out.write_bytes(raw)
                b64_infos.append(
                    {
                        "source": rel(path, root),
                        "type": "data-uri",
                        "offset": m.start(),
                        "decoded_size": len(raw),
                        "kind": file_kind(raw),
                        "out": rel(out, root),
                        "sha256": sha256(raw),
                    }
                )
                scan_bytes_for_flags(f"data-uri:{rel(path, root)}:{n}", raw, hits)
                if file_kind(raw) in {"png", "jpeg", "gif", "webp", "ico"}:
                    image_candidates.append(out)

            for n, m in enumerate(BASE64_RE.finditer(data)):
                if n > 200:
                    break
                raw = try_b64_decode(m.group(1))
                if not raw or len(raw) < 32:
                    continue
                k = file_kind(raw)
                if k not in {"png", "jpeg", "gif", "webp", "ico", "text", "markup"} and not FLAG_RE.search(raw):
                    continue
                out = decoded_dir / f"b64_{len(b64_infos):04d}.{k}.bin"
                out.write_bytes(raw)
                b64_infos.append(
                    {
                        "source": rel(path, root),
                        "type": "long-base64",
                        "offset": m.start(),
                        "decoded_size": len(raw),
                        "kind": k,
                        "out": rel(out, root),
                        "sha256": sha256(raw),
                    }
                )
                scan_bytes_for_flags(f"b64:{rel(path, root)}:{n}", raw, hits)
                if k in {"png", "jpeg", "gif", "webp", "ico"}:
                    image_candidates.append(out)

        if kind in {"png", "jpeg", "gif", "webp", "ico"}:
            image_candidates.append(path)
        carved = carve_images(rel(path, root), data, carved_dir)
        image_candidates.extend(carved)

    seen = set()
    uniq_images: list[Path] = []
    for p in image_candidates:
        key = (str(p), p.stat().st_size if p.exists() else -1)
        if key not in seen:
            seen.add(key)
            uniq_images.append(p)

    print(f"[+] image candidates: {len(uniq_images)}")
    for p in uniq_images:
        image_infos.append(scan_image(p, root, planes_dir, hits, snippets))

    summary = {
        "pil_available": Image is not None,
        "zip": rel(zip_path, root),
        "extracted_count": len(extracted),
        "inventory": inventory,
        "css_color_scans": css_infos,
        "decoded_base64": b64_infos,
        "image_scans": image_infos,
        "byte_plane_outputs": byte_plane_outputs,
        "flag_hits": hits,
        "text_snippets": snippets[:200],
    }
    (work / "summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True))
    (work / "flag_hits.json").write_text(json.dumps(hits, indent=2, sort_keys=True))
    (work / "text_snippets.json").write_text(json.dumps(snippets[:200], indent=2, sort_keys=True))
    print(f"[+] wrote {rel(work / 'summary.json', root)}")
    print(f"[+] flag-like hits: {len(hits)}")
    for h in hits[:20]:
        print(f"    hit {h['label']} @ {h['offset']}: {h['match']}")
    print(f"[+] printable LSB snippets: {len(snippets)}")
    for s in snippets[:12]:
        print(f"    snippet {s['label']}: {s['snippet'][:160]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
