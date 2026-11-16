# Crypto Challenge 2

| Property | Value |
| :--- | :--- |
| **Category** | `Crypto` |
| **Points** | `100` |
| **Solves** | 2 |
| **Tags** | `difficulty:easy` |

## 📝 Description

The Gateway's Tokens Are Cryptographically Secure Because Its README Confidently Says So.


## 📦 Files & Resources

- Remote Container Endpoint: `https://1f560b40-32f2-4cb1-936e-6e5e7f359ace.172.31.102.101.nip.io/`

## 🚩 Flag & Solution

- [x] Solved

```
flag{ce3ace36-11ae-46f6-baf2-fef5cf2d5100}
```

### Writeup / Notes

1. The service (NeuroPay Credit Gateway) generates 16-character alphanumeric tokens using Python's `random` module:
   ```python
   random.seed(timestamp)
   token = "".join(random.choices(string.ascii_letters + string.digits, k=16))
   ```
2. The endpoint `/api/stats` publicly reports the container startup time `started_at` (`1789787351`).
3. The dashboard explicitly notes that the admin token was minted at container startup.
4. Seeding `random.seed(1789787351)` deterministically reproduces the admin token: `uSOKWoOkjZIw6YMF`.
5. Sending `POST /api/admin/flag` with `{"token": "uSOKWoOkjZIw6YMF"}` authorizes the request and yields the flag:
   `flag{ce3ace36-11ae-46f6-baf2-fef5cf2d5100}`.
