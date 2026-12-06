#!/usr/bin/env python3
from __future__ import annotations

from html.parser import HTMLParser
import urllib.request


class TextParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.parts: list[str] = []

    def handle_data(self, data: str) -> None:
        data = " ".join(data.split())
        if data:
            self.parts.append(data)


def main() -> int:
    req = urllib.request.Request("https://ringzer0ctf.com/spawn2pwn", headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        html = resp.read().decode("utf-8", "replace")
    parser = TextParser()
    parser.feed(html)
    lines = parser.parts
    for i, line in enumerate(lines):
        low = line.lower()
        if any(key in low for key in ["spawn2pwn", "pip", "install", "token", "api", "wireguard", "spawn ", "tracks", "status"]):
            print(f"{i:04d}: {line}")
            for extra in lines[i + 1 : i + 4]:
                print(f"      {extra}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
