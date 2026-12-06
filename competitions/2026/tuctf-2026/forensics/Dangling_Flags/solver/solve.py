import os
import re
import sys
import tarfile
import zlib


FLAG_RE = re.compile(rb"TUCTF\{[^}]+\}")


def is_loose_object_path(parts):
    if len(parts) < 2:
        return False
    parent, name = parts[-2], parts[-1]
    if name.startswith("._"):
        return False
    return len(parent) == 2 and len(name) == 38 and all(
        c in "0123456789abcdef" for c in (parent + name).lower()
    )


def extract_from_object_bytes(raw_bytes):
    try:
        dec = zlib.decompress(raw_bytes)
    except zlib.error:
        return None
    if b"\x00" not in dec:
        return None
    hdr, body = dec.split(b"\x00", 1)
    m = FLAG_RE.search(body)
    if m and hdr.startswith(b"commit "):
        return m.group(0).decode("utf-8", "replace")
    return None


def scan_tar_gz(tar_path):
    candidates = []
    refs = {}
    objects = {}
    with tarfile.open(tar_path, "r:gz") as tf:
        for member in tf.getmembers():
            if not member.isfile():
                continue
            parts = member.name.strip("/").split("/")
            if ".git" not in parts:
                continue
            idx = parts.index(".git")
            rel = parts[idx + 1:]
            if rel and rel[-1].startswith("._"):
                continue
            fobj = tf.extractfile(member)
            if fobj is None:
                continue
            data = fobj.read()
            if rel == ["HEAD"]:
                refs["HEAD"] = data.decode("utf-8", "replace").strip()
            elif len(rel) >= 2 and rel[0] == "refs":
                refs["/".join(rel)] = data.decode("utf-8", "replace").strip()
            elif len(rel) == 3 and rel[0] == "objects" and is_loose_object_path(rel[1:]):
                oid = rel[1] + rel[2]
                objects[oid] = data
    reachable = set()
    queue = []
    head_val = refs.get("HEAD", "")
    if head_val.startswith("ref: "):
        target = head_val[5:].strip()
        if target in refs:
            queue.append(refs[target])
    elif len(head_val) == 40:
        queue.append(head_val)
    for k, v in refs.items():
        if k != "HEAD" and len(v) == 40:
            queue.append(v)
    while queue:
        cur = queue.pop()
        if cur in reachable or cur not in objects:
            continue
        reachable.add(cur)
        try:
            dec = zlib.decompress(objects[cur])
            hdr, body = dec.split(b"\x00", 1)
        except Exception:
            continue
        if hdr.startswith(b"commit "):
            for line in body.splitlines():
                if line.startswith(b"parent "):
                    queue.append(line[7:].strip().decode("ascii", "ignore"))
                elif line == b"":
                    break
    for oid, raw in objects.items():
        if oid not in reachable:
            flag = extract_from_object_bytes(raw)
            if flag:
                candidates.append(flag)
    if candidates:
        return candidates[0]
    for oid, raw in objects.items():
        flag = extract_from_object_bytes(raw)
        if flag:
            return flag
    return None


def scan_dir_git(challenge_dir):
    for root, _, files in os.walk(challenge_dir):
        for fname in sorted(files):
            full = os.path.join(root, fname)
            if fname.endswith(".tar.gz"):
                flag = scan_tar_gz(full)
                if flag:
                    return flag
            rel_parts = full.replace("\\", "/").split("/")
            if is_loose_object_path(rel_parts):
                with open(full, "rb") as fp:
                    flag = extract_from_object_bytes(fp.read())
                if flag:
                    return flag
    return None


def candidate_dirs():
    dirs = []
    for env_key in ("CTF_CHALLENGE_DIR", "CHALLENGE_DIR"):
        val = os.environ.get(env_key)
        if val:
            dirs.append(val)
    for arg in sys.argv[1:]:
        if os.path.isdir(arg):
            dirs.append(arg)
    cwd = os.getcwd()
    dirs.append(os.path.join(cwd, "challenge"))
    dirs.append(cwd)
    here = os.path.dirname(os.path.abspath(__file__))
    dirs.append(os.path.join(here, "challenge"))
    dirs.append(here)
    dirs.append("/home/light/Downloads/tuctf-ws/forensics/Dangling_Flags/challenge")
    seen = set()
    out = []
    for d in dirs:
        if d and d not in seen and os.path.isdir(d):
            seen.add(d)
            out.append(d)
    return out


def main():
    for cdir in candidate_dirs():
        tar_path = os.path.join(cdir, "snackbot.tar.gz")
        if os.path.isfile(tar_path):
            flag = scan_tar_gz(tar_path)
            if flag:
                print(flag)
                return
        flag = scan_dir_git(cdir)
        if flag:
            print(flag)
            return
    raise SystemExit(1)


if __name__ == "__main__":
    main()
