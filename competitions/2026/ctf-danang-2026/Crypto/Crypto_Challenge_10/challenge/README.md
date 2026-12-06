# Crypto Challenge 10

| Property | Value |
| :--- | :--- |
| **Category** | `Crypto` |
| **Points** | `500` |
| **Solves** | 0 |
| **Tags** | `difficulty:hard` |

## 📝 Description

FirmSign Bought A Secure Enclave. It Zeroes Five Extra Bits For Consistency.


## 📦 Files & Resources

*No file attachments associated with this challenge.*

## 🚩 Flag & Solution

- [x] Solved

```
flag{e4194937-e78f-4e90-b313-17b800d0aa7f}
```

### Writeup / Notes

- **Primitive:** ECDSA over `secp256k1`.
- **Vulnerability:** 5 LSBs of nonce $k$ are zeroed ($k \equiv 0 \pmod{32}$).
- **Technique:** Multiplied by $32^{-1} \pmod n$ to map LSB bias to MSB Hidden Number Problem (HNP). Centered around $2^{250}$ and reduced with BKZ (block size 20) in 0.97s.
- **Key:** `d = 0x861703bb1a85403b21e1de7e663e5413037197b1af96fc2a6cffaa636fc4dcaf`
- **Flag Redemption:** Forged signature over `release_flag_v1` and submitted to `/api/redeem`.
- **Details:** See [`script/analysis.md`](script/analysis.md) and [`solver/solve.py`](solver/solve.py).
