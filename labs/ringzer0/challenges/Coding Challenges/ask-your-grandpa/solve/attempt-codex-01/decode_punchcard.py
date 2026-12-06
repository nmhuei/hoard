#!/usr/bin/env python3
from __future__ import annotations

import json
import math
from pathlib import Path

import cv2
import numpy as np


ROOT = Path(__file__).resolve().parents[2]
ATTEMPT = ROOT / "solve" / "attempt-codex-01"
IMG = ATTEMPT / "extracted" / "2033bb1b194adace86f99c7bb7d72e81.jpg"


def components(img: np.ndarray):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # Punched holes are the darkest large vertical rectangles. Printed digits/grid
    # are lighter or much thinner, so a strict threshold plus morphology isolates them.
    mask = (gray < 65).astype(np.uint8) * 255
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (9, 15))
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
    n, labels, stats, cent = cv2.connectedComponentsWithStats(mask, 8)
    out = []
    for i in range(1, n):
        x, y, w, h, area = stats[i]
        if area < 150 or h < 18 or w < 8:
            continue
        # Exclude page/card borders and long printed lines.
        if w > 80 or h > 180:
            continue
        cx, cy = cent[i]
        out.append({"x": int(x), "y": int(y), "w": int(w), "h": int(h), "area": int(area), "cx": float(cx), "cy": float(cy)})
    return out


def group_rows(comps):
    ys = sorted(c["cy"] for c in comps)
    groups: list[list[float]] = []
    for y in ys:
        if not groups or abs(np.mean(groups[-1]) - y) > 55:
            groups.append([y])
        else:
            groups[-1].append(y)
    centers = [float(np.mean(g)) for g in groups]
    return centers


def hollerith_to_char(rows: set[str]) -> str:
    # IBM 026/029 style: digits punch one numeric row. Letters use zone
    # 12/11/0 plus 1-9. This challenge only needs the common alnum table.
    if not rows:
        return " "
    if len(rows) == 1:
        r = next(iter(rows))
        if r in "0123456789":
            return r
    letters = {}
    for i, ch in enumerate("ABCDEFGHI", 1):
        letters[frozenset({"12", str(i)})] = ch
    for i, ch in enumerate("JKLMNOPQR", 1):
        letters[frozenset({"11", str(i)})] = ch
    for i, ch in enumerate("STUVWXYZ", 2):
        letters[frozenset({"0", str(i)})] = ch
    letters[frozenset({"0", "1"})] = "/"  # conventional 0-1 is slash on many cards
    punct = {
        frozenset({"12"}): "&",
        frozenset({"11"}): "-",
        frozenset({"0"}): "0",
        # Common IBM 029 / EBCDIC graphics.
        frozenset({"8", "2"}): ":",
        frozenset({"8", "3"}): "#",
        frozenset({"8", "4"}): "@",
        frozenset({"8", "5"}): "'",
        frozenset({"8", "6"}): "=",
        frozenset({"8", "7"}): '"',
        frozenset({"12", "8", "3"}): ".",
        frozenset({"12", "8", "4"}): "<",
        frozenset({"12", "8", "5"}): "(",
        frozenset({"12", "8", "6"}): "+",
        frozenset({"11", "8", "2"}): "!",
        frozenset({"11", "8", "3"}): "$",
        frozenset({"11", "8", "4"}): "*",
        frozenset({"11", "8", "5"}): ")",
        frozenset({"11", "8", "6"}): ";",
        frozenset({"0", "8", "3"}): ",",
        frozenset({"0", "8", "4"}): "%",
        frozenset({"0", "8", "5"}): "_",
        frozenset({"0", "8", "6"}): ">",
        frozenset({"0", "8", "7"}): "?",
    }
    key = frozenset(rows)
    if key in letters:
        return letters[key]
    if key in punct:
        return punct[key]
    return "{" + ",".join(sorted(rows, key=lambda r: ["12", "11", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9"].index(r))) + "}"


def main():
    img = cv2.imread(str(IMG))
    if img is None:
        raise SystemExit(f"missing image: {IMG}")
    comps = components(img)
    row_centers = group_rows(comps)
    # The scan's punched rows, top to bottom. Row 8 is partly obscured by the
    # printed university label but the dark hole centers are still detected.
    labels = ["12", "11", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
    if len(row_centers) != 12:
        print("WARN row centers", len(row_centers), row_centers)
    rows = dict(zip(labels, row_centers))

    # Use the known 80 card columns. Estimate from dark components and card edge:
    # columns are equally spaced between the printed 1 and 80 positions.
    x_min = 153.5
    pitch = 52.0
    decoded = []
    raw = {}
    for col in range(1, 81):
        x = x_min + (col - 1) * pitch
        hits = set()
        for c in comps:
            if abs(c["cx"] - x) <= 18:
                nearest = min(rows, key=lambda r: abs(rows[r] - c["cy"]))
                if abs(rows[nearest] - c["cy"]) <= 45:
                    hits.add(nearest)
        raw[col] = sorted(hits, key=lambda r: labels.index(r))
        decoded.append(hollerith_to_char(hits))

    text = "".join(decoded).rstrip()
    print(text)
    print(json.dumps({"row_centers": rows, "columns": raw}, indent=2))


if __name__ == "__main__":
    main()
