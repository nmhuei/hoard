# Analysis: Misc Challenge 2 (Recovered Fragments)

## Overview
- **Challenge**: Misc Challenge 2
- **Category**: Misc / Forensics
- **Target File**: `challenge/damaged.png`
- **Instance URL**: `https://7bb59683-660b-4b41-b22c-fdce1d91ed27.172.31.102.101.nip.io/`

## Artifact Inspection
- Dimensions: `360 x 360` pixels, monochrome PNG.
- Module geometry:
  - Quiet zone: 32 pixels on each border (4 modules).
  - Active barcode: 296 x 296 pixels (37 x 37 modules, exactly 8 pixels per module).
  - QR Code Version: **Version 5** (Formula: $17 + 4 \times 5 = 37$).

## Format Information & Error Correction
- Format strings:
  - Top-left: `001110011100111`
  - Bottom-left / Top-right: `001110011100111`
  - Unmasked with `0x5412` (`101010000010010`):
    - Format data: `10 010`
    - Error Correction Level: `10` -> **Level H** (~30% error recovery).
    - Mask Pattern: `010` -> **Mask 2** (`col % 3 == 0`).
    - BCH(15, 5) remainder: `0011110101` (verified 100% match).

## Reed-Solomon Block Structure (Version 5-H)
- 4 interleaved Reed-Solomon blocks:
  - Block 0: 33 total codewords, 11 data codewords (22 EC codewords).
  - Block 1: 33 total codewords, 11 data codewords (22 EC codewords).
  - Block 2: 34 total codewords, 12 data codewords (22 EC codewords).
  - Block 3: 34 total codewords, 12 data codewords (22 EC codewords).
- Total: 46 data codewords, 88 error correction codewords (134 codewords total).
- Error Correction Capacity per block:
  - Up to 11 unknown byte errors, or up to 22 known erasures ($2e + s \le 22$).

## Damage Analysis
- Damage footprint: A charred/erased region spanning rows 17–32, columns ~17–31 (~18% of the modules).
- Critical structural patterns intact:
  - All 3 finder patterns (top-left, top-right, bottom-left) and separators are undamaged.
  - Horizontal and vertical timing patterns (row 6 and col 6) are intact.
  - Both format information strips are intact.
  - Alignment pattern at (30, 30) is intact.
- The damaged area affects ~6 codewords per block, which is well below the 11-error / 22-erasure capacity of Level H Reed-Solomon coding.
- Standard QR Reed-Solomon decoders (such as OpenCV's `QRCodeDetector`) can directly reconstruct the original data bytes.

## Flag Recovery
- Decoded Payload: `flag{dc633afc-02a3-4710-b4eb-31e1f2794d45}`
