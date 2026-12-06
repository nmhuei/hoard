#!/usr/bin/env python3
import base64
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import parse_pcap


def maybe_b64(s):
    t = s.strip().strip(".")
    if not re.fullmatch(r"[A-Za-z0-9+/=_-]{12,}", t):
        return None
    for variant in [t, t.replace("-", "+").replace("_", "/")]:
        pad = "=" * ((4 - len(variant) % 4) % 4)
        try:
            raw = base64.b64decode(variant + pad, validate=False)
        except Exception:
            continue
        if raw and all((32 <= b < 127) or b in (9, 10, 13) for b in raw):
            return raw.decode("ascii", "replace")
    return None


def main():
    pcap = Path("solve/attempt-codex-01/work/extracted/B51BAB1F23694A95D6E5665737688F08.pcap")
    texts = []
    for no, ts, pkt in parse_pcap.read_packets(pcap):
        l3 = parse_pcap.parse_l3(pkt)
        if not l3:
            continue
        proto, src, dst, l4 = l3
        if proto != 6:
            continue
        t = parse_pcap.parse_tcp(l4)
        if not t:
            continue
        sp, dp, flags, payload = t
        if not payload:
            continue
        text = payload.decode("latin1", "ignore")
        if "SIP/2.0" in text or "sip:" in text:
            texts.append(text)
    full = "\n".join(texts).replace("\r", "")

    headers = {}
    for line in full.splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            k, v = line.split(":", 1)
            headers.setdefault(k.strip(), set()).add(v.strip())

    print("[selected headers]")
    for k in sorted(headers):
        if k.lower() in {
            "call-id", "from", "to", "contact", "user-agent", "authorization",
            "proxy-authorization", "www-authenticate", "cseq", "subject",
            "organization", "server", "event", "content-type",
        }:
            print(f"## {k}")
            for v in sorted(headers[k]):
                print(v)
                dec = maybe_b64(v)
                if dec:
                    print("  b64=>", dec)

    print("[base64-looking tokens]")
    seen = set()
    for tok in re.findall(r"[A-Za-z0-9+/=_-]{16,}", full):
        if tok in seen:
            continue
        seen.add(tok)
        dec = maybe_b64(tok)
        if dec:
            print(tok, "=>", dec)

    print("[flag/password keywords]")
    for pat in ["FLAG", "flag", "pass", "word", "Ring", "ring", "zero", "twist", "insane"]:
        if pat in full:
            print("found", pat)


if __name__ == "__main__":
    main()
