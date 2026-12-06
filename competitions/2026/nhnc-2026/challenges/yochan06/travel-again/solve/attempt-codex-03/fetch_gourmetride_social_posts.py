#!/usr/bin/env python3
from __future__ import annotations

import html
import io
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw


BASE = Path(__file__).resolve().parent
OUT = BASE / "gourmetride_social_posts"
OUT.mkdir(exist_ok=True)
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"

POSTS = [
    ("instagram_shinsatsunai_no9", "https://www.instagram.com/p/DOCS8s7kghD/"),
    ("instagram_higashitotsuta_no8", "https://www.instagram.com/p/DKQ7_KPSQb6/"),
    (
        "facebook_higashitotsuta_no8",
        "https://www.facebook.com/gourmetfondtn/posts/1322868936205387/",
    ),
    (
        "facebook_shinsatsunai_no9",
        "https://www.facebook.com/gourmetfondtn/posts/1331992488626365/",
    ),
    ("x_shinsatsunai_no9", "https://x.com/3jKAsPG0p322115/status/1962280391483826492"),
]


def fetch(url: str, timeout: int = 30) -> bytes:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": UA,
            "Accept-Language": "ja,en-US;q=0.8,en;q=0.6",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def find_image_urls(text: str) -> list[str]:
    urls: list[str] = []
    patterns = [
        r'<meta[^>]+(?:property|name)=["\']og:image(?::secure_url)?["\'][^>]+content=["\']([^"\']+)["\']',
        r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+(?:property|name)=["\']og:image(?::secure_url)?["\']',
        r'"display_url"\s*:\s*"([^"]+)"',
        r'"thumbnail_src"\s*:\s*"([^"]+)"',
        r'"url"\s*:\s*"(https?:\\/\\/[^"]+\.(?:jpg|jpeg|png)[^"]*)"',
        r'https?:\\/\\/[^"\\]+\.(?:jpg|jpeg|png)[^"\\]*',
    ]
    for pat in patterns:
        for m in re.finditer(pat, text, flags=re.I):
            val = m.group(1) if m.groups() else m.group(0)
            val = html.unescape(val).replace("\\/", "/")
            val = val.encode("utf-8").decode("unicode_escape", "ignore") if "\\u" in val else val
            if val.startswith("http") and val not in urls:
                urls.append(val)
    return urls


def download_image(url: str, name: str) -> Path | None:
    try:
        raw = fetch(url)
        img = Image.open(io.BytesIO(raw)).convert("RGB")
        path = OUT / f"{name}.jpg"
        img.save(path, quality=92)
        return path
    except Exception as e:
        print(f"image_fail {name}: {e} url={url[:160]}")
        return None


def make_contact(paths: list[tuple[str, Path]]) -> None:
    if not paths:
        return
    thumbs = []
    for label, path in paths:
        img = Image.open(path).convert("RGB")
        img.thumbnail((420, 420))
        thumb = Image.new("RGB", (440, 470), "white")
        thumb.paste(img, ((440 - img.width) // 2, 10))
        d = ImageDraw.Draw(thumb)
        d.text((10, 430), label[:60], fill=(0, 0, 0))
        thumbs.append(thumb)
    cols = 3
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 440, rows * 470), "white")
    for i, thumb in enumerate(thumbs):
        sheet.paste(thumb, ((i % cols) * 440, (i // cols) * 470))
    sheet.save(OUT / "social_og_contact_sheet.jpg", quality=92)


def main() -> None:
    summary = []
    images = []
    for label, url in POSTS:
        print(f"fetch {label} {url}")
        try:
            raw = fetch(url)
            text = raw.decode("utf-8", "replace")
            (OUT / f"{label}.html").write_text(text, encoding="utf-8")
            title = re.search(r"<title[^>]*>(.*?)</title>", text, flags=re.S | re.I)
            urls = find_image_urls(text)
            print(f"  title={html.unescape(title.group(1)).strip() if title else ''}")
            print(f"  image_urls={len(urls)}")
            downloaded = []
            for idx, img_url in enumerate(urls[:12]):
                path = download_image(img_url, f"{label}_{idx:02d}")
                if path:
                    downloaded.append(str(path.relative_to(BASE)))
                    images.append((f"{label}_{idx:02d}", path))
                time.sleep(0.2)
            summary.append({"label": label, "url": url, "image_urls": urls, "downloaded": downloaded})
        except Exception as e:
            print(f"  fetch_fail {repr(e)}")
            summary.append({"label": label, "url": url, "error": repr(e)})
    (OUT / "social_fetch_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    make_contact(images)
    print(f"saved={OUT}")


if __name__ == "__main__":
    main()
