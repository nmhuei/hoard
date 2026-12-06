#!/usr/bin/env python3
import hashlib
import itertools
from pathlib import Path

CAPTURES = [
    # method, username, realm, nonce, uri, response
    ("INVITE", "133700", "montreal.voip.ms", "1fdad2c4", "sip:5145551337@montreal.voip.ms;transport=TCP", "ea5f206d267a1d04abc09b446b94d573"),
    ("SUBSCRIBE", "133700", "montreal.voip.ms", "6c68b219", "sip:133700@montreal.voip.ms;transport=TCP", "78e8382da353a085af1e2bcc66ab1c63"),
    ("PUBLISH", "133700", "montreal.voip.ms", "46ce9bfc", "sip:133700@montreal.voip.ms;transport=TCP", "c586c65710b4bb4de29aa8464eee5c5e"),
    ("SUBSCRIBE", "133700", "montreal.voip.ms", "5b6e09f0", "sip:133700@montreal.voip.ms;transport=TCP", "2ae705fe34f8572b90f67d5f0004915c"),
    ("BYE", "133700", "montreal.voip.ms", "", "sip:montreal.voip.ms", "3398368f1b9d01d670352d8174691775"),
]


def md5(s):
    return hashlib.md5(s.encode()).hexdigest()


def response(method, user, realm, password, nonce, uri):
    ha1 = md5(f"{user}:{realm}:{password}")
    ha2 = md5(f"{method}:{uri}")
    return md5(f"{ha1}:{nonce}:{ha2}")


def ok(password):
    return all(response(*cap[:3], password, *cap[3:5]) == cap[5] for cap in CAPTURES)


def candidates():
    words = [
        "twisted", "insane", "twistedinsane", "twisted_insane", "TwistedInsane",
        "music", "loud", "password", "passw0rd", "ringzer0", "ringzero",
        "133700", "5145551337", "montreal", "voip", "voipms", "zombie",
        "cedrick", "mr.un1k0d3r", "un1k0d3r", "un1kod3r",
    ]
    for w in words:
        yield w
    for a, b in itertools.product(words, repeat=2):
        yield a + b
        yield a + "_" + b
        yield a + "-" + b
    for w in words:
        for suffix in ["0", "1", "7", "13", "37", "1337", "2014", "2015", "2020", "!"]:
            yield w + suffix
            yield suffix + w
    for n in range(0, 1_000_000):
        yield f"{n:04d}"
        yield f"{n:05d}"
        yield f"{n:06d}"


def main():
    seen = set()
    print("[known candidates]")
    for cand in candidates():
        if cand in seen:
            continue
        seen.add(cand)
        if ok(cand):
            print("FOUND", cand)
            return

    lists = [
        "/usr/share/wordlists/rockyou.txt",
        "/usr/share/dict/words",
        "/work/reference/wordlists/rockyou.txt",
        "/work/wordlists/rockyou.txt",
    ]
    print("[wordlists]")
    for lp in lists:
        p = Path(lp)
        print(lp, "exists" if p.exists() else "missing")
        if not p.exists():
            continue
        with p.open("rb") as f:
            for i, line in enumerate(f, 1):
                try:
                    cand = line.rstrip(b"\r\n").decode("utf-8")
                except UnicodeDecodeError:
                    cand = line.rstrip(b"\r\n").decode("latin1", "ignore")
                if ok(cand):
                    print("FOUND", cand, "line", i, "wordlist", lp)
                    return
                if i % 1_000_000 == 0:
                    print("checked", i, lp, flush=True)
    print("not found")


if __name__ == "__main__":
    main()
