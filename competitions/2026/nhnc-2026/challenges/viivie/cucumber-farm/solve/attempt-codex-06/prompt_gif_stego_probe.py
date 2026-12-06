#!/usr/bin/env python3
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request


FLAG_RE = re.compile(rb"NHNC\{[^}\r\n]{0,200}\}")
PRINTABLE_RE = re.compile(rb"[\x20-\x7e]{4,}")
HEX_RE = re.compile(rb"^[0-9a-fA-F]+$")
B64_RE = re.compile(rb"^[A-Za-z0-9+/=_-]+$")

URLS = [
    (
        "prompt_6a10a59affc2898f06f6fff7943c6091",
        "https://truth.bahamut.com.tw/s01/202501/forum/47099/6a10a59affc2898f06f6fff7943c6091.GIF",
    ),
    (
        "related_92a9160e7bf464b1bb9baa3546430cf4",
        "https://truth.bahamut.com.tw/s01/202501/forum/47099/92a9160e7bf464b1bb9baa3546430cf4.GIF",
    ),
]


def now_tag():
    return time.strftime("%Y%m%d-%H%M%S")


def safe_decode_ascii(data):
    return data.decode("utf-8", "replace")


def strings(data, min_len=4):
    return PRINTABLE_RE.findall(data)


def bits_to_bytes(bits, mode):
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        b = 0
        chunk = bits[i : i + 8]
        if mode == "msb":
            for bit in chunk:
                b = (b << 1) | (bit & 1)
        else:
            for j, bit in enumerate(chunk):
                b |= (bit & 1) << j
        out.append(b)
    return bytes(out)


def limited_append(lst, value, limit=200):
    if len(lst) < limit:
        lst.append(value)


def scan_blob(label, data, result, derived=False):
    if not data:
        return
    for m in FLAG_RE.finditer(data):
        limited_append(
            result["flags"],
            {"label": label, "flag": safe_decode_ascii(m.group(0)), "offset": m.start(), "derived": derived},
        )

    interesting = []
    for s in strings(data, 4):
        low = s.lower()
        if b"nhnc" in low or b"flag" in low or b"cucumber" in low or b"mutsumi" in low or b"secret" in low:
            limited_append(interesting, safe_decode_ascii(s[:240]), 50)
    if interesting:
        limited_append(result["interesting_strings"], {"label": label, "strings": interesting}, 80)

    # Try short encoded printable runs, but keep this bounded.
    for s in strings(data, 8):
        if len(s) > 1000:
            continue
        if len(s) % 2 == 0 and len(s) >= 16 and HEX_RE.match(s):
            try:
                scan_blob(label + ":hex", bytes.fromhex(s.decode("ascii")), result, True)
            except ValueError:
                pass
        if len(s) >= 12 and B64_RE.match(s):
            cleaned = s.replace(b"-", b"+").replace(b"_", b"/")
            cleaned += b"=" * ((4 - len(cleaned) % 4) % 4)
            try:
                dec = base64.b64decode(cleaned, validate=False)
            except Exception:
                continue
            if dec and dec != s and sum(32 <= c <= 126 or c in (9, 10, 13) for c in dec) >= max(4, len(dec) // 2):
                scan_blob(label + ":b64", dec, result, True)


def run_tool(cmd, cwd, outbase):
    rec = {"cmd": cmd, "available": False}
    exe = shutil_which(cmd[0])
    if not exe:
        return rec
    rec["available"] = True
    try:
        proc = subprocess.run(cmd, cwd=str(cwd), stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30)
        stdout = proc.stdout[:200000]
        stderr = proc.stderr[:200000]
        Path(str(outbase) + ".stdout.txt").write_bytes(stdout)
        Path(str(outbase) + ".stderr.txt").write_bytes(stderr)
        rec.update({"returncode": proc.returncode, "stdout_file": Path(str(outbase) + ".stdout.txt").name, "stderr_file": Path(str(outbase) + ".stderr.txt").name})
    except Exception as exc:
        rec["error"] = repr(exc)
    return rec


def shutil_which(name):
    for part in os.environ.get("PATH", "").split(os.pathsep):
        p = Path(part) / name
        if p.exists() and os.access(str(p), os.X_OK):
            return str(p)
    return None


def read_subblocks(data, pos):
    chunks = []
    while pos < len(data):
        n = data[pos]
        pos += 1
        if n == 0:
            break
        chunks.append(data[pos : pos + n])
        pos += n
    return b"".join(chunks), pos


def parse_color_table(data, pos, size):
    end = pos + size * 3
    raw = data[pos:end]
    table = [tuple(raw[i : i + 3]) for i in range(0, len(raw), 3)]
    return table, raw, end


def lzw_decode(min_code_size, data, max_output):
    bitpos = 0

    def read_code(size):
        nonlocal bitpos
        if bitpos + size > len(data) * 8:
            return None
        val = 0
        for i in range(size):
            if data[(bitpos + i) // 8] & (1 << ((bitpos + i) % 8)):
                val |= 1 << i
        bitpos += size
        return val

    clear = 1 << min_code_size
    end = clear + 1

    def reset_table():
        table = {i: [i] for i in range(clear)}
        return table, end + 1, min_code_size + 1

    table, next_code, code_size = reset_table()
    prev = None
    out = []
    while True:
        code = read_code(code_size)
        if code is None:
            break
        if code == clear:
            table, next_code, code_size = reset_table()
            prev = None
            continue
        if code == end:
            break
        if code in table:
            entry = table[code][:]
        elif code == next_code and prev is not None:
            entry = prev + prev[:1]
        else:
            raise ValueError("bad LZW code %r at bit %r" % (code, bitpos))
        out.extend(entry)
        if prev is not None:
            table[next_code] = prev + entry[:1]
            next_code += 1
            if next_code == (1 << code_size) and code_size < 12:
                code_size += 1
        prev = entry
        if len(out) > max_output * 4:
            break
    return out


def deinterlace(indices, width, height):
    if len(indices) < width * height:
        return indices
    rows = [[0] * width for _ in range(height)]
    p = 0
    for start, step in ((0, 8), (4, 8), (2, 4), (1, 2)):
        for y in range(start, height, step):
            rows[y] = indices[p : p + width]
            p += width
    return [v for row in rows for v in row]


def save_ppm(path, width, height, indices, palette):
    if not palette or len(indices) < width * height or width * height > 1200000:
        return False
    buf = bytearray()
    buf.extend(("P6\n%d %d\n255\n" % (width, height)).encode())
    for idx in indices[: width * height]:
        if idx < len(palette) and len(palette[idx]) == 3:
            buf.extend(palette[idx])
        else:
            buf.extend(b"\x00\x00\x00")
    path.write_bytes(bytes(buf))
    return True


def analyze_bits(label, bits, result):
    if len(bits) < 32:
        return
    for mode in ("msb", "lsb"):
        blob = bits_to_bytes(bits, mode)
        scan_blob(label + ":" + mode, blob, result, True)


def analyze_indices(label, indices, palette, result):
    if not indices:
        return
    for plane in range(4):
        analyze_bits("%s:index-bit%d" % (label, plane), [(x >> plane) & 1 for x in indices], result)
    if palette:
        rgb = []
        for idx in indices:
            if idx < len(palette):
                rgb.extend(palette[idx])
        for plane in range(2):
            analyze_bits("%s:rgb-all-bit%d" % (label, plane), [(x >> plane) & 1 for x in rgb], result)
            for chan, off in (("r", 0), ("g", 1), ("b", 2)):
                analyze_bits("%s:%s-bit%d" % (label, chan, plane), [(rgb[i] >> plane) & 1 for i in range(off, len(rgb), 3)], result)


def parse_gif(path, result, outdir):
    data = path.read_bytes()
    scan_blob(path.name + ":raw", data, result)
    if len(data) < 13 or data[:3] != b"GIF":
        result["gif_error"] = "not a GIF"
        return
    pos = 6
    width = data[pos] | (data[pos + 1] << 8)
    height = data[pos + 2] | (data[pos + 3] << 8)
    packed = data[pos + 4]
    bg = data[pos + 5]
    aspect = data[pos + 6]
    pos += 7
    gct = []
    gct_raw = b""
    if packed & 0x80:
        gct_size = 1 << ((packed & 7) + 1)
        gct, gct_raw, pos = parse_color_table(data, pos, gct_size)
        scan_blob(path.name + ":global-color-table", gct_raw, result)
        analyze_bits(path.name + ":global-color-table-lsb", [x & 1 for x in gct_raw], result)
    frames = []
    extensions = []
    frame_no = 0
    while pos < len(data):
        marker = data[pos]
        pos += 1
        if marker == 0x3B:
            break
        if marker == 0x21:
            if pos >= len(data):
                break
            label = data[pos]
            pos += 1
            if label == 0xF9:
                size = data[pos]
                payload = data[pos + 1 : pos + 1 + size]
                pos = pos + 1 + size
                if pos < len(data) and data[pos] == 0:
                    pos += 1
                ext_name = "graphic-control"
            else:
                payload, pos = read_subblocks(data, pos)
                ext_name = {
                    0xFE: "comment",
                    0xFF: "application",
                    0x01: "plain-text",
                }.get(label, "extension-%02x" % label)
            extensions.append({"label": ext_name, "size": len(payload), "text": safe_decode_ascii(payload[:300])})
            scan_blob(path.name + ":ext:" + ext_name, payload, result)
            continue
        if marker != 0x2C:
            result.setdefault("parse_warnings", []).append("unknown marker 0x%02x at %d" % (marker, pos - 1))
            break
        if pos + 9 > len(data):
            break
        left = data[pos] | (data[pos + 1] << 8)
        top = data[pos + 2] | (data[pos + 3] << 8)
        w = data[pos + 4] | (data[pos + 5] << 8)
        h = data[pos + 6] | (data[pos + 7] << 8)
        img_packed = data[pos + 8]
        pos += 9
        palette = gct
        lct_raw = b""
        if img_packed & 0x80:
            lct_size = 1 << ((img_packed & 7) + 1)
            palette, lct_raw, pos = parse_color_table(data, pos, lct_size)
            scan_blob("%s:frame%d-local-color-table" % (path.name, frame_no), lct_raw, result)
            analyze_bits("%s:frame%d-local-color-table-lsb" % (path.name, frame_no), [x & 1 for x in lct_raw], result)
        if pos >= len(data):
            break
        min_code = data[pos]
        pos += 1
        compressed, pos = read_subblocks(data, pos)
        scan_blob("%s:frame%d-compressed" % (path.name, frame_no), compressed, result)
        frame = {
            "index": frame_no,
            "left": left,
            "top": top,
            "width": w,
            "height": h,
            "interlaced": bool(img_packed & 0x40),
            "compressed_sha256": hashlib.sha256(compressed).hexdigest(),
            "compressed_size": len(compressed),
            "min_code_size": min_code,
        }
        try:
            decoded = lzw_decode(min_code, compressed, max(1, w * h))
            frame["decoded_len"] = len(decoded)
            display = deinterlace(decoded[: w * h], w, h) if frame["interlaced"] else decoded[: w * h]
            analyze_indices("%s:frame%d-raw-indices" % (path.name, frame_no), decoded[: w * h], palette, result)
            if display != decoded[: w * h]:
                analyze_indices("%s:frame%d-display-indices" % (path.name, frame_no), display, palette, result)
            if frame_no < 8:
                ppm = outdir / ("%s_frame%03d.ppm" % (path.stem, frame_no))
                if save_ppm(ppm, w, h, display, palette):
                    frame["ppm"] = ppm.name
            frame["sample_indices"] = decoded[:32]
            frames.append({"meta": frame, "indices": display, "palette": palette})
        except Exception as exc:
            frame["decode_error"] = repr(exc)
            frames.append({"meta": frame, "indices": [], "palette": palette})
        frame_no += 1
    for i in range(1, len(frames)):
        a = frames[i - 1]["indices"]
        b = frames[i]["indices"]
        if a and b and len(a) == len(b):
            xor_vals = [(x ^ y) & 0xFF for x, y in zip(a, b)]
            diff_bits = [1 if x != y else 0 for x, y in zip(a, b)]
            analyze_indices("%s:frame%d-xor-prev" % (path.name, i), xor_vals, frames[i]["palette"], result)
            analyze_bits("%s:frame%d-diff-mask-prev" % (path.name, i), diff_bits, result)
    result["gif"] = {
        "header": safe_decode_ascii(data[:6]),
        "width": width,
        "height": height,
        "background": bg,
        "aspect": aspect,
        "global_color_count": len(gct),
        "extensions": extensions[:50],
        "frames": [f["meta"] for f in frames],
    }


def download(url, dest):
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 CTF asset probe",
            "Accept": "image/gif,image/*,*/*;q=0.8",
            "Referer": "https://forum.gamer.com.tw/",
        },
    )
    with urllib.request.urlopen(req, timeout=25) as r:
        data = r.read()
        dest.write_bytes(data)
        return {
            "status": getattr(r, "status", None),
            "headers": dict(r.headers.items()),
            "size": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
        }


