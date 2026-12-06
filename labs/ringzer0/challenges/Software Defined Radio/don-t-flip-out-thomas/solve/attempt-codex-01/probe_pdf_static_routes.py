#!/usr/bin/env python3
import os
import re
import urllib.parse
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "pdf_route_probe")
DOCS = ["12727", "12824", "14607"]
FILENAMES = [
    "SDR-334-Don t Flip Out Thomas.pdf",
    "SDR-334-Don%20t%20Flip%20Out%20Thomas.pdf",
    "SDR-334-Don%27t%20Flip%20Out%20Thomas.pdf",
    "SDR-334-Don_t_Flip_Out_Thomas.pdf",
    "SDR-334-Dont_Flip_Out_Thomas.pdf",
    "SDR-334-Dont-Flip-Out-Thomas.pdf",
    "SDR-334-Don-t-Flip-Out-Thomas.pdf",
]
BASES = [
    "https://ringzer0ctf.com/files/",
    "https://ringzer0ctf.com/files/writeups/",
    "https://ringzer0ctf.com/writeups/",
    "https://ringzer0ctf.com/uploads/",
    "https://ringzer0ctf.com/uploads/writeups/",
    "https://ringzer0ctf.com/challenges/wu/334/",
    "https://ringzer0ctf.com/challenges/wu/334/files/",
]


def safe_name(url):
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", url).strip("_")[:180]


def urls():
    for base in BASES:
        for fn in FILENAMES:
            yield urllib.parse.urljoin(base, fn)
    for doc in DOCS:
        for base in BASES:
            for tail in [doc, doc + ".pdf", f"{doc}/download", f"download/{doc}"]:
                yield urllib.parse.urljoin(base, tail)
        for fn in FILENAMES:
            yield f"https://ringzer0ctf.com/challenges/wu/334/?doc={doc}&file={urllib.parse.quote(fn)}"
            yield f"https://ringzer0ctf.com/challenges/wu/334/{doc}/{urllib.parse.quote(fn)}"


def main():
    os.makedirs(OUT, exist_ok=True)
    for url in urls():
        req = urllib.request.Request(url, headers={"User-Agent": "ctf-readonly-pdf-route-probe/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=12) as resp:
                data = resp.read(300000)
                final = resp.geturl()
                status = resp.status
                ctype = resp.headers.get_content_type()
        except Exception as exc:
            print(f"ERR {url}: {exc}")
            continue
        path = os.path.join(OUT, safe_name(url) + ".body")
        with open(path, "wb") as f:
            f.write(data)
        magic = data[:8]
        interesting = magic.startswith(b"%PDF") or b"FLAG-" in data or b"sdr-challenge3" in data or b"Manchester" in data
        print(f"GET {status} {url} -> {final} {ctype} {len(data)} magic={magic!r} interesting={interesting} file={path}")


if __name__ == "__main__":
    main()
