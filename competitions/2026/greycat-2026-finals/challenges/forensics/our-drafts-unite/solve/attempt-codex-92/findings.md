---
model: gpt-5.5
approach: symmetric-crypto decryption lane: treat recovered draft1 / low-3 residual streams as ciphertext and derive external keys from draft2 plus challenge/theme material; standard ciphers only, no pixel-stego decode or plain self-XOR
outcome: stuck - no self-verified flag; standard symmetric-cipher external-key lane produced no exact header or flag hits
phase: complete
---

## Notes

- Created fresh Codex attempt `attempt-codex-92`.
- Copied read-only recovered inputs from `solve/attempt-codex-88/inputs/` into this attempt's `inputs/`.
- Implemented and ran `decrypt_sweep.py`: broad prefix sweep over draft1 raw/channel/planar ciphertext candidates, low-3 residual packed streams, cross-unite ciphertext variants, and keys derived from draft2 file bytes, draft2 pixels, direct draft2 chunks, draft1 reverse-key hashes, and theme passphrases. It tested `990220` decrypted prefixes. The broad anomaly filter produced `7851` rows and `300` promoted files, but `analyze_hits.py` showed these were random in-prefix magic collisions / low-entropy artifacts; exact `grey{...}` hits were zero.
- Implemented `strict_header_sweep.py`, but stopped it after it exceeded the useful runtime bound because it attempted a full 64 KiB Cartesian product. It is retained as an artifact showing the over-broad variant that was narrowed.
- Implemented `strict_fast_oracle.py`, then stopped it after it also remained too broad for the machine. It is retained as the intermediate narrowed design.
- Implemented and ran `final_reduced_oracle.py`: focused exact-header and flag oracle on the primary ciphertext candidates (`draft1_rgb_raw`, `draft1_rgb_planar`, packed residual/xor low-3 streams, and cross-unite ciphertext variants) with strongest draft2/theme keys. Result: `45360` exact-header decryptions and `25200` focused `grey{}` scans, `0` hits.
- Buffer facts from `outputs/setup_summary.json`: `draft1_rgb_raw` length `786432`, channel raw length `262144`, `draft1_rgb_planar` length `786432`, residual symbol bytes length `3149568`, packed residual 3-bit streams length `1181088`; all listed primary candidates are AES-block-aligned.
- Negative conclusion for this lane: no AES ECB/CBC/CTR/GCM, ChaCha20, Salsa20, RC4, or external-key repeating-XOR combination in the tested draft2/theme key pool decrypted draft1/residual/cross-unite buffers to a PNG/ZIP/gzip/BZip/PDF/RIFF header or `grey{...}` prefix/early plaintext.
