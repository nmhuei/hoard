# Crypto Challenge 7

| Property | Value |
| :--- | :--- |
| **Category** | `Crypto` |
| **Points** | `300` |
| **Solves** | 0 |
| **Tags** | `difficulty:medium` |

## 📝 Description

The Handshake Politely Explains Whether Your Padding Passed Inspection, Every Single Time.


## 📦 Files & Resources

*No file attachments associated with this challenge.*

## 🚩 Flag & Solution

- [x] Solved

```
flag{e4941fef-efb6-46d4-883c-c440133c20b0}
```

### Writeup / Notes

- **Vulnerability**: Bleichenbacher PKCS#1 v1.5 padding oracle attack (Crypto 1998).
- **Oracle**: `/api/handshake/decrypt` verified whether recovered plaintext began with `0x00 0x02` ($2B \le m < 3B$).
- **Method**:
  - Paced requests with 10ms sleep to stay within the service rate limits.
  - Explored valid candidate bands for $r \ge 1$ in Step 2.a, found $s_1$, then rapidly narrowed intervals with Step 2.c.
  - Successfully recovered pre-master-secret plaintext in 10,421 queries.
  - Extracted flag: `flag{e4941fef-efb6-46d4-883c-c440133c20b0}`.
