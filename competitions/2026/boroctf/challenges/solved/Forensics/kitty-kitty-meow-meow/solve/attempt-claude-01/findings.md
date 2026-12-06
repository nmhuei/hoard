---
model: claude-opus-4-8[1m]
approach: data appended after JPEG EOI marker — strings/hex tail reveals plaintext flag past \xFF\xD9
outcome: solved — flag boroCTF{f0r3nsic_@nalysis#}; solved inline (no script captured)
---

## Notes

- `meow.jpg` (168.8 KB) — valid JPEG, Exif "OLYMPUS DIGITAL CAMERA", 960x720.
- `strings meow.jpg | grep boroCTF` -> immediate plaintext hit.
- Flag is appended after the JPEG end-of-image marker \xFF\xD9: EOI at offset 0x2a2fb, trailing bytes `boroCTF{f0r3nsic_@nalysis#}\n` at 0x2a2fd (image itself intact).
- T0 triage — no decoding/stego/LSB needed. Lesson: always check past the container terminator (JPEG \xFF\xD9, PNG IEND); file/strings/binwalk first.
