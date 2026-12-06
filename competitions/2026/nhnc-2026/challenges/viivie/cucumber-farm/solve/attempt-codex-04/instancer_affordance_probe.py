#!/usr/bin/env python3
"""One-shot non-secret probe of the cucumber-farm instancer affordances.

This does not guess tokens or enumerate values. It reads the instancer root and
submits exactly one empty-token create request to classify whether a tokenless or
cookie/session-bound create path exists.
"""
from __future__ import annotations

import hashlib
import html
import json
import re
import socket
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass
from http.cookiejar import CookieJar
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "instancer-affordance-output"
INSTANCER = "http://chal3.teagod.tech:8001"
CHECK_PATHS = ["/", "/api/state", "/game.js", "/.history"]


@dataclass
class ResponseRecord:
    label: str
    url: str
    final_url: str
    status: int | None
    length: int
    sha256: str
    classification: str
    error: str
    saved: str
    preview: str


def classify(status: int | None, body: bytes) -> str:
    if status is None:
        return "transport-error"
    text = body[:120_000].decode("utf-8", "replace")
    low = text.lower()
    if re.search(r"\b(?:NHNC|grey)\{[^}\r\n]{1,160}\}", text):
        return "flag-like"
    if "ctf-instancer" in low or 'action="/create"' in low or "token" in low and "create" in low:
        return "instancer"
    if "cucumberbutton" in low or "mutsumi farm" in low:
        return "game-html"
    if "actiontoken" in low and "cucumbers" in low:
        return "api-state"
    if "/api/load" in low and "actiontoken" in low:
        return "game-js"
    if "404 page not found" in low:
        return "plain-404"
    if status == 404:
        return "404"
    if status >= 500:
        return "5xx"
    return f"http-{status}"


def safe_name(text: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", text).strip("_")[:120] or "response"


def request(opener, label: str, url: str, out_dir: Path, data: dict[str, str] | None = None) -> ResponseRecord:
    encoded = None
    headers = {"User-Agent": "codex-cucumber-instancer-affordance/1.0", "Accept": "*/*"}
    method = "GET"
    if data is not None:
        encoded = urllib.parse.urlencode(data).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
        method = "POST"
    req = urllib.request.Request(url, data=encoded, method=method, headers=headers)
    status = None
    final_url = url
    body = b""
    err = ""
    try:
        with opener.open(req, timeout=15) as resp:
            status = resp.status
            final_url = resp.geturl()
            body = resp.read(500_000)
    except urllib.error.HTTPError as exc:
        status = exc.code
        final_url = exc.geturl()
        body = exc.read(500_000)
        err = f"HTTPError:{exc.code}"
    except (urllib.error.URLError, TimeoutError, OSError, socket.timeout) as exc:
        err = repr(exc)
    saved = ""
    if body:
        path = out_dir / f"{safe_name(label)}.body"
        path.write_bytes(body)
        saved = str(path.relative_to(HERE))
    return ResponseRecord(
        label=label,
        url=url,
        final_url=final_url,
        status=status,
        length=len(body),
        sha256=hashlib.sha256(body).hexdigest() if body else "",
        classification=classify(status, body),
        error=err,
        saved=saved,
        preview=body[:240].decode("utf-8", "replace"),
    )


def extract_forms(body: bytes) -> list[dict]:
    text = body.decode("utf-8", "replace")
    forms = []
    for m in re.finditer(r"<form\b(?P<attrs>.*?)>(?P<body>.*?)</form>", text, flags=re.I | re.S):
        attrs = m.group("attrs")
        form_body = m.group("body")
        action = re.search(r'action=["\']?([^"\' >]+)', attrs, re.I)
        method = re.search(r'method=["\']?([^"\' >]+)', attrs, re.I)
        inputs = re.findall(r'<input\b([^>]+)>', form_body, flags=re.I)
        fields = []
        for raw in inputs:
            name = re.search(r'name=["\']?([^"\' >]+)', raw, re.I)
            typ = re.search(r'type=["\']?([^"\' >]+)', raw, re.I)
            value = re.search(r'value=["\']?([^"\'>]*)', raw, re.I)
            fields.append(
                {
                    "name": html.unescape(name.group(1)) if name else "",
                    "type": html.unescape(typ.group(1)) if typ else "",
                    "has_value": bool(value and value.group(1)),
                    "value_len": len(html.unescape(value.group(1))) if value else 0,
                }
            )
        forms.append(
            {
                "action": html.unescape(action.group(1)) if action else "",
                "method": html.unescape(method.group(1)) if method else "GET",
                "fields": fields,
            }
        )
    return forms


def extract_urls(body: bytes) -> list[str]:
    text = html.unescape(body.decode("utf-8", "replace"))
    urls = []
    for url in re.findall(r"https?://[A-Za-z0-9_.:-]+/?", text):
        if "simplecss" in url:
            continue
        base = url.rstrip("/") + "/"
        if base not in urls:
            urls.append(base)
    return urls


def main() -> int:
    run_dir = OUT / time.strftime("%Y%m%d-%H%M%S")
    run_dir.mkdir(parents=True, exist_ok=True)
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(CookieJar()))

    rows: list[ResponseRecord] = []
    root = request(opener, "root", INSTANCER + "/", run_dir)
    rows.append(root)
    root_body = (run_dir / "root.body").read_bytes() if (run_dir / "root.body").exists() else b""
    forms = extract_forms(root_body)

    # One non-secret form-validation request only. No token guessing.
    create = request(opener, "create_empty_token", INSTANCER + "/create", run_dir, {"token": "", "captcha": ""})
    rows.append(create)
    create_body = (run_dir / "create_empty_token.body").read_bytes() if (run_dir / "create_empty_token.body").exists() else b""
    candidate_urls = extract_urls(create_body)

    for base in candidate_urls[:4]:
        for path in CHECK_PATHS:
            rows.append(request(opener, f"check_{safe_name(base + path)}", urllib.parse.urljoin(base, path.lstrip("/")), run_dir))

    live = sorted({r.url.rsplit("/", 1)[0] + "/" for r in rows if r.classification in {"game-html", "api-state", "game-js"}})
    summary = {
        "instancer": INSTANCER,
        "forms": forms,
        "candidate_urls": candidate_urls,
        "live_game_like_urls": live,
        "rows": [asdict(r) for r in rows],
    }
    (run_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [
        "# instancer_affordance_probe",
        "",
        f"forms: {forms}",
        f"candidate_urls: {candidate_urls}",
        f"live_game_like_urls: {live}",
        "",
    ]
    for r in rows:
        lines.append(f"- `{r.label}` `{r.url}` status={r.status} class={r.classification} len={r.length} err={r.error!r} saved={r.saved}")
    (run_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if live else 2


if __name__ == "__main__":
    raise SystemExit(main())
