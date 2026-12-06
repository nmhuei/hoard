#!/usr/bin/env python3
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

BASE = "http://challenges.ringzer0ctf.com:10308/"
OUT = Path(__file__).resolve().parent / "endpoint_probe"
OUT.mkdir(exist_ok=True)

PATHS = [
    "/",
    "/index.php",
    "/index.php~",
    "/index.php.bak",
    "/index.php.old",
    "/.index.php.swp",
    "/backup",
    "/backup.php",
    "/config.php",
    "/config.php~",
    "/db.php",
    "/db.php~",
    "/login.php",
    "/admin",
    "/admin.php",
    "/robots.txt",
    "/.git/HEAD",
    "/composer.json",
    "/vendor/",
    "/phpinfo.php",
]


def request(path, method="GET", data=None):
    url = BASE.rstrip("/") + path
    payload = None if data is None else urlencode(data).encode()
    req = Request(url, data=payload, method=method, headers={"User-Agent": "codex-ctf-endpoint-probe/1.0"})
    try:
        with urlopen(req, timeout=10) as resp:
            body = resp.read()
            return resp.status, resp.headers.get("content-type", ""), body, None
    except HTTPError as exc:
        body = exc.read()
        return exc.code, exc.headers.get("content-type", ""), body, None
    except URLError as exc:
        return 0, "", b"", str(exc)


def main():
    rows = []
    for path in PATHS:
        status, ctype, body, err = request(path)
        rows.append((path, status, ctype, len(body), err or ""))
        safe = path.strip("/").replace("/", "_").replace(".", "_") or "root"
        if body and status not in (404,):
            (OUT / f"{safe}.bin").write_bytes(body)
            try:
                (OUT / f"{safe}.txt").write_text(body.decode("utf-8", errors="replace"), encoding="utf-8")
            except Exception:
                pass
        print(f"{path:20} status={status:<3} len={len(body):<6} ctype={ctype} err={err or ''}")

    for method in ["OPTIONS", "HEAD"]:
        status, ctype, body, err = request("/", method=method)
        print(f"method {method:7} status={status:<3} len={len(body):<6} ctype={ctype} err={err or ''}")

    (OUT / "summary.tsv").write_text(
        "\n".join("\t".join(map(str, row)) for row in rows) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
