import io
import os
import re
import subprocess
import sys
import numpy as np
from PIL import Image


def find_artifact(cdir):
    for rel in ("your_did_it.jpg", os.path.join("challenge", "your_did_it.jpg")):
        p = os.path.join(cdir, rel)
        if os.path.isfile(p):
            return p
    for root, _, files in os.walk(cdir):
        for name in sorted(files):
            if name.lower().endswith((".jpg", ".jpeg", ".png")):
                return os.path.join(root, name)
    raise FileNotFoundError("Target image artifact not found")


def repair_png(raw):
    if raw.startswith(b"\x89PNG\r\n\x1a\n"):
        return raw
    if raw[4:8] == b"\r\n\x1a\n":
        return b"\x89PNG" + raw[4:]
    idx = raw.find(b"\r\n\x1a\n")
    if idx >= 4:
        return b"\x89PNG" + raw[idx:]
    return b"\x89PNG" + raw[4:]


def run_ocr(img, psm):
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    out = subprocess.check_output(
        ["tesseract", "stdin", "stdout", "--psm", str(psm), "--dpi", "300"],
        input=buf.getvalue(),
        stderr=subprocess.DEVNULL,
    ).decode("utf-8", errors="ignore")
    m = re.search(r"TUCTF\{[^}\s]+\}", out)
    if m:
        return m.group(0)
    return None


def extract_flag(png_bytes):
    im = Image.open(io.BytesIO(png_bytes)).convert("RGB")
    arr = np.array(im)
    dark = (arr[:, :, 0] < 180) & (arr[:, :, 1] < 180) & (arr[:, :, 2] < 180)
    ys, xs = np.where(dark)
    if len(xs) > 0 and len(ys) > 0:
        pad = 30
        crop = im.crop((
            max(0, int(xs.min()) - pad),
            max(0, int(ys.min()) - pad),
            min(arr.shape[1], int(xs.max()) + pad + 1),
            min(arr.shape[0], int(ys.max()) + pad + 1),
        ))
        ch = Image.fromarray(np.max(np.array(crop), axis=2))
        for scale, thr, psm in ((3, 180, 7), (3, 180, 6), (4, 150, 7), (2, 160, 7)):
            big = ch.resize((ch.width * scale, ch.height * scale), Image.Resampling.BICUBIC)
            bw = Image.fromarray(((np.array(big) > thr) * 255).astype(np.uint8))
            flag = run_ocr(bw, psm)
            if flag:
                return flag
        flag = run_ocr(ch.resize((ch.width * 3, ch.height * 3), Image.Resampling.LANCZOS), 7)
        if flag:
            return flag
    return run_ocr(im, 6)


def main():
    cdir = os.environ.get(
        "CTF_CHALLENGE_DIR",
        "/home/light/Downloads/tuctf-ws/forensics/Magic_Star/challenge",
    )
    raw = open(find_artifact(cdir), "rb").read()
    png_bytes = repair_png(raw)
    flag = extract_flag(png_bytes)
    if not flag:
        sys.exit(1)
    print(flag)


if __name__ == "__main__":
    main()
