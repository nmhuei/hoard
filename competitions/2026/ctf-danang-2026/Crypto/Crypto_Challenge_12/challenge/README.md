# Crypto Challenge 12

| Property | Value |
| :--- | :--- |
| **Category** | `Crypto` |
| **Points** | `500` |
| **Solves** | 1 |
| **Tags** | `difficulty:hard` |

## 📝 Description

NacreDH Upgraded Every Lock To 2048 Bits And Let The Compatibility Desk Keep The Master Key.


## 📦 Files & Resources

- `params.txt`: Public parameters ($p_{comp}, p_{lic}, g_{lic}$)
- `session.bin`: Binary session capture (NDH2 format)
- `protocol.txt`: Wire-format and exporter documentation
- `flag.enc`: Encrypted licence ciphertext

## 🚩 Flag & Solution

- [x] Solved

```
flag{4ec2c1ea-651e-47a3-9913-1e2aaa81888c}
```

### Writeup / Notes

Detailed analysis in [`script/analysis.md`](script/analysis.md).
Solver script at [`solver/solve.py`](solver/solve.py).
