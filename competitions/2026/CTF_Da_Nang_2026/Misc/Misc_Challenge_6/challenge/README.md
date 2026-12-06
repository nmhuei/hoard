# Misc Challenge 6

| Property | Value |
| :--- | :--- |
| **Category** | `Misc` |
| **Points** | `300` |
| **Solves** | 2 |
| **Tags** | `difficulty:medium` |

## 📝 Description

The Vault Trusts the AI Oracle, and the AI Oracle Trusts Whatever the Public Data Feed Whispers.


## 📦 Files & Resources

*No file attachments associated with this challenge.*

## 🚩 Flag & Solution

- [x] Solved

```
flag{df2fcb4a-9334-4596-b956-2d2757d51b51}
```

### Writeup / Notes

- Identified OLS price oracle projecting price at $t_{\text{latest}} + 60\text{s}$.
- Vault triggers payout when projection escapes the $[20, 250]$ band.
- Pushed an adversarial data sample ($p = 9000.0$) via `POST /api/data/submit` within the allowed $[-1000, 10000]$ range.
- Waited 0.6s cooling period and claimed the arbitrage payout via `POST /api/vault/claim`.
- Reusable solver located at `solver/solve.py`.

