#!/usr/bin/env python3
"""Read-only serial-console capture for the attached CTF device."""

import argparse
import pathlib
import time

import serial


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", default="/dev/ttyUSB0")
    parser.add_argument("--baud", type=int, default=115200)
    parser.add_argument("--seconds", type=float, default=20)
    parser.add_argument("--output", type=pathlib.Path, required=True)
    args = parser.parse_args()

    args.output.parent.mkdir(parents=True, exist_ok=True)
    # No write(), break, reset, RTS, or DTR manipulation is performed.
    with serial.Serial(args.port, args.baud, timeout=0.2, rtscts=False, dsrdtr=False) as ser:
        deadline = time.monotonic() + args.seconds
        with args.output.open("wb") as capture:
            while time.monotonic() < deadline:
                chunk = ser.read(ser.in_waiting or 1)
                if chunk:
                    capture.write(chunk)
                    capture.flush()


if __name__ == "__main__":
    main()
