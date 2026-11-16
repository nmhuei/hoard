# Misc Challenge 1

| Property | Value |
| :--- | :--- |
| **Category** | `Misc` |
| **Points** | `96` |
| **Solves** | 6 |
| **Tags** | `difficulty:easy` |

## 📝 Description

The Han River Bridge Never Looked Better Than After Someone Hid Bits in Its Red Channel.


## 📦 Files & Resources

*No file attachments associated with this challenge.*

## 🚩 Flag & Solution

- [x] Solved

```
flag{7b0264a0-c89b-4b33-a90a-8435349e7615}
```

### Writeup / Notes

The flag is embedded in the least significant bit (LSB) of the Red channel of `/gallery.png` in row-major order.
The first 32 bits store the payload length as a 32-bit big-endian integer (42 bytes), followed by the flag bytes encoded MSB-first.

