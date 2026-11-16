#!/usr/bin/env python3
"""Recover the 16-character token from the team's Excavation save file."""

import argparse
from pathlib import Path

XOR_KEY = bytes.fromhex("12 3e 67 57 8c fd 4c c4")
ITEM_NAMES = (
    b"Marrow-quill pen",
    b"2-star runic band",
    b"Yew-stem staff",
    b"Blackbone flute",
    b"Paper prophet-doll",
    b"Silver-thread bandage",
    b"Talcum-stained token",
    b"Doubling mirror",
    b"Xylophone plate",
    b"Cracked s\xc3\xa9ance disc",
    b"Foxglove satchel",
    b"4-quadrant ephemeris",
    b"Ivory dial-plate",
)


def recover(save_path: Path) -> str:
    encrypted = save_path.read_bytes()
    plaintext = bytes(byte ^ XOR_KEY[i % len(XOR_KEY)] for i, byte in enumerate(encrypted))

    # Each occurrence in the decoded stream is one inventory entry. Sorting by
    # byte offset preserves the order required by the journal clue.
    entries = sorted(
        (offset, name)
        for name in ITEM_NAMES
        for offset in _all_offsets(plaintext, name)
    )
    if len(entries) != 16:
        raise ValueError(f"Expected 16 inventory entries; recovered {len(entries)}")
    if b"First things first" not in plaintext:
        raise ValueError("Expected journal ordering clue was not found")
    token = "".join(name[:1].decode("ascii") for _, name in entries)
    if len(token) != 16:
        raise AssertionError("Recovered token has an unexpected length")
    return token


def _all_offsets(data: bytes, needle: bytes) -> list[int]:
    offsets = []
    start = 0
    while True:
        offset = data.find(needle, start)
        if offset < 0:
            return offsets
        offsets.append(offset)
        start = offset + 1


def main() -> None:
    default_save = Path(__file__).resolve().parents[1] / "challenge" / "artifacts" / "save.bin"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("save", nargs="?", type=Path, default=default_save)
    args = parser.parse_args()
    print(recover(args.save))


if __name__ == "__main__":
    main()
