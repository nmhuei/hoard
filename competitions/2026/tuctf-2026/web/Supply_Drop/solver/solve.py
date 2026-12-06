import base64
import io
import json
import os
import re
import tarfile
import urllib.parse
import urllib.request
import zipfile


def get_target_url():
    url = os.environ.get("CTF_TARGET_URL") or os.environ.get("TARGET_URL")
    if url:
        return url.rstrip("/")
    host = os.environ.get("CTF_HOST")
    port = os.environ.get("CTF_PORT")
    if host and port:
        scheme = "https" if str(port) == "443" else "http"
        return f"{scheme}://{host}:{port}".rstrip("/")
    if host:
        return f"https://{host}".rstrip("/")
    return "https://supply-drop.tuctf.com"


def load_root_dependencies():
    challenge_dir = os.environ.get("CTF_CHALLENGE_DIR", ".")
    candidates = [
        os.path.join(challenge_dir, "extracted", "supply-drop", "package.json"),
        os.path.join(challenge_dir, "package.json"),
    ]
    for path in candidates:
        if os.path.isfile(path):
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            deps = data.get("dependencies")
            if isinstance(deps, dict) and deps:
                return deps
    zip_path = os.path.join(challenge_dir, "supply-drop.zip")
    if os.path.isfile(zip_path):
        with zipfile.ZipFile(zip_path, "r") as zf:
            for name in zf.namelist():
                if name.endswith("package.json"):
                    data = json.loads(zf.read(name).decode("utf-8"))
                    deps = data.get("dependencies")
                    if isinstance(deps, dict) and deps:
                        return deps
    return {"axios": "^1.14.0"}


def parse_semver(version):
    m = re.match(r"^\s*v?(\d+)\.(\d+)\.(\d+)(?:-([0-9A-Za-z.-]+))?(?:\+.*)?\s*$", version)
    if not m:
        return None
    return (int(m.group(1)), int(m.group(2)), int(m.group(3)), m.group(4))


def cmp_semver(a, b):
    a_core = a[:3]
    b_core = b[:3]
    if a_core != b_core:
        return -1 if a_core < b_core else 1
    if a[3] is None and b[3] is None:
        return 0
    if a[3] is None:
        return 1
    if b[3] is None:
        return -1
    return -1 if a[3] < b[3] else (1 if a[3] > b[3] else 0)


def satisfies_single(ver_tuple, clause):
    clause = clause.strip()
    if not clause or clause == "*":
        return ver_tuple[3] is None
    if clause.startswith("^"):
        base = parse_semver(clause[1:])
        if not base:
            return False
        if ver_tuple[3] is not None:
            return False
        if cmp_semver(ver_tuple, base) < 0:
            return False
        if base[0] > 0:
            upper = (base[0] + 1, 0, 0, "0")
        elif base[1] > 0:
            upper = (0, base[1] + 1, 0, "0")
        else:
            upper = (0, 0, base[2] + 1, "0")
        return cmp_semver(ver_tuple, upper) < 0
    if clause.startswith("~"):
        base = parse_semver(clause[1:])
        if not base or ver_tuple[3] is not None:
            return False
        upper = (base[0], base[1] + 1, 0, "0")
        return cmp_semver(ver_tuple, base) >= 0 and cmp_semver(ver_tuple, upper) < 0
    for op in (">=", "<=", ">", "<", "="):
        if clause.startswith(op):
            base = parse_semver(clause[len(op):])
            if not base:
                return False
            c = cmp_semver(ver_tuple, base)
            if op == ">=":
                return c >= 0
            if op == "<=":
                return c <= 0
            if op == ">":
                return c > 0
            if op == "<":
                return c < 0
            return c == 0
    base = parse_semver(clause)
    if base:
        return cmp_semver(ver_tuple, base) == 0
    return False


def satisfies_range(version, range_spec):
    ver_tuple = parse_semver(version)
    if not ver_tuple:
        return False
    for or_part in range_spec.split("||"):
        clauses = [p for p in or_part.strip().split() if p]
        if clauses and all(satisfies_single(ver_tuple, c) for c in clauses):
            return True
    return False


