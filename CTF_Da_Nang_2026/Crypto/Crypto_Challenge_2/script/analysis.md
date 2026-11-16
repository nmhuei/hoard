# Analysis: Crypto Challenge 2 (NeuroPay Gateway PRNG)

## 1. Challenge Overview
- **Category**: Crypto
- **Challenge ID**: 90
- **Service Name**: NeuroPay Credit Gateway v2.7.1
- **Instance URL**: `https://1f560b40-32f2-4cb1-936e-6e5e7f359ace.172.31.102.101.nip.io/`

## 2. Reconnaissance & Architecture
- Web Interface:
  - `/` (Dashboard): Logs `uptime_s`, `started_at` (1789787351), and mentions: *"Admin tokens are minted at container startup and used only by the audit tooling."*
  - `/credits`: Lists tiers (including internal `audit` tier).
  - `/console`: UI with client-side functions `mint()`, `stats()`, `submitAdmin()`.
  - `/api/token`: Mints a regular token, returning `{"minted_at": <int>, "token": "<16-char string>"}`.
  - `/api/stats`: Returns JSON containing `{"service": "NeuroPay -- AI Inference Credits", "started_at": 1789787351, "uptime_s": ..., "version": "2.7.1"}`.
  - `/api/admin/flag`: `POST {"token": "..."}` returns flag if token matches the admin token.

## 3. Cryptographic Weakness Analysis
- **Token Generation**:
  - Sample from `/api/token`:
    - `minted_at`: 1789787536
    - `token`: `pE0eSC2N1XbDy3k8`
  - Hypothesis testing: Python's `random.seed(minted_at)` using `random.choices(string.ascii_letters + string.digits, k=16)`:
    - `random.seed(1789787536)` produced exactly `pE0eSC2N1XbDy3k8`!
  - The implementation re-seeds the Mersenne Twister PRNG before minting each token using the integer Unix timestamp:
    ```python
    random.seed(timestamp)
    token = "".join(random.choices(string.ascii_letters + string.digits, k=16))
    ```
- **Admin Token Derivation**:
  - Admin token was minted at startup: `started_at = 1789787351`.
  - Setting `random.seed(1789787351)` generates the admin token: `uSOKWoOkjZIw6YMF`.

## 4. Exploitation & Verification
- POSTing `{"token": "uSOKWoOkjZIw6YMF"}` to `/api/admin/flag`:
  ```json
  {
    "authorized": true,
    "flag": "flag{ce3ace36-11ae-46f6-baf2-fef5cf2d5100}"
  }
  ```
- Recovered Flag: `flag{ce3ace36-11ae-46f6-baf2-fef5cf2d5100}`
