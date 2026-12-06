# Judgment of Solomon — Forensics — 300 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{I_f1%ed_wHat_w4$_br0Ken}`

## 1. Solve script

`solve/` — manual image-analysis; see `writeup/submission/solve/README.md`. The reproduction script is embedded in the archive writeup.

## 2. TL;DR — vuln + how to solve (≤100 words)

The handout file `code` is a hex-encoded $198 \times 66$ monochrome bitmap of a QR Version 4 ($33 \times 33$ modules, $6 \text{ px} \times 2 \text{ px}$ each). Two corruptions: (1) a decoy flag string is spliced into the hex stream at row 29; (2) the three corner finder patterns are replaced with artistic icons, blocking standard decoders. Solution: strip the decoy, sample the image at module centers to recover the $33 \times 33$ bit grid, overwrite the three $7 \times 7$ corner regions with canonical QR finders, rescale with quiet zone, and decode — Reed-Solomon ECC reconstructs the payload.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~2 attempts, ~30–40 min total (first attempt fell for the decoy; second attempt identified the QR structure and repaired finders).

## 4. Steering / particular prompts (chain of thought)

Attempt 1: treated the embedded ASCII block as the flag — rejected (illegal characters, garbled leet). Attempt 2: title "Judgment of Solomon" re-read as "discard the false one + Reed-Solomon reconstruction". Identified non-square pixel aspect ratio, sampled to module grid, recognised icon-replaced finders, applied standard $7 \times 7$ finder overwrite, decoded with both cv2 and pyzbar for cross-validation.
