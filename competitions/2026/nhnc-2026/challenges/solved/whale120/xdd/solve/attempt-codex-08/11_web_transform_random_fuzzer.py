#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import random
import re
import string
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parent
BASE = f"http://127.0.0.1:{os.environ.get('APP_PORT', '18080')}"
SEED = 0xC0D3C08
ROUNDS = int(os.environ.get("ROUNDS", "320"))


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


OPENER = urllib.request.build_opener(NoRedirect)


class TagCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self.tags: list[dict] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.tags.append({"tag": tag, "attrs": {k: v for k, v in attrs}, "pos": self.getpos()})


def req(path: str, data: bytes | None = None, headers: dict[str, str] | None = None):
    r = urllib.request.Request(BASE + path, data=data, headers=headers or {})
    try:
        with OPENER.open(r, timeout=8) as res:
            return res.status, dict(res.headers), res.read(1_000_000)
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read(1_000_000)
    except Exception as e:
        return 0, {"error": type(e).__name__ + ":" + str(e)}, b""


def create_note(name: bytes, memo: bytes, slot: str) -> tuple[str | None, int, dict]:
    body = b"&".join(
        [
            b"name=" + urllib.parse.quote_from_bytes(name).encode(),
            b"memo=" + urllib.parse.quote_from_bytes(memo).encode(),
            b"slot=" + urllib.parse.quote(slot).encode(),
        ]
    )
    status, headers, _body = req("/draft.php", body, {"Content-Type": "application/x-www-form-urlencoded"})
    loc = headers.get("Location", "")
    return (loc if status == 303 and "id=" in loc else None), status, headers


def note_regions(text: str) -> dict[str, str]:
    h1 = re.search(r"<h1>(.*?)</h1>", text, re.I | re.S)
    memo = re.search(r'<section class="memo">(.*?)</section>', text, re.I | re.S)
    return {"h1": h1.group(1) if h1 else "", "memo": memo.group(1) if memo else ""}


def interesting_tags(region: str) -> list[dict]:
    parser = TagCollector()
    parser.feed(region)
    return [
        t
        for t in parser.tags
        if t["tag"] in {"script", "img", "svg", "meta", "iframe", "object", "embed", "link", "style", "form", "input", "a", "base"}
        or any(k.startswith("on") for k in t["attrs"])
    ]


TOKENS = [
    b"<script>alert(1)</script>",
    b"</h1><script>alert(1)</script>",
    b"</section><img src=x onerror=alert(1)>",
    b"<svg/onload=alert(1)>",
    b"<meta http-equiv=refresh content='0;url=/drop.php?slot=random'>",
    b"<iframe srcdoc='<script>alert(1)</script>'>",
    b"&lt;script&gt;alert(1)&lt;/script&gt;",
    b"&#60;script&#62;alert(1)&#60;/script&#62;",
    b"&#x3c;img src=x onerror=alert(1)&#x3e;",
    b"+ADw-script+AD4-alert(1)+ADw-/script+AD4-",
    b"\xc0\xbcscript\xc0\xbealert(1)\xc0\xbc/script\xc0\xbe",
    b"\xf0\x80\x80\xbcimg src=x onerror=alert(1)\xf0\x80\x80\xbe",
    b"<scr\x00ipt>alert(1)</scr\x00ipt>",
    b"<<script>alert(1)//<</script>",
]


def mutate(rng: random.Random, base: bytes, limit: int) -> bytes:
    parts: list[bytes] = []
    if rng.random() < 0.45:
        parts.append(b"'" * rng.choice([1, 2, 3, 4, 8, 16, 32]))
    if rng.random() < 0.35:
        parts.append(b'"' * rng.choice([1, 2, 3, 4, 8, 16]))
    parts.append(base)
    if rng.random() < 0.65:
        parts.insert(0, rng.choice([b"A", b"B", b"Q", b"\x00", b"\xed\xa0\x80"]) * rng.randrange(0, 180))
    if rng.random() < 0.65:
        parts.append(rng.choice([b"C", b"D", b"R", b"\x00", b"\xed\xb0\x80"]) * rng.randrange(0, 180))
    out = b"".join(parts)
    if len(out) < limit and rng.random() < 0.4:
        out += bytes(rng.choice(string.ascii_letters).encode() for _ in range(0))
    return out[:limit]


def main() -> int:
    rng = random.Random(SEED)
    cases = []
    for i in range(ROUNDS):
        token = rng.choice(TOKENS)
        if rng.random() < 0.5:
            name = mutate(rng, token, 520)
            memo = mutate(rng, b"memo-" + str(i).encode(), 1200)
            field = "name"
        else:
            name = mutate(rng, b"name-" + str(i).encode(), 520)
            memo = mutate(rng, token, 1200)
            field = "memo"
        cases.append({"id": f"r{i:04d}", "field": field, "name": name, "memo": memo})

    hits = []
    failures = []
    for case in cases:
        loc, status, headers = create_note(case["name"], case["memo"], "codex08-random-" + case["id"])
        if not loc:
            failures.append({"id": case["id"], "stage": "draft", "status": status, "headers": headers})
            continue
        vstatus, vheaders, body = req(loc)
        if vstatus != 200:
            failures.append({"id": case["id"], "stage": "view", "status": vstatus, "headers": vheaders})
            continue
        text = body.decode("utf-8", "replace")
        regions = note_regions(text)
        tags = {key: interesting_tags(value) for key, value in regions.items()}
        raw_markers = {
            key: {
                "raw_script": "<script" in value.lower(),
                "raw_img": "<img" in value.lower(),
                "raw_meta": "<meta" in value.lower(),
                "raw_svg": "<svg" in value.lower(),
                "raw_iframe": "<iframe" in value.lower(),
                "escaped_lt": "&lt;" in value,
                "replacement": "\ufffd" in value,
            }
            for key, value in regions.items()
        }
        if any(tags.values()) or any(
            any(v for k, v in marker.items() if k.startswith("raw_")) for marker in raw_markers.values()
        ):
            hits.append(
                {
                    "id": case["id"],
                    "field": case["field"],
                    "location": loc,
                    "tags": tags,
                    "raw_markers": raw_markers,
                    "regions_prefix": {k: repr(v[:400]) for k, v in regions.items()},
                    "name_prefix_repr": repr(case["name"][:160]),
                    "memo_prefix_repr": repr(case["memo"][:160]),
                }
            )
    report = {
        "base": BASE,
        "seed": SEED,
        "rounds": ROUNDS,
        "failures": failures[:100],
        "failure_count": len(failures),
        "hit_count": len(hits),
        "hits": hits[:100],
        "conclusion": "No full-web-transform fuzz case produced parsed active markup." if not hits else "Some cases produced parsed/visible active markup; inspect hits.",
    }
    (ROOT / "11_web_transform_random_fuzzer.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = [
        "# web transform random fuzzer",
        f"base={BASE}",
        f"seed={SEED}",
        f"rounds={ROUNDS}",
        f"failure_count={len(failures)}",
        f"hit_count={len(hits)}",
        report["conclusion"],
    ]
    for hit in hits[:20]:
        lines.append(f"hit {hit['id']} field={hit['field']} loc={hit['location']} markers={hit['raw_markers']}")
    (ROOT / "11_web_transform_random_fuzzer.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
