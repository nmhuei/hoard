#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path

from PIL import Image


BASE = Path(__file__).resolve().parent
OUT = BASE / "official_map_crops"
OUT.mkdir(exist_ok=True)

FRONT = BASE / "map_render" / "viewpoint_map_front_pdf-1.jpg"
INSIDE = BASE / "map_render" / "viewpoint_map_inside_pdf-1.jpg"


def crop(src: Path, name: str, box: tuple[int, int, int, int]) -> None:
    img = Image.open(src).convert("RGB")
    img.crop(box).save(OUT / f"{name}.jpg", quality=94)


def main() -> None:
    # Coordinates are on the rendered 2048x? official map image, not the challenge handout.
    # They isolate the official source panels/pins used to identify named view spot numbers.
    crop(FRONT, "front_header_spot16_panorama", (1120, 0, 2645, 345))
    crop(FRONT, "front_map_cluster_14_16", (1325, 760, 1920, 1070))
    crop(FRONT, "front_map_cluster_17_20", (950, 960, 1555, 1285))
    crop(FRONT, "front_map_cluster_19_22", (910, 1350, 2205, 1715))
    crop(FRONT, "front_map_east_8_13", (1600, 440, 2205, 865))
    crop(FRONT, "front_map_east_21_22", (1790, 1300, 2445, 1605))
    crop(INSIDE, "inside_spot16_photo", (700, 580, 1295, 875))
    crop(INSIDE, "inside_spot15_22_photos", (1900, 1050, 2645, 1650))
    print(f"saved crops in {OUT}")


if __name__ == "__main__":
    main()
