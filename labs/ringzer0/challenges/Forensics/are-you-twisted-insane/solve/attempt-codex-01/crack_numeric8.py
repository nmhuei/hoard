#!/usr/bin/env python3
import hashlib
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


HA2 = {cap: md5(f"{cap[0]}:{cap[4]}") for cap in ALL}


def resp(cap, ha1):
    return md5(f"{ha1}:{cap[3]}:{HA2[cap]}")


def main():
    t0 = time.time()
    user, realm = CAP[1], CAP[2]
    for n in range(100_000_000):
        cand = f"{n:08d}"
        ha1 = md5(f"{user}:{realm}:{cand}")
        if resp(CAP, ha1) == CAP[5] and all(resp(c, ha1) == c[5] for c in ALL):
            print("FOUND", cand)
            return
        if n and n % 10_000_000 == 0:
            print("checked", n, "elapsed", round(time.time() - t0, 1), flush=True)
    print("not found numeric8")


if __name__ == "__main__":
    main()
