#!/usr/bin/env python3
"""
File-et Mignon — BoroCTF 2026 — Forensics
Extracts the flag from a GNU sparse tar whose member claims a 10 TB logical size.

Usage:
    python3 extract_flag.py [path/to/inner.tar]

Defaults to looking for inner.tar in the same directory as this script,
or falls back to the compressed original filet_mignon_challenge.tar.gz.
"""

import sys
import tarfile

def extract_flag(tar_path: str) -> str:
    flag_parts = []
    with tarfile.open(tar_path, "r:") as tf:
        for member in tf.getmembers():
            if member.issparse():
                f = tf.extractfile(member)
                # member.sparse is a list of (logical_offset, size) tuples
                for (offset, size) in member.sparse:
                    f.seek(offset)
                    chunk = f.read(size)
                    flag_parts.append(chunk.decode("ascii", errors="replace"))
    return "".join(flag_parts)


if __name__ == "__main__":
    import gzip, io, os, tempfile

    if len(sys.argv) > 1:
        tar_path = sys.argv[1]
    else:
        # Try inner.tar next to this script first
        script_dir = os.path.dirname(os.path.abspath(__file__))
        inner = os.path.join(script_dir, "inner.tar")
        gz = os.path.join(script_dir, "filet_mignon_challenge.tar.gz")
        if os.path.exists(inner):
            tar_path = inner
        elif os.path.exists(gz):
            # Decompress on-the-fly into a temp file
            with gzip.open(gz, "rb") as gf:
                data = gf.read()
            tmp = tempfile.NamedTemporaryFile(suffix=".tar", delete=False)
            tmp.write(data)
            tmp.flush()
            tar_path = tmp.name
        else:
            print("Usage: python3 extract_flag.py <inner.tar or filet_mignon_challenge.tar.gz>")
            sys.exit(1)

    flag = extract_flag(tar_path)
    print(flag)
    # Expected: boroCTF{y0u_c4rv3d_th3_v01d_l1k3_4_ch3f}
