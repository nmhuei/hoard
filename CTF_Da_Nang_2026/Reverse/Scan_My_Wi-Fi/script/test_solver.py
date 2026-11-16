import importlib.util
import pathlib
import struct
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("scan_wifi_solver", ROOT / "solver" / "solve.py")
solver = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(solver)


class CredentialExtractionTest(unittest.TestCase):
    def test_extracts_ssid_and_password_from_nvs_records(self):
        image = bytearray(0x100)

        ssid_entry = 0
        image[ssid_entry + 1] = 0x42
        image[ssid_entry + 8:ssid_entry + 24] = b"sta.ssid\0".ljust(16, b"\0")
        struct.pack_into("<H", image, ssid_entry + 24, 36)
        image[ssid_entry + 32:ssid_entry + 47] = struct.pack("<I", 11) + b"VKUDDC_2026"

        password_entry = 0x80
        image[password_entry + 1] = 0x42
        image[password_entry + 8:password_entry + 24] = b"sta.pswd\0".ljust(16, b"\0")
        struct.pack_into("<H", image, password_entry + 24, 65)
        image[password_entry + 32:password_entry + 52] = b"Dr8g0n@fe24d4edca00\0"

        self.assertEqual(
            solver.extract_wifi_credentials(bytes(image)),
            {"ssid": "VKUDDC_2026", "password": "Dr8g0n@fe24d4edca00"},
        )


if __name__ == "__main__":
    unittest.main()
