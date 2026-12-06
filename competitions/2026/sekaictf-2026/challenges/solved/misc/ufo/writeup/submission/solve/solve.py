#!/usr/bin/env python3
from __future__ import annotations

N = 21

ARRAYS = [
    [118, 210, 104, 186, 26, 106, 72, 223, 100, 211, 224, 18, 33, 45, 219, 16, 53, 83, 49, 41, 165, 231, 4, 33, 155, 214, 247, 253, 1, 47, 248, 56, 239, 57, 46, 229, 246, 153, 230, 118, 190, 219, 78, 243, 133, 249, 224, 106, 106, 63, 204, 75, 106, 22, 100, 40],
    [16, 224, 137, 160, 57, 77, 181, 214, 172, 134, 102, 46, 187, 215, 208, 141, 193, 133, 133, 205, 7, 105, 141, 96, 207, 77, 242, 195, 156, 184, 228, 96, 10, 123, 11, 246, 147, 150, 120, 160, 184, 59, 120, 141, 216, 45, 192, 83, 216, 186, 250, 243, 55, 7, 168, 6],
    [83, 218, 104, 143, 137, 155, 45, 196, 201, 119, 110, 200, 66, 213, 50, 45, 220, 55, 72, 89, 30, 250, 150, 158, 183, 104, 240, 156, 71, 86, 195, 113, 156, 127, 50, 241, 196, 37, 39, 6, 125, 89, 213, 187, 38, 249, 48, 120, 52, 63, 229, 183, 155, 28, 126, 123],
    [204, 215, 0, 44, 85, 0, 45, 59, 245, 88, 238, 159, 162, 22, 23, 227, 154, 196, 111, 42, 209, 201, 153, 55, 204, 194, 147, 171, 174, 145, 194, 202, 178, 1, 237, 211, 47, 105, 15, 222, 252, 57, 237, 119, 16, 204, 247, 64, 37, 67, 49, 222, 160, 247, 171, 3],
    [37, 106, 34, 213, 37, 70, 91, 150, 61, 85, 183, 79, 88, 191, 30, 218, 169, 124, 231, 124, 106, 108, 163, 55, 213, 83, 164, 22, 88, 120, 121, 206, 185, 79, 51, 215, 214, 236, 99, 165, 8, 94, 118, 87, 189, 130, 236, 45, 208, 216, 217, 33, 232, 155, 33, 48],
]


def u32(x: int) -> int:
    return x & 0xFFFFFFFF


def mask_byte(layer: int, idx: int) -> int:
    i20 = u32(u32((layer + 1) * 461845907) ^ 1831565813 ^ u32((idx + 17) * -2048144789))
    i21 = u32(u32(i20 ^ (i20 >> 16)) * 2146121005)
    i22 = u32(u32(i21 ^ (i21 >> 15)) * -2073254261)
    return ((i22 ^ (i22 >> 16)) >> 24) & 0xFF


def decode_layer(layer: int) -> list[list[int]]:
    grid = [[0 for _ in range(N)] for _ in range(N)]
    for idx, value in enumerate(ARRAYS[layer]):
        bits = value ^ mask_byte(layer, idx)
        while bits:
            bit = (bits & -bits).bit_length() - 1
            pos = idx * 8 + bit
            if pos < N * N:
                grid[pos // N][pos % N] = 1
            bits &= bits - 1
    return grid


def function_modules() -> set[tuple[int, int]]:
    f: set[tuple[int, int]] = set()

    def mark_finder(x0: int, y0: int) -> None:
        for y in range(y0 - 1, y0 + 8):
            for x in range(x0 - 1, x0 + 8):
                if 0 <= x < N and 0 <= y < N:
                    f.add((x, y))

    mark_finder(0, 0)
    mark_finder(N - 7, 0)
    mark_finder(0, N - 7)
    for i in range(8, N - 8):
        f.add((i, 6))
        f.add((6, i))
    f.add((8, 13))
    for i in range(9):
        if i != 6:
            f.add((8, i))
            f.add((i, 8))
    for i in range(8):
        f.add((N - 1 - i, 8))
        f.add((8, N - 1 - i))
    return f


def qr_mask_5(y: int, x: int) -> bool:
    return ((y * x) % 2 + (y * x) % 3) == 0


def extract_codewords(grid: list[list[int]]) -> list[int]:
    function = function_modules()
    bits: list[int] = []
    upward = True
    x = N - 1
    while x > 0:
        if x == 6:
            x -= 1
        rows = range(N - 1, -1, -1) if upward else range(N)
        for y in rows:
            for xx in (x, x - 1):
                if (xx, y) in function:
                    continue
                bit = grid[y][xx]
                if qr_mask_5(y, xx):
                    bit ^= 1
                bits.append(bit)
        upward = not upward
        x -= 2
    return [sum(bits[i + j] << (7 - j) for j in range(8)) for i in range(0, len(bits), 8)]


def gf_tables() -> tuple[list[int], list[int]]:
    exp = [0] * 512
    log = [0] * 256
    x = 1
    for i in range(255):
        exp[i] = x
        log[x] = i
        x <<= 1
        if x & 0x100:
            x ^= 0x11D
    for i in range(255, 512):
        exp[i] = exp[i - 255]
    return exp, log


GF_EXP, GF_LOG = gf_tables()


def gf_mul(a: int, b: int) -> int:
    if a == 0 or b == 0:
        return 0
    return GF_EXP[GF_LOG[a] + GF_LOG[b]]


def poly_mul(a: list[int], b: list[int]) -> list[int]:
    out = [0] * (len(a) + len(b) - 1)
    for i, av in enumerate(a):
        for j, bv in enumerate(b):
            out[i + j] ^= gf_mul(av, bv)
    return out


def rs_ecc(data: list[int], nsym: int) -> list[int]:
    gen = [1]
    for i in range(nsym):
        gen = poly_mul(gen, [1, GF_EXP[i]])
    msg = data + [0] * nsym
    for i in range(len(data)):
        coef = msg[i]
        if coef:
            for j, gj in enumerate(gen):
                msg[i + j] ^= gf_mul(gj, coef)
    return msg[-nsym:]


def decode_qr_byte_payload(data: list[int]) -> str:
    bits = "".join(f"{b:08b}" for b in data)
    mode = int(bits[:4], 2)
    length = int(bits[4:12], 2)
    assert mode == 4
    payload = bytes(int(bits[12 + 8 * i:20 + 8 * i], 2) for i in range(length))
    return payload.decode()


def main() -> None:
    layers = [decode_layer(i) for i in range(5)]
    grid = [[0 for _ in range(N)] for _ in range(N)]
    for layer in layers:
        for y in range(N):
            for x in range(N):
                grid[y][x] |= layer[y][x]
    codewords = extract_codewords(grid)
    data, ecc = codewords[:19], codewords[19:]
    assert rs_ecc(data, 7) == ecc
    print(f"SEKAI{{{decode_qr_byte_payload(data)}}}")


if __name__ == "__main__":
    main()
