# Analysis for Crypto Challenge 7: Chronon TLS-lite

## Service Overview
- Service: Chronon TLS-lite handshake service
- Architecture: Web API simulating TLS RSA-PKCS#1 v1.5 pre-master-secret exchange.
- Key parameters:
  - Modulus $n$: 1024-bit RSA modulus
  - Public exponent $e$: 65537
  - Key size: 128 bytes
  - Bound $B = 2^{8(k-2)} = 2^{1008}$
- Target Ciphertext $c$: Provided via `GET /api/handshake/target`
- Decrypt Oracle: `POST /api/handshake/decrypt` with JSON payload `{"c": "<hex>"}`
  - Returns `{"conformant": bool, "reason": str}`
  - Probing revealed that `conformant: true` is returned if and only if the decrypted 128-byte block begins with `0x00 0x02`.
  - Conformance condition: $2B \le m \pmod n < 3B$.

## Vulnerability & Recovery Strategy
- Classic Bleichenbacher PKCS#1 v1.5 padding oracle attack (Crypto 1998, "Chosen Ciphertext Attacks Against Protocols Based on the RSA Encryption Standard PKCS #1").
- Rate-limiting / Pacer:
  - The server employs a 5ms pacer between decryption calls.
  - Paced requests with 10-12ms sleep achieve ~50 queries/second reliably with 0 errors.
- Optimization:
  - In Step 2a, rather than naively checking all $s \ge n / (3B)$, we skip impossible gaps by iterating over multiplier $r \ge 1$ and only checking $s \in [\lceil (2B + rn) / (3B-1) \rceil, \lfloor (3B - 1 + rn) / (2B) \rfloor]$.
  - For $r=1$: $s \in [17535, 26302]$ (8,768 candidates).
  - For $r=2$: $s \in [35070, 52604]$ (17,535 candidates).
  - Skipping gaps between intervals saves >50% unnecessary queries in Step 2a.
  - In Step 2c, single-interval narrowing converges exponentially fast (only 1-3 queries per iteration).
- Checkpointing:
  - The solver persists state to `script/state.json` after finding $s_1$ and on every interval update to ensure continuity.
