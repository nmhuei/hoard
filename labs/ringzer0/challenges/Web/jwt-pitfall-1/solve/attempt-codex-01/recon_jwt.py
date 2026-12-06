#!/usr/bin/env python3
import base64
import json
import urllib.error
import urllib.request

URL = "http://challenges.ringzer0ctf.com:10307/"


def b64url_decode(segment):
    segment += "=" * ((4 - len(segment) % 4) % 4)
    return base64.urlsafe_b64decode(segment.encode())


def decode_jwt(token):
    parts = token.split(".")
    out = {"raw": token, "parts": len(parts)}
    if len(parts) >= 2:
        for name, segment in (("header", parts[0]), ("payload", parts[1])):
            try:
                raw = b64url_decode(segment)
                try:
                    out[name] = json.loads(raw)
                except json.JSONDecodeError:
                    out[name] = raw.decode("utf-8", "replace")
            except Exception as exc:
                out[name + "_error"] = repr(exc)
    return out


def main():
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor())
    req = urllib.request.Request(URL, headers={"User-Agent": "codex-ctf-recon/1.0"})
    try:
        resp = opener.open(req, timeout=15)
        body = resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        resp = exc
        body = exc.read().decode("utf-8", "replace")

    print("STATUS", getattr(resp, "status", None))
    print("URL", resp.geturl())
    print("HEADERS_START")
    for k, v in resp.headers.items():
        print(f"{k}: {v}")
    print("HEADERS_END")
    print("BODY_START")
    print(body[:5000])
    print("BODY_END")

    cookies = []
    for hdr in resp.headers.get_all("Set-Cookie", []):
        pair = hdr.split(";", 1)[0]
        if "=" in pair:
            name, value = pair.split("=", 1)
            cookies.append((name, value))
    print("COOKIES", cookies)
    for name, value in cookies:
        if value.count(".") >= 2:
            print("JWT_COOKIE", name)
            print(json.dumps(decode_jwt(value), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
