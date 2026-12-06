import os
import re
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
import cv2
import numpy as np
import soundfile as sf
from scipy.ndimage import median_filter


def resolve_base_url():
    url = os.environ.get("CTF_TARGET_URL", "").strip()
    if url:
        return url.rstrip("/")
    host = os.environ.get("CTF_HOST", "").strip()
    if host:
        port = os.environ.get("CTF_PORT", "").strip()
        scheme = "https" if port == "443" else "http"
        if port and port not in ("80", "443"):
            return f"{scheme}://{host}:{port}"
        return f"{scheme}://{host}"
    cdir = os.environ.get("CTF_CHALLENGE_DIR", ".").strip() or "."
    readme = os.path.join(cdir, "README.md")
    if os.path.isfile(readme):
        with open(readme, "r", encoding="utf-8", errors="ignore") as f:
            m = re.search(r"https?://[^\s`'\">)]+", f.read())
            if m:
                return m.group(0).rstrip("/")
    return "https://capture-the-wrapped.tuctf.com"


def fetch_bytes(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read()


def extract_flag_from_mp3(mp3_path, work_dir, tag):
    wav_path = os.path.join(work_dir, f"{tag}.wav")
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", mp3_path, "-ac", "1", wav_path],
        check=True,
    )
    data, sr = sf.read(wav_path)
    if data.ndim > 1:
        data = data.mean(axis=1)
    dur = len(data) / sr
    if dur <= 0:
        return ""

    coarse_png = os.path.join(work_dir, f"{tag}_coarse.png")
    subprocess.run(
        ["sox", wav_path, "-n", "spectrogram", "-r", "-x", "2000", "-y", "513", "-z", "90", "-o", coarse_png],
        check=True,
    )
    cimg = cv2.imread(coarse_png, cv2.IMREAD_GRAYSCALE)
    if cimg is None:
        return ""
    ch, cw = cimg.shape
    cband = cimg[int(ch * 0.02):int(ch * 0.075), :]
    col_p85 = np.percentile(cband, 85, axis=0)
    csm = median_filter(col_p85, size=25)
    cthr = np.median(csm) + 25
    xs = np.where(csm > cthr)[0]
    if len(xs) == 0:
        return ""
    t0 = max(0.0, (xs[0] / cw) * dur - 1.0)
    t1 = min(dur, (xs[-1] / cw) * dur + 1.0)
    if t1 <= t0:
        return ""

    px_w = max(800, int(round((t1 - t0) * 145)))
    zoom_png = os.path.join(work_dir, f"{tag}_zoom.png")
    subprocess.run(
        [
            "sox",
            wav_path,
            "-n",
            "trim",
            f"{t0:.3f}",
            f"{t1 - t0:.3f}",
            "spectrogram",
            "-r",
            "-x",
            str(px_w),
            "-y",
            "1025",
            "-z",
            "90",
            "-o",
            zoom_png,
        ],
        check=True,
    )
    zimg = cv2.imread(zoom_png, cv2.IMREAD_GRAYSCALE)
    if zimg is None:
        return ""
    zh, zw = zimg.shape
    zband = zimg[int(zh * 0.015):int(zh * 0.09), :]

    row_p90 = np.percentile(zband, 90, axis=1)
    r_thr = row_p90.min() + 0.35 * (row_p90.max() - row_p90.min())
    ys = np.where(row_p90 > r_thr)[0]
    if len(ys) == 0:
        return ""
    y0, y1 = max(0, ys[0] - 5), min(zband.shape[0], ys[-1] + 5)

    sub = zband[y0:y1, :]
    col_p85 = np.percentile(sub, 85, axis=0)
    zsm = median_filter(col_p85, size=25)
    z_thr = zsm.min() + 0.35 * (zsm.max() - zsm.min())
    zxs = np.where(zsm > z_thr)[0]
    if len(zxs) == 0:
        return ""
    x0, x1 = max(0, zxs[0] - 20), min(zw, zxs[-1] + 20)

    crop = sub[:, x0:x1]
    lo, hi = np.percentile(crop, [10, 98])
    norm = np.clip((crop - lo) / max(1e-6, hi - lo) * 255, 0, 255).astype(np.uint8)
    inv = 255 - norm

    target_w = max(600, int(round(inv.shape[1] * 0.53)))
    for target_h in (80, 75, 85):
        res = cv2.resize(inv, (target_w, target_h), interpolation=cv2.INTER_AREA)
        med = cv2.medianBlur(res, 3)
        _, bw = cv2.threshold(med, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        sep = cv2.dilate(bw, np.ones((1, 2), np.uint8), iterations=1)
        pad = cv2.copyMakeBorder(sep, 30, 30, 30, 30, cv2.BORDER_CONSTANT, value=255)
        ocr_png = os.path.join(work_dir, f"{tag}_ocr_{target_h}.png")
        cv2.imwrite(ocr_png, pad)
        out = subprocess.check_output(
            [
                "tesseract",
                ocr_png,
                "stdout",
                "--psm",
                "7",
                "-c",
                "tessedit_char_whitelist=TUCTF{}ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_",
            ],
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
        m = re.search(r"TUCTF\{[A-Z0-9_]+\}", out)
        if m:
            return m.group(0)
    return ""


def iter_local_mp3s():
    cdir = os.environ.get("CTF_CHALLENGE_DIR", "").strip()
    if not cdir or not os.path.isdir(cdir):
        return []
    found = []
    for root, _, files in os.walk(cdir):
        for name in sorted(files):
            if name.lower().endswith(".mp3"):
                found.append(os.path.join(root, name))
    return found


def solve():
    with tempfile.TemporaryDirectory() as work_dir:
        for idx, mp3_path in enumerate(iter_local_mp3s()):
            flag = extract_flag_from_mp3(mp3_path, work_dir, f"local_{idx}")
            if flag:
                return flag

        base_url = resolve_base_url()
        html = fetch_bytes(f"{base_url}/").decode("utf-8", errors="ignore")
        scripts = re.findall(r'<script[^>]+src=["\']([^"\']+)["\']', html)
        if "app.js" not in scripts:
            scripts.append("app.js")

        tracks = []
        for s in scripts:
            js_url = urllib.parse.urljoin(f"{base_url}/", s)
            try:
                js = fetch_bytes(js_url).decode("utf-8", errors="ignore")
            except Exception:
                continue
            for rel in re.findall(r'src\s*:\s*["\']([^"\']+\.mp3)["\']', js):
                if rel not in tracks:
                    tracks.append(rel)

        if not tracks:
            tracks = [f"audio/t{i}.mp3" for i in (3, 1, 2, 4, 5)]

        for idx, rel in enumerate(tracks):
            track_url = urllib.parse.urljoin(f"{base_url}/", rel)
            mp3_data = fetch_bytes(track_url)
            mp3_path = os.path.join(work_dir, f"track_{idx}.mp3")
            with open(mp3_path, "wb") as f:
                f.write(mp3_data)
            flag = extract_flag_from_mp3(mp3_path, work_dir, f"remote_{idx}")
            if flag:
                return flag

    raise RuntimeError("Flag not recovered")


if __name__ == "__main__":
    print(solve())
