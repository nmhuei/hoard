#!/usr/bin/env python3
"""Extract ESP-IDF station credentials from an offline ESP32 flash dump."""

import argparse
import pathlib
import struct


def _cstring(data: bytes) -> str:
    return data.split(b"\0", 1)[0].decode("ascii")


def extract_wifi_credentials(image: bytes) -> dict[str, str]:
    """Read the `sta.ssid` and `sta.pswd` NVS entries from a flash image."""
    values: dict[str, str] = {}
    wanted = {b"sta.ssid", b"sta.pswd"}
    for entry in range(0, len(image) - 32, 32):
        if image[entry + 1] != 0x42:  # NVS Type::SZ
            continue
        key = image[entry + 8:entry + 24].split(b"\0", 1)[0]
        if key not in wanted:
            continue
        size = struct.unpack_from("<H", image, entry + 24)[0]
        payload = image[entry + 32:entry + 32 + size]
        if key == b"sta.ssid" and len(payload) >= 4:
            length = struct.unpack_from("<I", payload)[0]
            if 0 < length <= len(payload) - 4:
                values["ssid"] = payload[4:4 + length].decode("ascii")
                continue
        values["password" if key == b"sta.pswd" else "ssid"] = _cstring(payload)
    return values


def main() -> None:
    root = pathlib.Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser()
    parser.add_argument("--firmware", type=pathlib.Path, default=root / "script" / "firmware-esp32-4mb-complete.bin")
    parser.add_argument("--remote", metavar="HOST:PORT", help="Accepted for workflow compatibility; no remote access is needed.")
    parser.add_argument("--url", help="Accepted for workflow compatibility; no network access is performed.")
    args = parser.parse_args()

    credentials = extract_wifi_credentials(args.firmware.read_bytes())
    if set(credentials) != {"ssid", "password"}:
        parser.error("could not find both sta.ssid and sta.pswd NVS records")
    print(f"SSID: {credentials['ssid']}")
    print(f"Password: {credentials['password']}")


if __name__ == "__main__":
    main()
