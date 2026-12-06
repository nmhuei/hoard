# Analysis & Technical Notes: Misc Challenge 1

## Challenge Summary
- **Category:** Misc
- **Difficulty:** Easy
- **Description:** "The Han River Bridge Never Looked Better Than After Someone Hid Bits in Its Red Channel."
- **Instance URL:** `https://75bfb01f-a303-40e2-9c54-34395710b322.172.31.102.101.nip.io/`

## Reconnaissance & Observations
1. The web application is titled "HanRiver AI Gallery".
2. Navigating the application reveals a featured print at `/prints/han-river-bridge`, available for download at `/gallery.png`.
3. The page metadata explicitly states:
   - Format: `600x400 RGB PNG, no palette`
   - Description hints directly at steganography: "Hid Bits in Its Red Channel".

## Steganography Modeling & Reverse Engineering
1. The image is downloaded from `/gallery.png`. Dimensions are 600x400 with 3 channels (RGB, 8-bit per channel).
2. Inspection of the Red (R) channel's least significant bit (LSB) in row-major order:
   - The first 32 bits represent a 32-bit big-endian unsigned integer representing the payload length in bytes.
   - For this image: `length = 42` bytes (0x0000002a).
   - The subsequent `42 * 8 = 336` bits encode ASCII bytes (8 bits per byte, MSB first) into the LSB of the Red channel sequentially across pixels `(y, x)` in row-major order.
3. Decoding the 42 payload bytes yields:
   `flag{7b0264a0-c89b-4b33-a90a-8435349e7615}`

## Verification
- Built an encoder and decoder test suite in `script/test_stego.py`.
- Verified round-trip preservation on synthetic RGB images.
- Verified deterministic extraction on `script/gallery.png`.
- Automated retrieval and extraction integrated into `solver/solve.py`.
- Worker report recorded in `script/worker-report.json`.
