#!/usr/bin/env python3
"""Reproduce The Apparatus, Rapport solution from the saved instance."""

from __future__ import annotations

import itertools
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INSTANCE = ROOT / "challenge" / "instance.txt"
LABELS = set("ABCDEFGHI")
WINNING_LINES = (
    "ABC", "DEF", "GHI",  # rows
    "ADG", "BEH", "CFI",  # columns
    "AEI", "CEG",          # diagonals
)
FLAG_RE = re.compile(r"POCTF\{[A-Za-z0-9_.-]+\}\Z")


def after_label(lines: list[str], label: str) -> str:
    index = lines.index(label)
    return lines[index + 1].strip()


def parse_board(lines: list[str]) -> tuple[set[str], set[str]]:
    section = lines[lines.index("The Board") + 1 : lines.index("Ciphertext")]
    tokens = " ".join(section).split()
    cells: dict[str, str] = {}
    for square, marker in zip(tokens[::2], tokens[1::2]):
        if square in LABELS and marker in {"X", "O", "·"}:
            cells[square] = marker
    if set(cells) != LABELS:
        raise ValueError(f"Could not parse all nine board squares: {cells}")
    return (
        {square for square, marker in cells.items() if marker == "X"},
        {square for square, marker in cells.items() if marker == "O"},
    )


def wins(board: dict[str, str], marker: str) -> bool:
    return any(all(board.get(square) == marker for square in line) for line in WINNING_LINES)


def legal_x_win_on_move_seven(sequence: str, x_squares: set[str], o_squares: set[str]) -> bool:
    if len(sequence) != 7 or set(sequence) != x_squares | o_squares:
        return False
    board: dict[str, str] = {}
    for index, square in enumerate(sequence):
        marker = "X" if index % 2 == 0 else "O"
        if square in board or (square not in x_squares if marker == "X" else square not in o_squares):
            return False
        board[square] = marker
        if wins(board, "X") or wins(board, "O"):
            return index == 6 and marker == "X" and wins(board, "X") and not wins(board, "O")
    return False


def decrypt(ciphertext: str, key: str) -> str:
    """Subtract A=0..I=8 shifts in the printable ASCII ring [32, 127)."""
    return "".join(
        chr((ord(char) - 32 - (ord(key[index % len(key)]) - ord("A"))) % 95 + 32)
        for index, char in enumerate(ciphertext)
    )


def solve() -> tuple[str, str, str, str]:
    lines = INSTANCE.read_text(encoding="utf-8").splitlines()
    primary = after_label(lines, "Primary message")
    secondary = after_label(lines, "Secondary message")
    x_squares, o_squares = parse_board(lines)
    solutions = []

    for x_order in itertools.permutations(sorted(x_squares)):
        for o_order in itertools.permutations(sorted(o_squares)):
            sequence = "".join(
                square
                for pair in zip(x_order, o_order)
                for square in pair
            ) + x_order[-1]
            # zip() above pairs three X/O moves; the final X is the seventh move.
            if not legal_x_win_on_move_seven(sequence, x_squares, o_squares):
                continue
            plain_primary = decrypt(primary, sequence)
            plain_secondary = decrypt(secondary, sequence)
            if FLAG_RE.fullmatch(plain_primary):
                solutions.append((sequence, plain_primary, plain_secondary, sequence))

    if len(solutions) != 1:
        raise RuntimeError(f"Expected one matching flag; found {len(solutions)}")
    sequence, flag, plain_secondary, _key = solutions[0]
    return sequence, flag, decrypt(primary, sequence), plain_secondary


if __name__ == "__main__":
    sequence, flag, primary, secondary = solve()
    print(f"Move order / key: {sequence}")
    print(f"Primary: {primary}")
    print(f"Secondary: {secondary}")
    print(f"Flag: {flag}")
