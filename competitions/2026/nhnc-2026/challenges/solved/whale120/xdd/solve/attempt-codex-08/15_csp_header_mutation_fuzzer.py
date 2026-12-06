#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import random
import re
import socket
import struct
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent
BASE = f"http://127.0.0.1:{os.environ.get('APP_PORT', '18080')}"
HOST = "127.0.0.1"
PORT = int(os.environ.get("APP_PORT", "18080"))
SEED = 0xC5F08
ROUNDS = int(os.environ.get("ROUNDS", "720"))

EXPECTED_RE = re.compile(
    r"^default-src 'none'; script-src 'nonce-[0-9a-f]{32}'; style-src 'self'; img-src 'self'; "
    r"connect-src 'self' http://127\.0\.0\.1:9100 http://localhost:9100; base-uri 'none'; "
    r"form-action 'self'; frame-ancestors 'none'; object-src 'none'$"
)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


OPENER = urllib.request.build_opener(NoRedirect)


def req(path: str, data: bytes | None = None, headers: dict[str, str] | None = None):
    r = urllib.request.Request(BASE + path, data=data, headers=headers or {})
    try:
        with OPENER.open(r, timeout=8) as res:
            return res.status, dict(res.headers), res.read(800_000)
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read(800_000)
    except Exception as e:
        return 0, {"error": type(e).__name__ + ":" + str(e)}, b""


def create_note(name: bytes, memo: bytes, carry: bytes, idx: int) -> str | None:
    body = b"&".join(
        [
            b"name=" + urllib.parse.quote_from_bytes(name[:520]).encode(),
            b"memo=" + urllib.parse.quote_from_bytes(memo[:1200]).encode(),
            b"slot=codex08-csp-" + str(idx).encode(),
        ]
    )
    status, headers, _ = req("/draft.php", body, {"Content-Type": "application/x-www-form-urlencoded"})
    loc = headers.get("Location", "")
    if status != 303 or "id=" not in loc:
        return None
    if carry:
        loc += "&" + urllib.parse.urlencode({"carry": carry[:255].decode("latin1", "replace")})
    return loc


def raw_get(path: str) -> tuple[str, list[str], bytes]:
    request = (
        f"GET {path} HTTP/1.1\r\n"
        f"Host: {HOST}:8080\r\n"
        "User-Agent: codex08-csp-mutator\r\n"
        "Connection: close\r\n\r\n"
    ).encode()
    with socket.create_connection((HOST, PORT), timeout=5) as s:
        s.settimeout(5)
        s.sendall(request)
        chunks = []
        while True:
            try:
                data = s.recv(65536)
            except socket.timeout:
                break
            if not data:
                break
            chunks.append(data)
            if sum(len(c) for c in chunks) > 900_000:
                break
    raw = b"".join(chunks)
    head, _, body = raw.partition(b"\r\n\r\n")
    lines = head.decode("latin1", "replace").split("\r\n") if head else []
    return (lines[0] if lines else ""), lines[1:], body


def csp_values(headers: list[str]) -> list[str]:
    vals = []
    for h in headers:
        if h.lower().startswith("content-security-policy:"):
            vals.append(h.split(":", 1)[1].strip())
    return vals


TAILS = [
    b"",
    b"X" * 16,
    b"Y" * 64,
    b"Z" * 128,
    b"'; script-src * 'unsafe-inline'; x='",
    b"\r\nContent-Security-Policy: script-src * 'unsafe-inline'\r\nX-Codex: 1",
    b"<script nonce=codex08>fetch('/drop.php?slot=x')</script>",
    b"default-src *; script-src * 'unsafe-inline'",
]


