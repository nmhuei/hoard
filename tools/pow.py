#!/usr/bin/env python3
"""Proof-of-work solvers for CTF service gates (run before the real interaction).

Two formats cover almost all GreyCTF-style gates:

(1) Leading-zero-BITS sha256 brute (the common hand-rolled gate):
      "send a string S such that sha256(prefix + S) has N leading zero bits"
    Usage:  python3 toolkit/pow.py bits <prefix> <nbits>
    In an exploit:  from toolkit-style helper -> solve_bits(prefix, nbits)
    Always read the challenge's exact prompt — adapt prefix/encoding/where the
    answer goes. This brute is the reusable core.

(2) redpwn / kctf 'pwn.red/pow' (GreyCTF infra has used kctf):
    The service prints, e.g.:
      proof of work:
      curl -sSfL https://pwn.red/pow | sh -s s.AAAA...
    Just run that line; it prints the solution token you paste back. Offline lib:
      pip install pow    # then: from pow import solve ; solve(challenge)
    Pre-cache the script if egress to pwn.red is flaky:
      curl -sSfL https://pwn.red/pow -o toolkit/pow_redpwn.sh
"""
import sys, hashlib, itertools


def solve_bits(prefix: bytes, nbits: int) -> bytes:
    """Return suffix S (ascii int) so sha256(prefix+S) has `nbits` leading zero bits."""
    whole, rem = divmod(nbits, 8)
    for n in itertools.count():
        s = str(n).encode()
        h = hashlib.sha256(prefix + s).digest()
        if h[:whole] == b"\x00" * whole and (rem == 0 or (h[whole] >> (8 - rem)) == 0):
            return s


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "bits":
        prefix = (sys.argv[2] if len(sys.argv) > 2 else "").encode()
        nbits = int(sys.argv[3]) if len(sys.argv) > 3 else 20
        print(solve_bits(prefix, nbits).decode())
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
