# Misc Challenge 5

| Property | Value |
| :--- | :--- |
| **Category** | `Misc` |
| **Points** | `300` |
| **Solves** | 0 |
| **Tags** | `difficulty:medium` |

## 📝 Description

The Model Ships With a Watermark You Are Encouraged to Verify, One Averaged Logprob at a Time.


## 📦 Files & Resources

*No file attachments associated with this challenge.*

## 🚩 Flag & Solution

- [x] Solved

```
flag{dcea5f83-6477-4027-b99d-534}
```

### Writeup / Notes

- Queried `/api/completions` across all 32 probes (`probe:0` to `probe:31`).
- Averaged top-8 token logprobs (sample size K=45-50) against midpoint threshold `mid = -1.75` (between `hi = -0.3` and `lo = -3.2`).
- Reconstructed 256 watermark bits into 32 ASCII characters: `flag{dcea5f83-6477-4027-b99d-534`.
- Reusable solver located at `solver/solve.py`.

