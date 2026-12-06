# Crypto Challenge 1

| Property | Value |
| :--- | :--- |
| **Category** | `Crypto` |
| **Points** | `100` |
| **Solves** | 1 |
| **Tags** | `difficulty:easy` |

## 📝 Description

End-to-end encryption, a very public compliance export, and an admin who keeps putting secrets in the archive.


## 📦 Files & Resources

*No file attachments associated with this challenge.*

## 🚩 Flag & Solution

- [x] Solved

```
flag{d15e2566-9ebb-465f-ac12-d011a65e7697}
```

### Writeup / Notes

AES-CTR keystream reuse across messages in session 2026-04-15. Used chosen plaintext via `/api/send` to recover keystream, decrypting admin message seq 2 in `/api/log` to retrieve the flag.
