# Crypto Challenge 3

| Property | Value |
| :--- | :--- |
| **Category** | `Crypto` |
| **Points** | `100` |
| **Solves** | 0 |
| **Tags** | `difficulty:easy` |

## 📝 Description

The Auth Service Would Very Much Like to Tell You Exactly What Was Wrong With Your Cookie.


## 📦 Files & Resources

- Remote Container Endpoint: `https://dd726fd7-f7df-430d-b254-d1f0053f8e4e.172.31.102.101.nip.io/`

## 🚩 Flag & Solution

- [x] Solved

```
flag{350b7f92-8ebc-449a-8584-0fed5309f80b}
```

### Writeup / Notes

1. The service (VinAI Sessions Auth v2) validates session cookies encrypted with AES-CBC-128 and PKCS7 padding (`IV || CT` in hex).
2. The endpoint `/api/login` differentiates between:
   - `HTTP 400 Bad Request: {"error": "invalid padding"}` (padding oracle)
   - `HTTP 401 Unauthorized: {"error": "invalid credentials"}` (padding valid, but credentials invalid)
3. Using this padding oracle side-channel, we iteratively recover the intermediate block $D_K(C_i)$ byte by byte for all 6 ciphertext blocks from `/api/admin/cookie`.
4. Decrypting the complete admin cookie yields:
   ```json
   {"user":"audit-service","role":"flag{350b7f92-8ebc-449a-8584-0fed5309f80b}","exp":4102444800}
   ```
5. Flag: `flag{350b7f92-8ebc-449a-8584-0fed5309f80b}`.