def fetch_bytes(url):
    req = urllib.request.Request(url, headers={"User-Agent": "npm/11.21.3"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read()


def normalize_tarball_url(tarball_url, base_url):
    t_parsed = urllib.parse.urlparse(tarball_url)
    b_parsed = urllib.parse.urlparse(base_url)
    if not t_parsed.scheme or t_parsed.netloc != b_parsed.netloc:
        return urllib.parse.urlunparse((
            b_parsed.scheme,
            b_parsed.netloc,
            t_parsed.path,
            t_parsed.params,
            t_parsed.query,
            t_parsed.fragment,
        ))
    return tarball_url


def extract_flag_from_js(js_text):
    direct = re.search(r"TUCTF\{[^}]+\}", js_text)
    if direct:
        return direct.group(0)
    key_m = re.search(r"(?:const|let|var)\s+KEY\s*=\s*(['\"])(.*?)\1", js_text)
    blob_m = re.search(r"(?:const|let|var)\s+BLOB\s*=\s*(['\"])(.*?)\1", js_text)
    if key_m and blob_m:
        key = key_m.group(2).encode("utf-8")
        raw = base64.b64decode(blob_m.group(2))
        decoded = bytes(b ^ key[i % len(key)] for i, b in enumerate(raw)).decode("utf-8", errors="replace")
        m = re.search(r"TUCTF\{[^}]+\}", decoded)
        if m:
            return m.group(0)
    return None


def inspect_tarball(tgz_bytes):
    with tarfile.open(fileobj=io.BytesIO(tgz_bytes), mode="r:gz") as tf:
        files = {}
        for member in tf.getmembers():
            if member.isfile():
                fobj = tf.extractfile(member)
                if fobj is not None:
                    files[member.name] = fobj.read().decode("utf-8", errors="replace")
    pkg_json_content = None
    for name, content in files.items():
        if name.endswith("/package.json") or name == "package.json":
            pkg_json_content = json.loads(content)
            break
    prioritized = []
    if isinstance(pkg_json_content, dict):
        scripts = pkg_json_content.get("scripts") or {}
        for hook in ("preinstall", "install", "postinstall"):
            cmd = scripts.get(hook, "")
            for tok in cmd.split():
                if tok.endswith(".js"):
                    for name, content in files.items():
                        if name.endswith("/" + tok) or name == tok:
                            prioritized.append(content)
    for name, content in files.items():
        if name.endswith(".js"):
            prioritized.append(content)
    for js_text in prioritized:
        flag = extract_flag_from_js(js_text)
        if flag:
            return flag
    return None


def main():
    base_url = get_target_url()
    queue = list(load_root_dependencies().items())
    visited = set()
    while queue:
        pkg_name, ver_range = queue.pop(0)
        key = (pkg_name, ver_range)
        if key in visited:
            continue
        visited.add(key)
        packument_url = f"{base_url}/{urllib.parse.quote(pkg_name, safe='@/')}"
        packument = json.loads(fetch_bytes(packument_url).decode("utf-8"))
        versions = packument.get("versions", {})
        matching = []
        for ver_str in versions:
            if satisfies_range(ver_str, ver_range):
                parsed = parse_semver(ver_str)
                if parsed is not None:
                    matching.append((parsed, ver_str))
        if not matching:
            continue
        matching.sort(key=lambda item: (item[0][0], item[0][1], item[0][2]))
        selected_ver = matching[-1][1]
        meta = versions[selected_ver]
        for dep_name, dep_range in (meta.get("dependencies") or {}).items():
            queue.append((dep_name, dep_range))
        tarball_url = (meta.get("dist") or {}).get("tarball")
        if tarball_url:
            resolved_url = normalize_tarball_url(tarball_url, base_url)
            tgz_bytes = fetch_bytes(resolved_url)
            flag = inspect_tarball(tgz_bytes)
            if flag:
                print(flag)
                return


if __name__ == "__main__":
    main()
