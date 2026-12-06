#!/usr/bin/env python3
import re
import sys
from http.cookiejar import CookieJar
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import HTTPCookieProcessor, Request, build_opener

BASE = "http://challenges.ringzer0ctf.com:10308/"
OUT = Path(__file__).resolve().parent / "recon"
OUT.mkdir(exist_ok=True)


def dump_response(name, resp):
    safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", name).strip("_") or "root"
    body = resp.read()
    content_type = resp.headers.get("content-type", "")
    (OUT / f"{safe}.headers.txt").write_text(
        f"{resp.status} {resp.reason}\n{resp.url}\n"
        + "\n".join(f"{k}: {v}" for k, v in resp.headers.items())
        + "\n",
        encoding="utf-8",
    )
    (OUT / f"{safe}.body.bin").write_bytes(body)
    if "text" in content_type or "html" in content_type or body:
        (OUT / f"{safe}.body.txt").write_text(body.decode("utf-8", errors="replace"), encoding="utf-8")
    return body.decode("utf-8", errors="replace"), body, content_type


def fetch(opener, url):
    req = Request(url, headers={"User-Agent": "codex-ctf-recon/1.0"})
    return opener.open(req, timeout=15)


def main():
    jar = CookieJar()
    opener = build_opener(HTTPCookieProcessor(jar))
    resp = fetch(opener, BASE)
    text, _, ctype = dump_response("root", resp)
    print(f"root status={resp.status} url={resp.url} content-type={ctype}")
    print("cookies=" + repr([(c.name, c.value, c.domain, c.path) for c in jar]))
    print("body head:")
    print(text[:1000])

    links = sorted(set(re.findall(r'''(?:href|src)=["']([^"']+)["']''', text, flags=re.I)))
    print(f"links={links}")
    for link in links:
        if link.startswith(("http://", "https://")) and not link.startswith(BASE):
            continue
        url = urljoin(BASE, link)
        try:
            r = fetch(opener, url)
        except Exception as exc:
            print(f"fetch {url}: ERROR {exc}")
            continue
        name = "asset_" + link.strip("/").replace("/", "_")
        _, body, content_type = dump_response(name, r)
        print(f"fetch {url}: {r.status} {content_type} {len(body)}")

    haystacks = []
    for path in sorted(OUT.glob("*.body.txt")):
        data = path.read_text(encoding="utf-8", errors="replace")
        haystacks.append((path.name, data))
    patterns = [
        r"FLAG-[A-Za-z0-9_{}@!#%:;.,+=/\-]+",
        r"localStorage|sessionStorage|indexedDB|WebSQL|cookie|document\.cookie",
        r"admin|login|password|auth|role|user",
    ]
    for name, data in haystacks:
        for pat in patterns:
            hits = sorted(set(re.findall(pat, data, flags=re.I)))
            if hits:
                print(f"{name} pattern {pat}: {hits[:20]}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise
