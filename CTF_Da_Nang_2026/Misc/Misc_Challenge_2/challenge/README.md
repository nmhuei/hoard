# Misc Challenge 2

| Property | Value |
| :--- | :--- |
| **Category** | `Misc` |
| **Points** | `100` |
| **Solves** | 1 |
| **Tags** | `difficulty:easy` |

## 📝 Description

The Charred Fragment Insists It Can Still Tell You Something, If You Learn to Listen.


## 📦 Files & Resources

- `challenge/damaged.png` (360x360 PNG)

## 🚩 Flag & Solution

- [x] Solved

```
flag{dc633afc-02a3-4710-b4eb-31e1f2794d45}
```

### Writeup / Notes

1. The challenge presents a damaged QR code (`damaged.png`) from a simulated AI lab fire forensic case.
2. The image is 360x360 pixels with 8x8 pixel modules and 4 modules of quiet zone border, corresponding to QR Code Version 5 (37x37 modules).
3. Decoding the format information shows Error Correction Level H (~30% recovery capability) and Mask 2.
4. Version 5-H consists of 4 Reed-Solomon blocks with 22 error correction codewords each (allowing up to 11 byte errors or 22 erasures per block).
5. While rows 17-32 around the center/bottom-right are burnt out (~18% damage), all finder patterns, timing patterns, format info, and alignment patterns remain intact.
6. The damaged codewords (~6 bytes per block) are well within the Reed-Solomon Level H correction limit. Running a standard QR reader (`cv2.QRCodeDetector`) directly recovers the original payload: `flag{dc633afc-02a3-4710-b4eb-31e1f2794d45}`.
