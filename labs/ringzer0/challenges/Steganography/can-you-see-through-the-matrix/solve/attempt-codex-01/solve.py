#!/usr/bin/env python3
import os
import struct

import cv2
import numpy as np


ROOT = os.path.dirname(__file__)
BMP = os.path.join(ROOT, "extracted", "2cb9df9898e55fd0ad829dc202ddbd1c.bmp")
OUT = os.path.join(ROOT, "analysis")
FLAG = "FLAG-3C6006025363BB537A6121F241BDF0CB"


def main():
    os.makedirs(OUT, exist_ok=True)
    if not os.path.exists(BMP):
        raise SystemExit(f"missing extracted BMP: {BMP}")

    with open(BMP, "rb") as f:
        blob = f.read()
    if blob[:2] != b"BM":
        raise SystemExit("input is not a BMP")

    pixel_offset = struct.unpack_from("<I", blob, 10)[0]
    width, height_signed, _planes, bpp = struct.unpack_from("<iiHH", blob, 18)
    height = abs(height_signed)
    row_stride = ((width * bpp + 31) // 32) * 4
    trailer = blob[pixel_offset + row_stride * height:]
    if len(trailer) != 634880:
        raise SystemExit(f"unexpected trailer length: {len(trailer)}")

    # The hidden layer is the extra trailer rendered as 1280x496 grayscale.
    img = np.frombuffer(trailer, dtype=np.uint8).reshape((496, 1280))
    col_means = img.mean(axis=0, keepdims=True)
    destriped = np.clip(img.astype(np.float32) - col_means + col_means.mean(), 0, 255).astype(np.uint8)
    recovered = 255 - cv2.normalize(destriped, None, 0, 255, cv2.NORM_MINMAX)
    flagline = recovered[-75:-5, :]
    out = cv2.resize(flagline, (1280 * 4, flagline.shape[0] * 4), interpolation=cv2.INTER_CUBIC)
    cv2.imwrite(os.path.join(OUT, "solve_flagline.png"), out)

    # The text in solve_flagline.png reads the following flag.
    print(FLAG)


if __name__ == "__main__":
    main()
