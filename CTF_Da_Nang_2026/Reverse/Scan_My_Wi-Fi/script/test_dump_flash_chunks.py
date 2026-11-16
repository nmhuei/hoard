import pathlib
import tempfile
import unittest

from dump_flash_chunks import assemble_chunks, chunk_is_complete


class AssembleChunksTest(unittest.TestCase):
    def test_identifies_an_incomplete_chunk(self):
        with tempfile.TemporaryDirectory() as directory:
            chunk = pathlib.Path(directory) / "partial.bin"
            chunk.write_bytes(b"ABC")

            self.assertFalse(chunk_is_complete(chunk, 4))

    def test_concatenates_ordered_complete_chunks(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            first = root / "00000000.bin"
            second = root / "00000004.bin"
            output = root / "firmware.bin"
            first.write_bytes(b"ABCD")
            second.write_bytes(b"EFGH")

            assemble_chunks([first, second], output, chunk_size=4)

            self.assertEqual(output.read_bytes(), b"ABCDEFGH")


if __name__ == "__main__":
    unittest.main()
