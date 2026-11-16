# Writeup: Misc Challenge 1

| Property | Value |
| :--- | :--- |
| **Category** | `Misc` |
| **Points** | `96` |
| **Author** | `-` |
| **Solves** | `6` |

---

## 📝 Challenge Overview

The Han River Bridge Never Looked Better Than After Someone Hid Bits in Its Red Channel.

---

## 🔍 Reconnaissance & Vulnerability Analysis

- Target Connection: `https://75bfb01f-a303-40e2-9c54-34395710b322.172.31.102.101.nip.io/`
- Category: `Misc`
- Key observations:
  - Challenge prompt: "The Han River Bridge Never Looked Better Than After Someone Hid Bits in Its Red Channel."
  - Featured print at `/prints/han-river-bridge` provides download of `/gallery.png` (600x400 RGB PNG).
  - Least significant bits (LSB) of the Red channel store secret data starting from pixel (0,0) in row-major order.
  - The first 32 bits encode the length of the payload in bytes as a 32-bit big-endian unsigned integer (42 bytes).
  - The next 336 bits (42 * 8) encode the ASCII characters of the flag.

---

## 💻 Exploitation Strategy & PoC

Exploit script is located at [`../solver/solve.py`](../solver/solve.py).

```bash
python3 ../solver/solve.py
```

---

## 🚩 Flag

- Status: `- [x] Solved`
- Flag: `flag{7b0264a0-c89b-4b33-a90a-8435349e7615}`
