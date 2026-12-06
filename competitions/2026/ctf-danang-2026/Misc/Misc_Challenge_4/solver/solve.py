#!/usr/bin/env python3
# Solution for: Misc Challenge 4 (FAT32 Deleted File Recovery - workstation.img)
import argparse
import json
import os
import re
import ssl
import struct
import sys
import urllib.request
from pathlib import Path

def parse_args():
    parser = argparse.ArgumentParser(description="Solver for Misc Challenge 4 (FAT32 Deleted File Recovery)")
    parser.add_argument('--file', help='Path to workstation.img', default=None)
    parser.add_argument('--url', help='Optional remote URL adapter')
    parser.add_argument('--remote', metavar='HOST:PORT', help='Optional remote TCP adapter')
    return parser.parse_args()

def carve_deleted_fat32(data: bytes):
    """Parses FAT32 boot sector and carves any deleted entries from the root directory."""
    if len(data) < 512:
        return []

    try:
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

        carved = []
        for offset in range(root_offset, root_offset + cluster_size, 32):
            entry = data[offset : offset + 32]
            if not entry or entry[0] == 0x00:
                break
            if entry[11] == 0x0F:  # LFN entry
                continue

            if entry[0] == 0xE5:  # Deleted marker
                clus_high = struct.unpack_from('<H', entry, 20)[0]
                clus_low = struct.unpack_from('<H', entry, 26)[0]
                start_cluster = (clus_high << 16) | clus_low
                file_size = struct.unpack_from('<I', entry, 28)[0]

                if start_cluster >= 2 and file_size > 0:
                    target_offset = data_offset + (start_cluster - 2) * cluster_size
                    content = data[target_offset : target_offset + file_size]
                    carved.append(content)
        return carved
    except Exception as e:
        print(f"[-] FAT32 parsing error: {e}")
        return []

def solve(options):
    img_path = options.file
    base_dir = Path(__file__).resolve().parent.parent

    if not img_path:
        default_img = base_dir / 'challenge' / 'workstation.img'
        if default_img.exists():
            img_path = str(default_img)

    # If file still doesn't exist, try downloading from URL or metadata
    if not img_path or not Path(img_path).exists():
        base_url = options.url
        if not base_url:
            meta_path = base_dir / 'metadata.json'
            if meta_path.exists():
                try:
                    meta = json.loads(meta_path.read_text())
                    base_url = meta.get("instance") or meta.get("connection_info")
                except Exception:
                    pass
        if base_url:
            download_url = f"{base_url.rstrip('/')}/workstation.img"
            target_file = base_dir / 'challenge' / 'workstation.img'
            target_file.parent.mkdir(parents=True, exist_ok=True)
            print(f"[*] Downloading {download_url} -> {target_file}...")
            ctx = ssl.create_default_context()
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE
            req = urllib.request.Request(download_url)
            with urllib.request.urlopen(req, context=ctx) as resp, open(target_file, 'wb') as f:
                f.write(resp.read())
            img_path = str(target_file)

    if not img_path or not Path(img_path).exists():
        print("[-] Could not locate workstation.img.")
        sys.exit(1)

    print(f"[*] Analyzing image: {img_path}")
    raw_data = Path(img_path).read_bytes()

    # Attempt FAT32 carving
    carved_files = carve_deleted_fat32(raw_data)
    for content in carved_files:
        text = content.decode('utf-8', errors='replace')
        match = re.search(r'flag\{[0-9a-fA-F-]+\}', text)
        if match:
            flag = match.group(0)
            print(f"[+] Recovered Flag from carved deleted file: {flag}")
            return flag

    # Fallback to direct raw scan
    match = re.search(r'flag\{[0-9a-fA-F-]+\}', raw_data.decode('latin1'))
    if match:
        flag = match.group(0)
        print(f"[+] Recovered Flag via raw image scan: {flag}")
        return flag

    print("[-] Flag not found in image.")
    sys.exit(1)

if __name__ == '__main__':
    solve(parse_args())
