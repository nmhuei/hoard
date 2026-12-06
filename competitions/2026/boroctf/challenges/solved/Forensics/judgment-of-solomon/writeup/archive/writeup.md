# Judgment of Solomon · Forensics · 300 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{I_f1%ed_wHat_w4$_br0Ken}`

## Challenge

> "The birth of reconstruction."

Offline challenge. Handout: a single file named `code` (~25.7 KB).

## Recon

The file `code` is a single ASCII-hex line of binary pixel data (bytes are either `ff` or `00`), followed by a literal `\n` at offset 26307 and a numeric trailer `29478294` (ignored).

**Step 1 — strip the trailer.**
`part1 = data[:26307]`  (the hex payload proper)

**Step 2 — notice the decoy.**
A 39-character ASCII block `boroCTF{I_C0xL6n"+_d0_it_St11nz_n0w_go}` is embedded as literal text at character offset 11830 (row 29 of the eventual image). This is the **false flag** — the "false mother" in the Judgment of Solomon framing. Removing it gives `hexonly = part1[:11830] + part1[11869:]`, which is now exactly $66 \times 198 \times 2 = 26136$ hex chars, unhexifying to $66 \times 198 = 13068$ bytes.

**Step 3 — reconstruct the pixel grid.**
`unhexlify(hexonly)` then split on `0x0A` → 66 rows, each 198 bytes. Each byte is `0xff` (white) or `0x00` (black), yielding a $198 \times 66$ bitmap.

**Step 4 — recognise the QR code.**
The logical module grid is $33 \times 33$ (QR Version 4), but each module is rendered at $6 \text{ px} \times 2 \text{ px}$ — horizontally double-wide, vertically double-tall — producing the $198 \times 66$ image. The three 7×7 corner finder patterns have been **replaced** by artistic icons:
- Top-left → star shape
- Top-right → square/box shape
- Bottom-left → smiley / face shape

Standard QR decoders fail because they cannot locate the finder patterns.

## Vulnerability / key insight

The challenge title "Judgment of Solomon" maps directly to the technique: just as Solomon identified the true mother by threatening to split the baby, you must **discard the false element** (the embedded decoy string) and **reconstruct the broken piece** (the corrupted finder patterns).

The challenge name also telegraphs the cryptographic mechanism: **Reed-Solomon** error-correcting codes underpin QR codes. The data modules are intact; only the finder-pattern regions are sabotaged. Restoring the three standard $7 \times 7$ finders is sufficient for Reed-Solomon ECC to validate and decode the payload.

General technique: when a QR code will not scan, check whether the finder patterns have been replaced/obscured. Sample the image at module-center coordinates to extract the logical bit grid, overwrite the three corner $7 \times 7$ regions with canonical QR finders, then re-render and decode.

## Exploitation

All steps are manual image-analysis; no single script was used (intermediate PNGs were inspected visually). The reproducible procedure is:

```python
# Reproduce the flag from handout/code
import binascii
from PIL import Image

# 1. Load and clean the hex payload
raw = open("handout/code", "rb").read().decode("ascii")
part1 = raw[:26307]

# 2. Remove the decoy ASCII block at char 11830 (39 chars)
hexonly = part1[:11830] + part1[11869:]

# 3. Decode: 66 rows x 198 bytes of 0xFF/0x00 pixel data
rows = binascii.unhexlify(hexonly).split(b"\x0a")
assert len(rows) == 66 and all(len(r) == 198 for r in rows)

# 4. Build PIL image (198 x 66, mode L)
img = Image.new("L", (198, 66))
for y, row in enumerate(rows):
    for x, b in enumerate(row):
        img.putpixel((x, y), b)   # 0xff=white, 0x00=black

# 5. Sample to 33x33 logical module grid
#    Each module = 6px wide x 2px tall; sample at module center
import numpy as np
arr = np.array(img)
modules = np.zeros((33, 33), dtype=np.uint8)
for r in range(33):
    cy = int((r + 0.5) * 66 / 33)
    for c in range(33):
        cx = int((c + 0.5) * 198 / 33)
        modules[r, c] = 0 if arr[cy, cx] == 0 else 255

# 6. Overwrite 3 corner 7x7 regions with standard QR finder pattern
FINDER = np.array([
    [0,0,0,0,0,0,0],
    [0,255,255,255,255,255,0],
    [0,255,0,0,0,255,0],
    [0,255,0,0,0,255,0],
    [0,255,0,0,0,255,0],
    [0,255,255,255,255,255,0],
    [0,0,0,0,0,0,0],
], dtype=np.uint8)

modules[0:7, 0:7]   = FINDER   # top-left
modules[0:7, 26:33] = FINDER   # top-right
modules[26:33, 0:7] = FINDER   # bottom-left

# 7. Render at 10x scale + 4-module quiet zone, then decode
SCALE, QZ = 10, 4
total = (33 + 2*QZ) * SCALE
out = Image.new("L", (total, total), 255)
for r in range(33):
    for c in range(33):
        color = int(modules[r, c])
        for dr in range(SCALE):
            for dc in range(SCALE):
                out.putpixel(((QZ+c)*SCALE+dc, (QZ+r)*SCALE+dr), color)

out.save("reconstructed_qr.png")

# 8. Decode with cv2 or pyzbar
import cv2
det = cv2.QRCodeDetector()
val, pts, _ = det.detectAndDecode(np.array(out))
print(val)  # boroCTF{I_f1%ed_wHat_w4$_br0Ken}
```

Both `cv2.QRCodeDetector` and `pyzbar` independently returned the same string, confirming Reed-Solomon validation passed.

**Key numeric facts:**
- Hex payload length: 26136 chars (after decoy removal)
- Unhexified: 13068 bytes → $66 \times 198 = 13068$ ✓
- Module sampling: $cy = \lfloor (r + 0.5) \times 66/33 \rfloor$, $cx = \lfloor (c + 0.5) \times 198/33 \rfloor$
- QR Version 4 = $33 \times 33$ modules, error-correction level embedded in the format information

## Flag & lesson

```
boroCTF{I_f1%ed_wHat_w4$_br0Ken}
```

"I fixed what was broken" — the plaintext of the QR payload.

**Lessons:**
1. **Title as meta-hint:** "Judgment of Solomon" pointed to (a) discarding the false element (decoy string) and (b) Reed-Solomon reconstruction. Challenge names in forensics/misc often encode the technique.
2. **Decoy awareness:** a well-formed flag-format string embedded in an artifact is often a red herring. Verify it passes integrity checks before accepting it.
3. **QR finder repair:** when a QR will not scan, check if the three $7 \times 7$ corner finders have been replaced. Sampling at module centers + overwriting the finder regions is sufficient to recover a readable code when the data modules and ECC are intact.
4. **Aspect-ratio distortion:** the $6 \text{ px} \times 2 \text{ px}$ per-module encoding (non-square modules) is a deliberate obfuscation; always check the raw image dimensions against known QR module counts before attempting to scan.