def main():
    attempt_dir = Path(__file__).resolve().parent
    outdir = attempt_dir / "prompt-gif-stego-probe" / now_tag()
    outdir.mkdir(parents=True, exist_ok=True)
    summary = {"outdir": str(outdir), "assets": [], "flags": []}
    for name, url in URLS:
        asset = {"name": name, "url": url}
        path = outdir / (name + ".gif")
        try:
            asset.update(download(url, path))
            result = {"asset": name, "flags": [], "interesting_strings": []}
            for tool_name, cmd in (
                ("file", ["file", path.name]),
                ("binwalk", ["binwalk", path.name]),
                ("strings", ["strings", "-a", "-n", "4", path.name]),
            ):
                rec = run_tool(cmd, outdir, outdir / ("%s_%s" % (name, tool_name)))
                asset.setdefault("tools", {})[tool_name] = rec
                if rec.get("available") and rec.get("stdout_file"):
                    scan_blob("%s:%s-stdout" % (name, tool_name), (outdir / rec["stdout_file"]).read_bytes(), result)
            parse_gif(path, result, outdir)
            asset["analysis"] = result
            summary["flags"].extend(result["flags"])
        except urllib.error.HTTPError as exc:
            asset["error"] = "HTTPError:%s" % exc.code
            asset["headers"] = dict(exc.headers.items())
            try:
                asset["body_preview"] = safe_decode_ascii(exc.read()[:500])
            except Exception:
                pass
        except Exception as exc:
            asset["error"] = repr(exc)
        summary["assets"].append(asset)
    summary_path = outdir / "summary.json"
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=True), encoding="utf-8")
    print(json.dumps({"summary": str(summary_path), "flag_count": len(summary["flags"]), "assets": [(a.get("name"), a.get("size"), a.get("error")) for a in summary["assets"]]}, indent=2))
    if summary["flags"]:
        for hit in summary["flags"]:
            print(hit.get("flag", ""))
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