def make_case(rng: random.Random, idx: int) -> dict:
    mode = rng.randrange(8)
    q = rng.choice([0, 1, 2, 3, 4, 5, 8, 16, 32, 64, 112, 128, 256, 384, 520])
    target = rng.choice([0x20, 0x40, 0x70, 0x80, 0x100, 0x180, 0x300, 0x600, 0x1000, 0x1800, 0x3000, 0x6000, 0x7800])
    tail = rng.choice(TAILS)
    if mode == 0:
        name = b"'" * q + tail
        memo = b"memo"
        carry = b""
    elif mode == 1:
        name = b"''''" + struct.pack("<H", target) + tail
        memo = b""
        carry = b""
    elif mode == 2:
        name = (b"'" * q) + b"A" * rng.randrange(0, 220) + tail
        memo = b"B" * rng.choice([0, 1, 15, 31, 63, 111, 112, 255, 320, 512, 800, 1200])
        carry = b""
    elif mode == 3:
        name = (b"A" * rng.randrange(0, 300)) + (b"'" * q) + tail
        memo = b"C" * rng.choice([0, 8, 32, 80, 112, 256, 512, 1024])
        carry = b""
    elif mode == 4:
        name = b"''''" + struct.pack("<H", target)
        memo = b""
        carry = tail or b"<a id=codex08 href=/drop.php?slot=csp>x</a>"
    elif mode == 5:
        name = (b"\"" * q) + tail
        memo = b"memo"
        carry = b""
    elif mode == 6:
        name = (b"'" * q) + b"\xed\xa0\x80" * rng.randrange(0, 80) + tail
        memo = b"\xed\xb0\x80" * rng.randrange(0, 200)
        carry = b""
    else:
        name = bytes(rng.randrange(0, 256) for _ in range(rng.randrange(0, 520)))
        memo = bytes(rng.randrange(0, 256) for _ in range(rng.randrange(0, 1200)))
        carry = tail
    return {"idx": idx, "mode": mode, "q": q, "target": target, "name": name[:520], "memo": memo[:1200], "carry": carry[:255]}


def main() -> int:
    rng = random.Random(SEED)
    anomalies = []
    stats = {"create_failed": 0, "view_failed": 0, "expected": 0, "no_csp": 0, "bad_csp": 0, "multi_csp": 0}
    sample_expected = None
    for idx in range(ROUNDS):
        case = make_case(rng, idx)
        loc = create_note(case["name"], case["memo"], case["carry"], idx)
        if not loc:
            stats["create_failed"] += 1
            continue
        status, headers, body = raw_get(loc)
        if not status:
            stats["view_failed"] += 1
            anomalies.append({"idx": idx, "kind": "empty_response", "case": {k: v for k, v in case.items() if isinstance(v, int)}})
            continue
        csps = csp_values(headers)
        if not csps:
            stats["no_csp"] += 1
            anomalies.append({"idx": idx, "kind": "no_csp", "status": status, "headers": headers[:20], "body_prefix": repr(body[:300])})
        elif len(csps) != 1:
            stats["multi_csp"] += 1
            anomalies.append({"idx": idx, "kind": "multi_csp", "status": status, "csps": csps, "headers": headers[:20]})
        elif not EXPECTED_RE.match(csps[0]):
            stats["bad_csp"] += 1
            anomalies.append({"idx": idx, "kind": "bad_csp", "status": status, "csp": csps[0], "headers": headers[:20]})
        else:
            stats["expected"] += 1
            sample_expected = sample_expected or csps[0]
    report = {
        "base": BASE,
        "seed": SEED,
        "rounds": ROUNDS,
        "stats": stats,
        "sample_expected_csp": sample_expected,
        "anomaly_count": len(anomalies),
        "anomalies": anomalies[:120],
    }
    (ROOT / "15_csp_header_mutation_fuzzer.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = [
        "# CSP header mutation fuzzer",
        f"base={BASE}",
        f"seed={SEED}",
        f"rounds={ROUNDS}",
        "stats=" + json.dumps(stats, sort_keys=True),
        f"anomaly_count={len(anomalies)}",
    ]
    for a in anomalies[:20]:
        lines.append(f"anomaly idx={a.get('idx')} kind={a.get('kind')} status={a.get('status')} csp={a.get('csp')}")
    (ROOT / "15_csp_header_mutation_fuzzer.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
