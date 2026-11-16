# Technical Analysis - Crypto Challenge 8

## 1. Vulnerability Overview
The remote service implements an API signing mechanism:
$$\text{sig} = \text{SHA-256}(\text{secret} \parallel q)$$
where $q$ is a query string (e.g. `user=guest`).
- The signing endpoint `/api/sign?q=...` rejects any query containing `admin=` (`403 {"error":"signing service refuses admin-shaped queries"}`).
- The admin endpoint `/api/admin?q=...&sig=...` checks if $q$ contains `admin=1` and verifies that `sig` equals $\text{SHA-256}(\text{secret} \parallel q)$.

Because SHA-256 uses the Merkle–Damgård construction and secret-prefix MAC rather than HMAC, knowledge of $\text{SHA-256}(\text{secret} \parallel q)$ and the total message length allows an attacker to compute $\text{SHA-256}(\text{secret} \parallel q \parallel \text{pad} \parallel \text{extra})$ without knowing the secret.

## 2. Mathematical Reduction & Attack Plan
1. Send `GET /api/sign?q=user=guest` to obtain a valid signature $S$.
2. For candidate key lengths $L \in [1, 64]$:
   - Compute padding for total length $L + \text{len}(q)$.
   - Reconstruct intermediate hash state $(h_0, \dots, h_7)$ from $S$.
   - Compute forged signature on appended `&admin=1`.
   - URL-encode the forged query bytes `q + pad + &admin=1`.
   - Submit `GET /api/admin?q=<encoded>&sig=<forged_sig>`.
   - When the key length matches (found at $L=16$), the server returns the flag.

## 3. Results
- **Secret Length**: 16 bytes
- **Flag**: `flag{da3eda72-08aa-435d-9e32-44efd5f75808}`
