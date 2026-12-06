#!/usr/bin/env python3
"""
Test script for FAT32 deleted file carving on Misc Challenge 4 (workstation.img).
"""
import re
import struct
from pathlib import Path

def carve_deleted_file(img_path: Path):
    data = img_path.read_bytes()

    # Parse FAT32 boot sector
    bytes_per_sec = struct.unpack_from('<H', data, 11)[0]
    sec_per_clus = data[13]
    rsvd_sec_cnt = struct.unpack_from('<H', data, 14)[0]
    num_fats = data[16]
    fat_sz32 = struct.unpack_from('<I', data, 36)[0]
    root_clus = struct.unpack_from('<I', data, 44)[0]

    cluster_size = bytes_per_sec * sec_per_clus
    first_data_sector = rsvd_sec_cnt + (num_fats * fat_sz32)
    data_offset = first_data_sector * bytes_per_sec
    root_offset = data_offset + (root_clus - 2) * cluster_size

    found_files = []

    # Iterate 32-byte directory entries in the root cluster
    for offset in range(root_offset, root_offset + cluster_size, 32):
        entry = data[offset : offset + 32]
        if not entry or entry[0] == 0x00:
            break
        if entry[11] == 0x0F:  # Long File Name (LFN)
            continue

        first_byte = entry[0]
        is_deleted = (first_byte == 0xE5)

        clus_high = struct.unpack_from('<H', entry, 20)[0]
        clus_low = struct.unpack_from('<H', entry, 26)[0]
        start_cluster = (clus_high << 16) | clus_low
        file_size = struct.unpack_from('<I', entry, 28)[0]

        raw_name = entry[1:11].decode('latin1', errors='replace')
        name = ('_' if is_deleted else chr(first_byte)) + raw_name

        if is_deleted and start_cluster >= 2 and file_size > 0:
            target_offset = data_offset + (start_cluster - 2) * cluster_size
            file_content = data[target_offset : target_offset + file_size]
            found_files.append({
                'name': name.strip(),
                'cluster': start_cluster,
                'size': file_size,
                'offset': target_offset,
                'content': file_content
            })

    return found_files

def main():
    img_path = Path(__file__).resolve().parent.parent / 'challenge' / 'workstation.img'
    if not img_path.exists():
        raise FileNotFoundError(f"workstation.img not found at {img_path}")

    files = carve_deleted_file(img_path)
    print(f"[*] Found {len(files)} deleted file(s) in FAT32 root directory:")
    flag = None
    for f in files:
        print(f"  - Name: {f['name']} | Cluster: {f['cluster']} | Size: {f['size']} bytes | Offset: 0x{f['offset']:x}")
        text = f['content'].decode('utf-8', errors='replace')
        match = re.search(r'flag\{[0-9a-fA-F-]+\}', text)
        if match:
            flag = match.group(0)
            print(f"[+] Recovered flag from {f['name']}: {flag}")

    assert flag == "flag{9cff9d9b-60b4-4604-b4b1-0a4dbcb759e9}"
    print("[+] Local verification PASSED!")

if __name__ == '__main__':
    main()
