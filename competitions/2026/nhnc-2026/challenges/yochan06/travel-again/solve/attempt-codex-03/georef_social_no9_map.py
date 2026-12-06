#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path

import numpy as np


BASE = Path(__file__).resolve().parent
OUT = BASE / "gourmetride_social_posts" / "social_no9_georef_results.json"

# Approximate pixel controls read from facebook_shinsatsunai_no9_grid.jpg.
# Coordinates come from Mapion/official address pages saved earlier:
# - 164/165 are East 5 Line parcel numbers adjacent to the visible farm labels.
# - 155 is the Tenkatsu/Tokachi Recycle label visible near the lower-left crop edge.
#
# Pixel uncertainty is the main error source, so this script runs several plausible
# red-circle centers and control-point variants instead of pretending false precision.
CONTROL_SETS = [
    {
        "name": "pin_centers_v1",
        "points": [
            {"label": "nakajima_seisan_164_1", "px": 173, "py": 331, "lat": 42.70111312, "lon": 143.10223538},
            {"label": "nakajima_agri_center_165_1", "px": 256, "py": 388, "lat": 42.69884397, "lon": 143.10318820},
            {"label": "tokachi_recycle_155", "px": 101, "py": 422, "lat": 42.70584609, "lon": 143.10824287},
        ],
    },
    {
        "name": "pin_centers_v2",
        "points": [
            {"label": "nakajima_seisan_164_1", "px": 174, "py": 333, "lat": 42.70111312, "lon": 143.10223538},
            {"label": "nakajima_agri_center_165_1", "px": 258, "py": 388, "lat": 42.69884397, "lon": 143.10318820},
            {"label": "tokachi_recycle_155", "px": 100, "py": 424, "lat": 42.70584609, "lon": 143.10824287},
        ],
    },
    {
        "name": "label_anchor_v1",
        "points": [
            {"label": "nakajima_seisan_164_1", "px": 171, "py": 329, "lat": 42.70111312, "lon": 143.10223538},
            {"label": "nakajima_agri_center_165_1", "px": 254, "py": 386, "lat": 42.69884397, "lon": 143.10318820},
            {"label": "tokachi_recycle_155", "px": 99, "py": 421, "lat": 42.70584609, "lon": 143.10824287},
        ],
    },
]

RED_CENTERS = [
    {"name": "circle_center_visual", "px": 207, "py": 211},
    {"name": "circle_center_south", "px": 207, "py": 218},
    {"name": "circle_center_west", "px": 201, "py": 213},
    {"name": "circle_center_east", "px": 213, "py": 213},
    {"name": "circle_lower_crosshair", "px": 205, "py": 223},
]


def affine(points: list[dict]) -> tuple[np.ndarray, np.ndarray]:
    a = []
    lat = []
    lon = []
    for p in points:
        a.append([1.0, p["px"], p["py"]])
        lat.append(p["lat"])
        lon.append(p["lon"])
    A = np.array(a)
    lat_coef = np.linalg.solve(A, np.array(lat))
    lon_coef = np.linalg.solve(A, np.array(lon))
    return lat_coef, lon_coef


def project(coef: np.ndarray, px: float, py: float) -> float:
    return float(coef @ np.array([1.0, px, py]))


def trunc4(v: float) -> str:
    # Coordinates here are positive; truncation is simple decimal chop.
    s = f"{v:.9f}"
    a, b = s.split(".")
    return f"{a}.{b[:4]}"


def main() -> None:
    results = []
    for cs in CONTROL_SETS:
        lat_c, lon_c = affine(cs["points"])
        for rc in RED_CENTERS:
            lat = project(lat_c, rc["px"], rc["py"])
            lon = project(lon_c, rc["px"], rc["py"])
            results.append(
                {
                    "control_set": cs["name"],
                    "red_center": rc["name"],
                    "px": rc["px"],
                    "py": rc["py"],
                    "lat": lat,
                    "lon": lon,
                    "truncated": f"NHNC{{{trunc4(lat)},{trunc4(lon)}}}",
                }
            )

    OUT.write_text(json.dumps({"controls": CONTROL_SETS, "results": results}, ensure_ascii=False, indent=2), encoding="utf-8")
    print("red circle georef candidates:")
    for r in results:
        print(
            f"{r['control_set']:16s} {r['red_center']:22s} "
            f"{r['lat']:.8f},{r['lon']:.8f} {r['truncated']}"
        )
    print(f"saved={OUT}")


if __name__ == "__main__":
    main()
