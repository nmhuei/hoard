#!/usr/bin/env python3
"""Read an ESP flash image in short, independently reset-safe chunks."""

import argparse
import pathlib
import subprocess


def chunk_is_complete(chunk: pathlib.Path, chunk_size: int) -> bool:
    return chunk.is_file() and chunk.stat().st_size == chunk_size


def assemble_chunks(chunks: list[pathlib.Path], output: pathlib.Path, *, chunk_size: int) -> None:
    """Validate and concatenate complete chunks without overwriting an image."""
    if output.exists():
        raise FileExistsError(f"refusing to overwrite existing output: {output}")
    for chunk in chunks:
        if not chunk_is_complete(chunk, chunk_size):
            raise ValueError(f"incomplete chunk: {chunk}")
    with output.open("xb") as image:
        for chunk in chunks:
            image.write(chunk.read_bytes())


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", default="/dev/ttyUSB0")
    parser.add_argument("--esptool", required=True)
    parser.add_argument("--flash-size", type=lambda value: int(value, 0), default=0x400000)
    parser.add_argument("--chunk-size", type=lambda value: int(value, 0), default=0x40000)
    parser.add_argument("--attempts", type=int, default=6)
    parser.add_argument("--chunks-dir", type=pathlib.Path, required=True)
    parser.add_argument("--output", type=pathlib.Path, required=True)
    args = parser.parse_args()

    if args.flash_size % args.chunk_size:
        raise ValueError("flash size must be a multiple of chunk size")
    args.chunks_dir.mkdir(parents=True, exist_ok=True)
    chunks = []
    for address in range(0, args.flash_size, args.chunk_size):
        chunk = args.chunks_dir / f"{address:08x}.bin"
        chunks.append(chunk)
        if chunk_is_complete(chunk, args.chunk_size):
            continue
        if chunk.exists():
            raise ValueError(f"incomplete existing chunk: {chunk}")
        for attempt in range(1, args.attempts + 1):
            attempt_path = args.chunks_dir / f"{address:08x}.attempt-{attempt}.bin"
            if attempt_path.exists():
                continue
            result = subprocess.run(
                [
                    args.esptool,
                    "--chip", "esp32",
                    "--port", args.port,
                    "--baud", "115200",
                    "read-flash", hex(address), hex(args.chunk_size), str(attempt_path),
                ],
                check=False,
            )
            if result.returncode == 0 and chunk_is_complete(attempt_path, args.chunk_size):
                attempt_path.rename(chunk)
                break
        else:
            raise RuntimeError(f"could not read complete chunk at {address:#x}")
    assemble_chunks(chunks, args.output, chunk_size=args.chunk_size)


if __name__ == "__main__":
    main()
