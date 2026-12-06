# Analysis: Crypto Challenge 5 (Trikey KMS - Håstad's Broadcast Attack)

## 1. Challenge Overview
- **Category**: Crypto
- **Challenge ID**: 116
- **Name**: Crypto Challenge 5
- **Points**: 300
- **Service Name**: Trikey KMS
- **Description**: *"The KMS Announces the Bounty to Three Partners, and Only Encrypts It Three Times."*
- **Live Endpoint**: `https://b3557888-13e1-46ec-bb08-4a3cce927c7b.172.31.102.101.nip.io/`

## 2. Reconnaissance & Architecture
- The service acts as a Key Management Service ("Trikey KMS") broadcasting a bounty payload to 3 university partners:
  1. HUTECH (Partner 0)
  2. DN-University (Partner 1)
  3. FPT-University (Partner 2)
- Each partner exposes an API endpoint returning RSA public parameters and ciphertext:
  - `GET /api/broadcast/0` -> `{c: "0x...", n: "0x...", partner: "HUTECH"}`
  - `GET /api/broadcast/1` -> `{c: "0x...", n: "0x...", partner: "DN-University"}`
  - `GET /api/broadcast/2` -> `{c: "0x...", n: "0x...", partner: "FPT-University"}`
- Crucial observations:
  - Encryption exponent $e = 3$ is shared across all partners.
  - Moduli $n_0, n_1, n_2$ are pairwise coprime 1024-bit RSA moduli.
  - The payload $m$ is encrypted independently under each key without randomized padding (or identical fixed format):
    $$c_i \equiv m^3 \pmod{n_i} \quad \text{for } i \in \{0, 1, 2\}$$
  - The wire payload size is 96 bytes (768 bits).

## 3. Cryptographic Attack Model: Håstad's Broadcast Attack
Since the same message $m$ is encrypted $k = 3$ times with public exponent $e = 3$ under moduli $n_0, n_1, n_2$:
1. Using the Chinese Remainder Theorem (CRT), find $C$ such that:
   $$C \equiv c_i \pmod{n_i} \quad \text{for } i \in \{0, 1, 2\}$$
   with $N = n_0 \cdot n_1 \cdot n_2 \approx 2^{3070}$.
2. Because the message length is 96 bytes (768 bits):
   $$m < 2^{768} < \min(n_0, n_1, n_2)$$
   $$m^3 < 2^{2304} \ll N \approx 2^{3070}$$
3. Therefore:
   $$C = m^3 \quad (\text{strictly in } \mathbb{Z})$$
4. We can directly compute the integer cube root of $C$:
   $$m = \lfloor C^{1/3} \rfloor$$
   and verify $m^3 = C$.

## 4. Attack Execution & Decryption
1. Fetch $(c_0, n_0), (c_1, n_1), (c_2, n_2)$ from the broadcast endpoints.
2. Apply standard CRT:
   - $M_i = N / n_i$
   - $y_i = M_i^{-1} \pmod{n_i}$
   - $C = \sum_{i=0}^2 c_i M_i y_i \pmod{N}$
3. Integer cube root via binary search yielded exact match $m^3 == C$.
4. Converting integer $m$ to 96 big-endian bytes:
   ```
   b'flag{c1ef87c8-15c6-4d18-b67a-6a72455b743a}|-broadcast-KMS-1.0|2150d4f920af203bb76fc740748befa5de'
   ```

## 5. Result
- **Flag**: `flag{c1ef87c8-15c6-4d18-b67a-6a72455b743a}`
