# Crypto Challenge 6

| Property | Value |
| :--- | :--- |
| **Category** | `Crypto` |
| **Points** | `300` |
| **Solves** | 0 |
| **Tags** | `difficulty:medium` |

## 📝 Description

The Q1 Audit Left Two Canaries in the Signer's Whitelist, Sharing a Little More Than a Prefix.


## 📦 Files & Resources

*No file attachments associated with this challenge.*

## 🚩 Flag & Solution

- [x] Solved

```
flag{b35d9b94-7c37-4e7d-8f86-1a06834908cc}
```

### Writeup / Notes

- Identified DSA-2048 signing service refusing direct signatures on `release_flag.pkg`.
- The two whitelisted canary messages from `/audit` produce signatures with identical `r`, revealing secret nonce reuse ($k_1 = k_2$).
- Solved $k = (H(m_1) - H(m_2)) / (s_1 - s_2) \bmod q$ and recovered private key $x = (s_1 k - H(m_1)) / r_1 \bmod q$.
- Verified $g^x \equiv y \pmod p$, then forged valid DSA signature for `release_flag.pkg`.
- Submitted forged signature to `/api/release` and obtained the flag.
- Reusable solver located at `solver/solve.py`.

