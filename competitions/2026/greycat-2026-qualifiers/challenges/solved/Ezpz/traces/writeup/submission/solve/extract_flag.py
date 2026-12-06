#!/usr/bin/env python3
import base64
import re
import subprocess
import sys
import urllib.request
from pathlib import Path


TRACE_URL = (
    "https://traces.com/s/jn7c59d3c3e847cwmdctga3z5d87h8mn/full"
    "?type=user_message&type=agent_text&type=agent_thinking&type=tool_call"
)


def fetch_trace() -> str:
    req = urllib.request.Request(TRACE_URL, headers={"User-Agent": "ctf-trace-solver"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8", errors="replace")


def extract_images(html: str, out_dir: Path) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    images = re.findall(
        r'\\"image_url\\": \\"data:image/(jpeg|png);base64,([A-Za-z0-9+/=]+)\\"',
        html,
    )
    paths = []
    for idx, (kind, b64) in enumerate(images, 1):
        ext = "jpg" if kind == "jpeg" else kind
        path = out_dir / f"trace_screenshot_{idx}.{ext}"
        path.write_bytes(base64.b64decode(b64))
        paths.append(path)
    return paths


def ocr(path: Path) -> str:
    proc = subprocess.run(
        ["tesseract", str(path), "stdout", "--psm", "6"],
        check=True,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    )
    return proc.stdout


def main() -> int:
    solve_dir = Path(__file__).resolve().parent
    html = fetch_trace()
    (solve_dir / "trace_full.html").write_text(html, encoding="utf-8")
    images = extract_images(html, solve_dir)
    if not images:
        print("no embedded screenshots found", file=sys.stderr)
        return 1

    for path in images:
        text = ocr(path)
        match = re.search(r"grey\{[^}\s]+}", text)
        if match:
            print(match.group(0))
            return 0

    print("no flag found in OCR output", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
