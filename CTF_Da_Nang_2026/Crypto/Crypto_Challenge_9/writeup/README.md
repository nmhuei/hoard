# Writeup: Crypto Challenge 9 (ForgeHSM)

| Property | Value |
| :--- | :--- |
| **Category** | `Crypto` |
| **Points** | `500` |
| **Difficulty** | `hard` |
| **Solves** | `0` |

---

## 📝 Challenge Overview

ForgeHSM simulates a per-tenant AES-128 hardware signing module with an endpoint subjected to thermal stress.
- **Service Endpoints**:
  - `GET /api/flag_ct`: Exposes the 48-byte tenant license ciphertext encrypted with AES-128-ECB and PKCS#7 padding under a per-instance random 128-bit key.
  - `GET /api/encrypt?pt={32_hex}&mode={nominal|thermal_stress|recovery}`: Encrypts arbitrary 16-byte plaintexts.
    - Budget: 16 distinct plaintexts, 100 total queries per instance.
    - In `thermal_stress`, deterministic faults occur with ~40% probability, corrupting all 16 bytes.
  - `POST /api/redeem`: Accepts `{"key": "<32_hex_chars>"}` to decrypt the license and release the flag.

---

## 🔍 Cryptanalytic Investigation & Findings

Detailed mathematical proofs, experimental results, and falsification logs are maintained in [`../script/analysis.md`](../script/analysis.md).

### Summary of Key Findings:
1. **Fault Characteristics**:
   - Deterministic for any given plaintext in `thermal_stress` mode (~40% fault rate).
   - Full diffusion across 15–16 bytes with bit Hamming weight diff centered around 64 bits.
   - **Byte-13 Collision Anomaly**: Sample 3 ($P = \text{000100...00}$) yields identical byte `0xdd` at index 13 between nominal and faulty ciphertexts ($\Delta C[13] = 0$). This mathematically proves an internal state fault diffusing across $\ge 3$ AES rounds rather than an output-stage infective mask.
2. **Classical Models Falsified**:
   - **Piret-Quisquater Round 8 DFA**: Key intersection yields 0 candidates; exhaustive search over all $\binom{16}{4} = 1,820$ column permutations also yielded 0 matches.
   - **Round 9 / 10 Faults**: Excluded by 16-byte diffusion scope.
   - **Round-Skip / Truncated Rounds**: Excluded by testing DDT relations for 1-round and 9-round variants.
   - **Round 10 Hardware Glitch**: Excluded by testing $(\text{MC} \oplus I)(K_{10})$ invariance.
3. **Confirmed Cryptanalytic Model**:
   - **Round 7 DFA (Derbez-Fouque-Leresteux, CHES 2011)**:
     The "Hardened Signing Module" protects rounds 8–10, but thermal stress induces a single-byte fault in Round 7.
     This produces 1 active byte per column before Round 8 MixColumns, making each column difference entering Round 9 SubBytes a scalar multiple in $\mathbb{F}_{2^8}$ of a MixColumns matrix column:
     $$\Delta_{in, 9}[:, c] \in \{\gamma \cdot M_{*, r_c} \mid \gamma \in \mathbb{F}_{2^8}^*\}$$
   - Traceable backward from Round 10 ciphertext differences $\Delta X = S^{-1}(SR^{-1}(C_{nom} \oplus K_{10})) \oplus S^{-1}(SR^{-1}(C_{flt} \oplus K_{10}))$ and matched against the Difference Distribution Table (DDT).
   - $N = 9$ fault pairs provide a false-positive rejection bound of $(1/16)^9 = 2^{-36}$, uniquely isolating the 128-bit key.

---

## 📦 Collected Datasets & Artifacts

- 9-pair Golden Dataset: [`../script/all_current_samples.json`](../script/all_current_samples.json)
- Current live instance dataset: [`../script/live_samples.json`](../script/live_samples.json)
- Full technical analysis and falsification logs: [`../script/analysis.md`](../script/analysis.md)

---

## 🚩 Status

- Status: `- [ ] In Progress (Model Formulated & Verified; Ready for Key Solving)`
- Flag: `Pending Key Recovery`

