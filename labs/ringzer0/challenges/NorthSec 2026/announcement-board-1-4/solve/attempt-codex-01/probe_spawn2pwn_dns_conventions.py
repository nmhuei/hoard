#!/usr/bin/env python3
import subprocess

NAMES = [
    "spawn2pwn.ringzer0ctf.com",
    "s2p.ringzer0ctf.com",
    "track14.ringzer0ctf.com",
    "track-14.ringzer0ctf.com",
    "14.ringzer0ctf.com",
    "announcement-board.ringzer0ctf.com",
    "announcement-board-1.ringzer0ctf.com",
    "announcement-board-1-4.ringzer0ctf.com",
    "announcementboard.ringzer0ctf.com",
    "announcement-board.spawn2pwn.ringzer0ctf.com",
    "track14.spawn2pwn.ringzer0ctf.com",
    "14.spawn2pwn.ringzer0ctf.com",
    "nsec2026.ringzer0ctf.com",
    "northsec2026.ringzer0ctf.com",
    "announcement-board.northsec2026.ringzer0ctf.com",
]


def dig(name: str, typ: str) -> str:
    try:
        p = subprocess.run(
            ["dig", "+time=2", "+tries=1", "+short", typ, name],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=5,
        )
    except subprocess.TimeoutExpired:
        return "<timeout>"
    return p.stdout.strip()


def main() -> None:
    for name in NAMES:
        addrs = dig(name, "A")
        addrs6 = dig(name, "AAAA")
        cname = dig(name, "CNAME")
        txt = dig(name, "TXT")
        if addrs or addrs6 or cname or txt:
            print(f"=== {name}")
            if cname:
                print("CNAME", cname)
            if addrs:
                print("A", addrs)
            if addrs6:
                print("AAAA", addrs6)
            if txt:
                print("TXT", txt)


if __name__ == "__main__":
    main()
