import unittest
import numpy as np
from PIL import Image
import io

def decode_stego(image_data: bytes) -> str:
    img = Image.open(io.BytesIO(image_data))
    arr = np.array(img)
    R = arr[:, :, 0]
    bits = (R & 1).flatten()
    length_bits = bits[:32]
    length = int(''.join(map(str, length_bits)), 2)
    if length <= 0 or length > len(bits) // 8:
        raise ValueError(f"Invalid length: {length}")
    payload_bits = bits[32:32 + length * 8]
    payload_bytes = bytes(int(''.join(map(str, payload_bits[i:i+8])), 2) for i in range(0, len(payload_bits), 8))
    return payload_bytes.decode('utf-8', errors='replace')

def encode_stego(width: int, height: int, secret: str) -> bytes:
    arr = np.random.randint(50, 200, size=(height, width, 3), dtype=np.uint8)
    secret_bytes = secret.encode('utf-8')
    length = len(secret_bytes)
    length_bits = [(length >> (31 - i)) & 1 for i in range(32)]
    secret_bits = []
    for b in secret_bytes:
        secret_bits.extend([(b >> (7 - i)) & 1 for i in range(8)])
    all_bits = length_bits + secret_bits
    flat_R = arr[:, :, 0].flatten()
    for idx, bit in enumerate(all_bits):
        flat_R[idx] = (int(flat_R[idx]) & 0xFE) | bit
    arr[:, :, 0] = flat_R.reshape((height, width))
    img = Image.fromarray(arr)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()

class TestStego(unittest.TestCase):
    def test_roundtrip(self):
        test_flag = "flag{test_dummy_verification_flag_12345}"
        encoded_png = encode_stego(600, 400, test_flag)
        decoded = decode_stego(encoded_png)
        self.assertEqual(decoded, test_flag)

    def test_challenge_image(self):
        with open("script/gallery.png", "rb") as f:
            data = f.read()
        flag = decode_stego(data)
        self.assertTrue(flag.startswith("flag{"))
        self.assertTrue(flag.endswith("}"))
        print(f"Decoded flag: {flag}")

if __name__ == '__main__':
    unittest.main()
