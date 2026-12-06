# Crypto Challenge 6: Chronon Signer (DSA Nonce Reuse Attack)

## 1. Challenge Overview
- **Name:** Crypto Challenge 6 (ID: 117)
- **Category:** Crypto
- **Points:** 300
- **Platform:** CTFd Whale dynamic container (`Chronon Signer`)
- **Instance URL:** `https://dc4183c3-d033-480b-902a-f804aabf4c72.172.31.102.101.nip.io/`

## 2. Vulnerability Analysis
The target is a code-signing web service using FIPS 186-4 DSA with parameters:
- Modulus $p$ (2048-bit prime)
- Subgroup order $q$ (224-bit prime)
- Generator $g$
- Public key $y = g^x \bmod p$

The release channel requires a valid signature $(r, s)$ on message `m = "release_flag.pkg"`, which the `/api/sign` endpoint refuses to sign directly.

However, the Q1 audit page (`/audit`) exposes two whitelist canary messages:
- $m_1$: `chronon_audit_canary_92604c2f8d7ae815::TAG=a-84b021d8db2d589b119032355128171c`
- $m_2$: `chronon_audit_canary_92604c2f8d7ae815::TAG=b-dca1254c4a90f40bf7b4ca0389e1b3a9`

When signatures are requested for $m_1$ and $m_2$, the returned values $(r_1, s_1)$ and $(r_2, s_2)$ exhibit:
$$r_1 = r_2$$
In DSA, $r = (g^k \bmod p) \bmod q$. Identical $r$ values imply identical per-message secret nonce $k$.

## 3. Mathematical Recovery
In DSA:
$$s_1 \equiv k^{-1} (H(m_1) + x \cdot r) \pmod q$$
$$s_2 \equiv k^{-1} (H(m_2) + x \cdot r) \pmod q$$

Subtracting the two relations eliminates $x$:
$$s_1 - s_2 \equiv k^{-1} (H(m_1) - H(m_2)) \pmod q$$
$$\implies k \equiv \frac{H(m_1) - H(m_2)}{s_1 - s_2} \pmod q$$

Once $k$ is known, private key $x$ is computed as:
$$x \equiv r^{-1} (s_1 \cdot k - H(m_1)) \pmod q$$

We verified $g^x \equiv y \pmod p$ to confirm the exact private key:
- $x = \text{0x3062deb1e77a1e938299d5632852c9c69fb7bc5fa5c5077dddb3ae8f}$

## 4. Exploitation
With private key $x$, we forged a valid signature on $m = \text{"release\_flag.pkg"}$:
1. Sample random nonce $k_{\text{new}} \in [1, q-1]$.
2. Compute $r_{\text{new}} = (g^{k_{\text{new}}} \bmod p) \bmod q$.
3. Compute $s_{\text{new}} = k_{\text{new}}^{-1} (H(m) + x \cdot r_{\text{new}}) \pmod q$.
4. Submit $(r_{\text{new}}, s_{\text{new}})$ to `/api/release`.
5. Received flag: `flag{b35d9b94-7c37-4e7d-8f86-1a06834908cc}`.
