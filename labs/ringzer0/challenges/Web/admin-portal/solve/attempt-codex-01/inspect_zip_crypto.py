#!/usr/bin/env python3
import os
import subprocess
import zipfile

zip_path = "/work/solve/attempt-codex-01/garigouster_l104/RZTOC-l104.zip"

print("exists", os.path.exists(zip_path), "size", os.path.getsize(zip_path))
with zipfile.ZipFile(zip_path) as zf:
    for info in zf.infolist():
        print("member", info.filename)
        print("  compress_type", info.compress_type)
        print("  flag_bits", hex(info.flag_bits))
        print("  file_size", info.file_size, "compress_size", info.compress_size)
        print("  CRC", hex(info.CRC))

for cmd in [
    ["zipinfo", "-v", zip_path],
    ["7z", "l", "-slt", zip_path],
    ["zip2john", zip_path],
]:
    print("\n==", " ".join(cmd))
    try:
        p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=20)
        out = p.stdout
        print("return", p.returncode)
        print(out[:6000])
    except FileNotFoundError:
        print("missing tool")
    except subprocess.TimeoutExpired:
        print("timeout")
