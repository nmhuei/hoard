#!/usr/bin/env python3
"""Offline exploit for artifact-4-revenge's VM.

The VM copies FLAG into MEM[0x90:]; this script demonstrates a two-line
self-modifying payload that leaks byte j by making the VM double-normalize a
small code stub at pc60:

    pc60: F1 02 03 z   ; r2 = MEM[r3 + z] = FLAG[j]
    pc64: F7 02 00 00  ; print r2

By default it runs the bundled chal.py locally with a supplied/test FLAG
environment value and recovers that value.  The same payload construction is
what would be used against the challenge service; this script intentionally does
not contact any remote service.
"""
from __future__ import annotations
import argparse
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHAL_DIR = ROOT / 'handout' / 'dist-artifact-4-revenge'
CHAL = CHAL_DIR / 'chal.py'
DEFAULT_TEST_FLAG = 'grey{fake_flag_for_testing_abcd}'


def payload_for_index(j: int) -> tuple[bytes, bytes]:
    """Return the two input lines that print FLAG[j] as a decimal byte.

    This version supports indexes 0..105: the staged code first bumps r5 by k
    and then loads from MEM[r5 + z], where r5 is 0x7d after the no-call
    normalizer returns.  k and z are both double-normalized printable operands.
    """
    if not 0 <= j <= 105:
        raise ValueError('payload supports flag indexes 0..105')

    # First line:
    # - 32 filler bytes cause a mismatch in the normal checker.
    # - saved r5/r7 = 0x7d/0x48 returns to pc48, reaching a prompt at ptr=0x5d
    #   while leaving r6 = 0.
    # - byte at MEM[0x00] is raw 0x60; the later no-call normalizer pops this
    #   as its return PC, landing directly on the staged pc60 code.
    line1 = b'A' * 32 + bytes([0x7d, 0x48, 0x60])  # b'}H`'

    # At the final staged code, r5 is restored to 0x7d.  Split the desired
    # offset 0x90+j-0x7d across two low operands: first r5 += k, then load with
    # offset z.  Double-normalized printable bytes can encode 0x00..0x3e.
    delta = (0x90 + j) - 0x7d
    k = max(0, delta - 0x3e)
    z = delta - k
    if not (0 <= k <= 0x3e and 0 <= z <= 0x3e):
        raise ValueError(f'cannot encode index {j}: delta={delta:#x}, k={k:#x}, z={z:#x}')

    L = 16  # double-normalizes 0x5d..0x6c, enough for pc60/pc64/pc68 stubs
    line = bytearray(b'A' * L)
    # After the first normalization this is F0 07 06 08.  The pc48 route leaves
    # r6 = 0, so it jumps to pc08 and runs the normalizer a second time.  The y
    # operand is 6 (not 0), avoiding an early NUL stop at pc5e on the second pass.
    line[0:3] = bytes([0x27, 0x26, 0x28])

    def put_double_norm(addr: int, final_bytes: list[int]) -> None:
        for n, b in enumerate(final_bytes):
            off = addr + n - 0x5d
            if not (0 <= off < L):
                raise ValueError('line too short for staged code')
            raw = (b + 0x40) & 0xff
            if not (0x20 <= raw < 0x7f):
                raise ValueError(f'final byte {b:#x} at {addr+n:#x} is not double-normalizable')
            line[off] = raw

    # After two normalizations:
    #   pc60: F0 05 05 k     r5 += k
    #   pc64: F1 02 05 z     r2 = MEM[r5 + z] = FLAG[j]
    #   pc68: F7 02 00 00    print r2
    put_double_norm(0x60, [0xF0, 0x05, 0x05, k])
    put_double_norm(0x64, [0xF1, 0x02, 0x05, z])
    put_double_norm(0x68, [0xF7, 0x02, 0x00, 0x00])
    return line1, bytes(line)


def leak_one_local(j: int, flag: str, python: str = sys.executable) -> int:
    line1, line2 = payload_for_index(j)
    env = os.environ.copy()
    env['FLAG'] = flag
    proc = subprocess.run(
        [python, str(CHAL.name)],
        cwd=str(CHAL_DIR),
        input=line1 + b'\n' + line2 + b'\n',
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=env,
        timeout=30,
        check=False,
    )
    # The final non-echo line is the decimal byte printed by F7 02.
    nums = re.findall(rb'(?m)^([0-9]{1,3})$', proc.stdout)
    if not nums:
        raise RuntimeError(f'no byte printed for index {j}; stdout={proc.stdout!r} stderr={proc.stderr!r}')
    val = int(nums[-1])
    if not 0 <= val <= 255:
        raise RuntimeError(f'bad byte value {val} for index {j}')
    return val


def leak_local(max_len: int, flag: str, jobs: int = 8) -> bytes:
    """Leak bytes from local chal.py.  Runs byte probes in parallel because each
    payload exits after printing one byte."""
    if jobs <= 1:
        vals = [leak_one_local(j, flag) for j in range(max_len)]
    else:
        vals = [None] * max_len
        with ThreadPoolExecutor(max_workers=jobs) as ex:
            futs = {ex.submit(leak_one_local, j, flag): j for j in range(max_len)}
            for fut in as_completed(futs):
                j = futs[fut]
                vals[j] = fut.result()
    out = bytearray()
    for j, b in enumerate(vals):
        assert b is not None
        out.append(b)
        printable = bytes(out).decode('latin1', errors='replace')
        print(f'[{j:02d}] {b:3d} {chr(b) if 32 <= b < 127 else "."}  {printable!r}', flush=True)
        if b == ord('}') and out.startswith(b'grey{'):
            break
    return bytes(out)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--flag', default=DEFAULT_TEST_FLAG, help='local FLAG env value to self-test against')
    ap.add_argument('--max-len', type=int, default=None, help='number of bytes to leak; defaults to len(--flag)')
    ap.add_argument('--jobs', type=int, default=4, help='parallel local chal.py probes')
    args = ap.parse_args()
    max_len = args.max_len if args.max_len is not None else len(args.flag.encode())
    got = leak_local(max_len, args.flag, jobs=args.jobs)
    print('recovered:', got.decode('latin1'))
    expected = args.flag.encode()[:len(got)]
    if got != expected:
        print(f'mismatch: expected prefix {expected!r}', file=sys.stderr)
        return 1
    print('self-test ok')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
