#!/usr/bin/env python3
import hashlib
import os
import shutil

TARGET = "1d3e3cfb8db99defb7be1aa1169bec2c"
ROOT = os.path.dirname(__file__)
OUT = os.path.join(ROOT, "content_hash_hits")
os.makedirs(OUT, exist_ok=True)

HOME = os.path.expanduser("~")
ROOTS = [
    os.path.join(HOME, "Downloads"),
    os.path.join(HOME, "Desktop"),
    os.path.join(HOME, "Documents"),
    os.path.join(HOME, "Library", "Caches", "Google", "Chrome"),
    os.path.join(HOME, "Library", "Application Support", "Google", "Chrome", "Default", "Cache"),
    os.path.join(HOME, "Library", "Application Support", "Google", "Chrome", "Default", "Code Cache"),
    "/tmp",
]


def should_hash(path, size):
    if size <= 0 or size > 80 * 1024 * 1024:
        return False
    name = os.path.basename(path).lower()
    if name.endswith((".zip", ".cfile", ".bin", ".raw", ".iq", ".cache", ".crdownload")):
        return True
    # Browser cache blobs often have extensionless names.
    if size >= 1024:
        return True
    return False


def main():
    checked = 0
    zip_magic = 0
    hits = []
    for root in ROOTS:
        if not os.path.exists(root):
            continue
        print(f"ROOT {root}")
        for dirpath, dirnames, filenames in os.walk(root):
            # Keep browser/profile scans bounded and skip obviously irrelevant bulky dirs.
            dirnames[:] = [d for d in dirnames if d not in {"GPUCache", "ShaderCache", "GrShaderCache"}]
            for fn in filenames:
                path = os.path.join(dirpath, fn)
                try:
                    st = os.stat(path)
                except OSError:
                    continue
                if not should_hash(path, st.st_size):
                    continue
                checked += 1
                try:
                    with open(path, "rb") as f:
                        head = f.read(4)
                        f.seek(0)
                        h = hashlib.md5()
                        while True:
                            chunk = f.read(1024 * 1024)
                            if not chunk:
                                break
                            h.update(chunk)
                except OSError:
                    continue
                if head.startswith(b"PK"):
                    zip_magic += 1
                digest = h.hexdigest()
                if digest == TARGET:
                    dst = os.path.join(OUT, f"{TARGET}_{len(hits)}.zip")
                    shutil.copy2(path, dst)
                    hits.append((path, dst, st.st_size))
                    print(f"HIT {path} -> {dst} size={st.st_size}")
    print(f"SUMMARY checked={checked} zip_magic={zip_magic} hits={len(hits)}")
    for src, dst, size in hits:
        print(f"HIT_SUMMARY src={src} dst={dst} size={size}")


if __name__ == "__main__":
    main()
