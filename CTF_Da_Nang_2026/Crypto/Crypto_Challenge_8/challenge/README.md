# Crypto Challenge 8

| Property | Value |
| :--- | :--- |
| **Category** | `Crypto` |
| **Points** | `300` |
| **Solves** | 0 |
| **Tags** | `difficulty:medium` |

## 📝 Description

The Signer Guards Every Query It Willingly Signs, and Signs Every Query You Extend for It.


## 📦 Files & Resources

*No file attachments associated with this challenge.*

## 🚩 Flag & Solution

- [x] Solved

```
flag{da3eda72-08aa-435d-9e32-44efd5f75808}
```

### Writeup / Notes

- **Vulnerability**: Merkle–Damgård Hash Length Extension on SHA-256 naive secret-prefix MAC `SHA-256(secret || query)`.
- **Target**:
  - `/api/sign?q=user=guest`: Leaks base valid signature.
  - `/api/admin?q=...&sig=...`: Verifies query and signature.
- **Exploitation**:
  - Brute-forced secret key length $L \in [1, 64]$.
  - Formed forged payload `user=guest + pad + &admin=1`.
  - Matched key length at $L = 16$.
  - Extracted flag: `flag{da3eda72-08aa-435d-9e32-44efd5f75808}`.
