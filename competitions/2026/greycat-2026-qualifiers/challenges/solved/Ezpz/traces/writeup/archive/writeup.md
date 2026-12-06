---
title: "Codex Computer Use - misc"
date: "2026-05-30"
---

# Codex Computer Use · misc · 100 pts

**Flag:** `grey{be_careful_when_sh4ring_agent_traces!1!}`

## Challenge
The challenge provided a shared Traces session:

`https://traces.com/s/jn7c59d3c3e847cwmdctga3z5d87h8mn`

The session was a Codex / GPT-5.5 Computer Use trace for opening the GreyCTF 2026 registration page in Chrome.

## Recon
The visible Full Trace view showed the normal text messages, a command read of the Computer Use skill file, and Computer Use calls. Searching the HTML for a plaintext `grey{...}` flag did not find anything.

The important detail was that the tool results for Computer Use included screenshots as embedded `data:image/...;base64,...` payloads. The first `get_app_state` screenshot showed a local image file already open in Chrome. In that screenshot, the challenge metadata itself contained a Flag section.

## Key insight
Agent traces can expose more than the visible chat transcript. For UI automation, the trace may include screenshots, accessibility trees, URLs, local file paths, and other tool outputs. Here the flag was not in the assistant's message text; it was leaked through an embedded screenshot captured by the Computer Use tool.

## Extraction
The solve script fetches the public trace page, extracts embedded screenshot payloads from the Next.js/React stream, writes them locally, OCRs each image with `tesseract`, and returns the first `grey{...}` token.

```python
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
```

Running it prints:

```text
grey{be_careful_when_sh4ring_agent_traces!1!}
```

## Flag & lesson
`grey{be_careful_when_sh4ring_agent_traces!1!}`

The reusable takeaway is to treat shared agent traces as full artifacts, not just chat logs. Check embedded tool outputs, screenshots, accessibility state, and serialized page data for hidden or leaked information.
