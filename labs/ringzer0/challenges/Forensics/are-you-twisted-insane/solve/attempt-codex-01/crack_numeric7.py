#!/usr/bin/env python3
import hashlib
import sys
import time

CAP = ("INVITE", "133700", "montreal.voip.ms", "1fdad2c4", "sip:5145551337@montreal.voip.ms;transport=TCP", "ea5f206d267a1d04abc09b446b94d573")
ALL = [
    CAP,
    ("SUBSCRIBE", "133700", "montreal.voip.ms", "6c68b219", "sip:133700@montreal.voip.ms;transport=TCP", "78e8382da353a085af1e2bcc66ab1c63"),
    ("PUBLISH", "133700", "montreal.voip.ms", "46ce9bfc", "sip:133700@montreal.voip.ms;transport=TCP", "c586c65710b4bb4de29aa8464eee5c5e"),
    ("SUBSCRIBE", "133700", "montreal.voip.ms", "5b6e09f0", "sip:133700@montreal.voip.ms;transport=TCP", "2ae705fe34f8572b90f67d5f0004915c"),
]


def md5(s):
    return hashlib.md5(s.encode()).hexdigest()


def resp(cap, password):
    method, user, realm, nonce, uri, wanted = cap
    return md5(f"{md5(f'{user}:{realm}:{password}')}:{nonce}:{md5(f'{method}:{uri}')}")


def ok_all(password):
    return all(resp(c, password) == c[5] for c in ALL)


def main():
    t0 = time.time()
    for n in range(10_000_000):
        cand = f"{n:07d}"
        if resp(CAP, cand) == CAP[5] and ok_all(cand):
            print("FOUND", cand)
            return
        if n and n % 1_000_000 == 0:
            print("checked", n, "elapsed", round(time.time() - t0, 1), flush=True)
    print("not found numeric7")


if __name__ == "__main__":
    main()
