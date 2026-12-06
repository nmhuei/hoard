# wintertime 2  ·  Crypto · 1000 pts

## Challenge

**Remote:** `https://github.com/ctf-mt/maltactf-2025-quals/tree/master/crypto/wintertime`

Mom can we have [Wintertime](https://github.com/ctf-mt/maltactf-2025-quals/tree/master/crypto/wintertime)?



No. We have [Wintertime](https://github.com/ctf-mt/maltactf-2025-quals/tree/master/crypto/wintertime) at home.



[Wintertime](https://github.com/ctf-mt/maltactf-2025-quals/tree/master/crypto/wintertime) at home:



PS: The encryption algorithm used is loosely based off of [POKÉ: A Compact and Efficient PKE from Higher-dimensional Isogenies](https://eprint.iacr.org/2024/624).

## Handout

- `dist-wintertime2.zip`

## Analysis

- `hint=(X_A,Y_A)` and public key entries `(delta*X_A, delta*Y_A)` leak `delta` with a `5^18` pairing DLP; recovered `delta = 185651987408`.
- The x-only 2-power public key leaks `deg*(A-deg) mod 4A` via the Weil-pairing determinant. A 2-adic quadratic lift gives two valid `deg` candidates.
- Using `deg`, the ciphertext points define the usual POKÉ-style product-isogeny decrypt kernel `((-deg*P2_B,P2_AB), (-deg*Q2_B,Q2_AB))`; the first candidate decrypts to the recorded flag.
- **[2026-06-30] SOLVED locally — flag derived from handout, platform-accept pending.** Dimension-2 isogeny attack (Castryck–Decru / Kani style): recover the secret degree-`d` isogeny via `EllipticProductIsogeny` over the auxiliary torsion data in the handout, evaluate it on the challenge points, rebuild the XOR keystream, and decrypt the static ciphertext → `grey{th1s_1s_why_y0u_must_MASK_y0ur_valu3s!}` (handout-only, no remote needed). **Self-verified** via fresh-container rerun + nonce-gate marker (`solve/attempt-codex-01`). **Blocker:** CTFd (`ctfd.nusgreyhats.org`) is returning **HTTP 502** — cannot submit for the platform verdict right now. Flag held as candidate (`meta.flag` set, status stays `solving`); autosubmit will confirm once the board recovers.
