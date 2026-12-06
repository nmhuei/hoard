import os
import re
import zipfile
import zlib


def find_archive():
    candidates = []
    env_dir = os.environ.get("CTF_CHALLENGE_DIR")
    if env_dir:
        candidates.append(os.path.join(env_dir, "lost.zip"))
        candidates.append(os.path.join(env_dir, "challenge", "lost.zip"))
    candidates.append(os.path.join(os.getcwd(), "lost.zip"))
    candidates.append(os.path.join(os.getcwd(), "challenge", "lost.zip"))
    candidates.append("/home/light/Downloads/bqa-trash/web-verify/ws-w26-prm/reverse/Lost/challenge/lost.zip")
    for path in candidates:
        if os.path.isfile(path):
            return path
    raise FileNotFoundError("lost.zip not found")


def invert_crc32(target_crc: int, length: int) -> bytes:
    if length == 0:
        return b""
    num_bits = length * 8
    zero_buf = b"\x00" * length
    base = zlib.crc32(zero_buf) & 0xFFFFFFFF
    diff = (target_crc & 0xFFFFFFFF) ^ base

    cols = []
    for byte_idx in range(length):
        for bit_idx in range(8):
            buf = bytearray(length)
            buf[byte_idx] = 1 << bit_idx
            cols.append((zlib.crc32(bytes(buf)) & 0xFFFFFFFF) ^ base)

    rows = []
    for r in range(32):
        row_mask = 0
        for c in range(num_bits):
            if (cols[c] >> r) & 1:
                row_mask |= 1 << c
        rhs = (diff >> r) & 1
        rows.append([row_mask, rhs])

    pivots = {}
    r_idx = 0
    for c in range(num_bits):
        piv = -1
        for i in range(r_idx, 32):
            if (rows[i][0] >> c) & 1:
                piv = i
                break
        if piv == -1:
            continue
        rows[r_idx], rows[piv] = rows[piv], rows[r_idx]
        for i in range(32):
            if i != r_idx and ((rows[i][0] >> c) & 1):
                rows[i][0] ^= rows[r_idx][0]
                rows[i][1] ^= rows[r_idx][1]
        pivots[c] = r_idx
        r_idx += 1

    x = 0
    for c, r in pivots.items():
        if rows[r][1]:
            x |= 1 << c

    out = bytes((x >> (8 * i)) & 0xFF for i in range(length))
    if (zlib.crc32(out) & 0xFFFFFFFF) != (target_crc & 0xFFFFFFFF):
        raise ValueError("CRC32 inversion mismatch")
    return out


def entry_sort_key(name: str):
    match = re.search(r"(\d+)$", name)
    if match:
        return (0, int(match.group(1)), name)
    return (1, 0, name)


def main():
    archive_path = find_archive()
    chunks = []
    with zipfile.ZipFile(archive_path, "r") as zf:
        infos = sorted(zf.infolist(), key=lambda info: entry_sort_key(info.filename))
        for info in infos:
            chunks.append(invert_crc32(info.CRC, info.file_size))
    data = b"".join(chunks).decode("utf-8", errors="replace").strip()
    print(data)


if __name__ == "__main__":
    main()
