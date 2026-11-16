#!/usr/bin/env python3
"""Regression test for reads exposed through the service's C-string renderer."""
import unittest

from arbitrary_read import read_exact


class PrefixOnlyReader:
    """Models print: it returns bytes only through the first NUL."""

    def __init__(self, memory: bytes) -> None:
        self.memory = memory

    def read(self, address: int, length: int) -> bytes:
        data = self.memory[address:address + length]
        return data.split(b"\0", 1)[0]


class ReadExactTests(unittest.TestCase):
    def test_reconstructs_bytes_after_embedded_nuls(self) -> None:
        reader = PrefixOnlyReader(b"ELF\0program\0headers")

        self.assertEqual(reader.read(0, 19), b"ELF")
        self.assertEqual(read_exact(reader, 0, 19), b"ELF\0program\0headers")


if __name__ == "__main__":
    unittest.main()
