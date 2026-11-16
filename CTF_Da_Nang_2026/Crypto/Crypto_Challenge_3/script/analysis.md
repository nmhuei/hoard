# Analysis: Crypto Challenge 3 (VinAI Sessions Padding Oracle)

## 1. Challenge Overview
- **Category**: Crypto
- **Challenge ID**: 91
- **Service Name**: VinAI Sessions (Auth v2)
- **Instance URL**: `https://dd726fd7-f7df-430d-b254-d1f0053f8e4e.172.31.102.101.nip.io/`

## 2. Reconnaissance & Oracle Detection
- The service issues session cookies formatted as `IV (16 bytes) || Ciphertext (N * 16 bytes)` in hex.
- The cipher mode is explicitly documented as **AES-CBC-128** with **PKCS7** padding.
- Key API endpoints:
  - `GET /api/whoami`: Returns public sample guest cookie.
  - `GET /api/admin/cookie`: Returns encrypted admin cookie (112 bytes = 16 bytes IV + 6 blocks).
  - `POST /api/login`: Validates submitted cookie:
    - HTTP 400 `{"error": "invalid padding"}`: PKCS#7 padding validation failed.
    - HTTP 401 `{"error": "invalid credentials"}`: PKCS#7 padding was valid, but decoded credentials did not authorize access.
    - HTTP 200 `{"authorized": true, ...}`: Valid admin session.

## 3. Cryptographic Attack Model
- The difference between HTTP 400 (bad padding) and HTTP 401 (good padding, invalid credentials) forms an ideal **Padding Oracle**.
- For each 16-byte block $C_i$ with preceding block $C_{i-1}$ (or IV):
  $$P_i[j] = D_K(C_i)[j] \oplus C_{i-1}[j]$$
- By crafting a custom prefix block $R$ where trailing bytes are adjusted to target a padding byte value $\text{pad} = 16 - j$:
  $$R[k] = D_K(C_i)[k] \oplus \text{pad} \quad (k > j)$$
  we test candidate values $g \in [0, 255]$ for $R[j]$.
- When the oracle returns non-400 (padding valid):
  $$D_K(C_i)[j] = g \oplus \text{pad}$$
  $$P_i[j] = D_K(C_i)[j] \oplus C_{i-1}[j]$$
- To prevent false positives at $j = 15$ ($\text{pad} = 1$), byte $R[14]$ is toggled to ensure the padding length was genuinely 1.
- Candidate guesses were prioritized by common ASCII/JSON characters to minimize total queries.

## 4. Decryption Results
Decryption of the 6 ciphertext blocks from `/api/admin/cookie`:
- Block 1: `b'{"user":"audit-s'`
- Block 2: `b'ervice","role":"'`
- Block 3: `b'flag{350b7f92-8e'`
- Block 4: `b'bc-449a-8584-0fe'`
- Block 5: `b'd5309f80b}","exp'`
- Block 6: `b'":4102444800}\x03\x03\x03'`

Full Decrypted JSON:
```json
{"user":"audit-service","role":"flag{350b7f92-8ebc-449a-8584-0fed5309f80b}","exp":4102444800}
```

Flag: `flag{350b7f92-8ebc-449a-8584-0fed5309f80b}`
