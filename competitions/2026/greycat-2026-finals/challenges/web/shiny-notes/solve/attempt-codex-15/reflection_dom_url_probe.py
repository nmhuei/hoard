#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import ssl
import urllib.error
import urllib.parse
import urllib.request


PATHS = [
    "/",
    "/login",
    "/register",
    "/note",
    "/logout",
    "/does-not-exist",
]


def fetch(base: str, path: str, marker: str) -> dict[str, object]:
    url = base.rstrip("/") + path + ("&" if "?" in path else "?") + urllib.parse.urlencode(
        {"next": marker, "redirect": marker, "error": marker, "q": marker}
    )
    req = urllib.request.Request(url, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=8, context=ssl._create_unverified_context()) as r:
            body = r.read().decode("utf-8", "replace")
            return {
                "path": path,
                "url": url,
                "status": r.status,
                "headers_with_marker": {k: v for k, v in r.headers.items() if marker in v},
                "body_has_marker": marker in body,
                "body_compact": " ".join(body.split())[:800],
            }
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        return {
            "path": path,
            "url": url,
            "status": e.code,
            "headers_with_marker": {k: v for k, v in e.headers.items() if marker in v},
            "body_has_marker": marker in body,
            "body_compact": " ".join(body.split())[:800],
        }
    except Exception as e:
        return {"path": path, "url": url, "error": repr(e)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="https://127.0.0.1:33185")
    ap.add_argument("--marker", default="XSS_REFLECT_ATTEMPT15")
    args = ap.parse_args()
    print(json.dumps([fetch(args.base, path, args.marker) for path in PATHS], indent=2))


if __name__ == "__main__":
    main()
