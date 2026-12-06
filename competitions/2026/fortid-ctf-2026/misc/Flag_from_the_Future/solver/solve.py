#!/usr/bin/env python3
"""Reproduce and verify FortID misc/Flag_from_the_Future from its Game of Life screenshot.

The discovery of the font, size, generation count, and stem is documented in
../script/analysis.md. Candidate suffixes come from the clue 'rewind button'.
No online lookup or submission is needed.
"""
import argparse
from itertools import product
from pathlib import Path
import numpy as np
from PIL import Image, ImageFont, ImageDraw
from scipy.ndimage import convolve

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_PNG = ROOT / 'challenge' / 'screenshot.png'
DEFAULT_FONT = Path.home() / 'Downloads/claude-scratch/flagfuture/dejavu-fonts-ttf-2.37/ttf/DejaVuSansMono-Bold.ttf'
STEM = 'FortID{R3al_L1f3_H45_N0_R3w1nd_B'
KERNEL = np.ones((3,3), dtype=np.uint8)
KERNEL[1,1] = 0


def extract_grid(path):
    image = np.asarray(Image.open(path).convert('L'))
    if image.shape != (288, 3062):
        raise ValueError(f'Unexpected screenshot dimensions: {image.shape}')
    return (image[3:288:8, 9:3062:8] >= 128).astype(np.uint8)


def simulate(flag, font):
    image = Image.new('L', (520, 116), 0)
    ImageDraw.Draw(image).text((48, 44), flag, font=font, fill=255, anchor='lt')
    state = (np.asarray(image) >= 128).astype(np.uint8)
    for _ in range(18):
        neighbours = convolve(state, KERNEL, mode='constant', cval=0)
        state = ((neighbours == 3) | ((neighbours == 2) & (state != 0))).astype(np.uint8)
    return state[32:68, 41:423]


def recover(screenshot, font):
    for options in product('uU', '7t', 't7', '0o', 'nN'):
        flag = STEM + ''.join(options) + '}'
        result = simulate(flag, font)
        if np.array_equal(result, screenshot):
            return flag, result
    raise RuntimeError('No candidate reproduces the original screenshot exactly')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--png', type=Path, default=DEFAULT_PNG)
    parser.add_argument('--font', type=Path, default=DEFAULT_FONT)
    args = parser.parse_args()
    if not args.font.is_file():
        parser.error('Missing DejaVu 2.37 font; pass --font /path/to/DejaVuSansMono-Bold.ttf')
    target = extract_grid(args.png)
    font = ImageFont.truetype(str(args.font), 16)
    flag, result = recover(target, font)
    mismatches = int(np.count_nonzero(target != result))
    print(f'Flag: {flag}')
    print(f'Grid: {target.shape[1]} x {target.shape[0]}, live cells: {int(target.sum())}')
    print(f'18 Life generations, mismatches: {mismatches}/{target.size}')
    print('LOCAL VERIFICATION PASSED' if mismatches == 0 else 'LOCAL VERIFICATION FAILED')

if __name__ == '__main__':
    main()
