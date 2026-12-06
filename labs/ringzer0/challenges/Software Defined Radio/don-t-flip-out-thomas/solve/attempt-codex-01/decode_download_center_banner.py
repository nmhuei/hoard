#!/usr/bin/env python3
import os
import re

BASE = os.path.dirname(__file__)
BODY = os.path.join(BASE, "route_probe", "https_ringzer0ctf.com_files_6a265b9d1dedbdd4a4afb25aff74ad71.body")


def main():
    data = open(BODY, "rb").read().decode("utf-8", "replace")
    bits = re.findall(r"\b[01]{8}\b", data)
    text = bytes(int(b, 2) for b in bits).decode("utf-8", "replace")
    print(f"decoded_bytes={len(text)}")
    print(text)
    print("contains_FLAG", "FLAG-" in text)


if __name__ == "__main__":
    main()
