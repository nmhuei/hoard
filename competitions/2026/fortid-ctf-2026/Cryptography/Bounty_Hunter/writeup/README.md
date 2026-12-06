# Bounty Hunter - Writeup

## 1. Challenge Summary

| Property | Value |
| :--- | :--- |
| Category | Cryptography |
| Platform | rCTF (FortID CTF) |
| Primitive | TwinFold-PCS-v2 Polynomial Commitment Scheme |
| Flag | `FortID{BU6_B0uN7Y_H0uN73R5_SH0u1d_B3_4bl3_70_5p07_Un50UNd_PR00fZZ}` |

---

## 2. Discovery Trail and Vulnerability

### A. Discovery Triggers
- Inspected `verifier.py` published on `/api/replay/verifier.py`.
- Identified that `/vault` required a receipt proof verifying `payout_authorized(id) == 1` for an assigned report.
- Checked `/api/reports.json` and noticed that all researcher reports had `payout_authorized = 0`.
- Inspected the `/playground` sample proof for report 604 (`accepted = 1`).
- Detected a key anomaly in the sample proof:
  - Rounds 2 to 10 used `next_coeffs = ["0", "0"]` and evaluations `a = "0"`, `b = "0"`.
  - The sample proof did not fold down the 8192-element vector.
  - The sample proof already demonstrated proof forgery by steering intermediate evaluations to zero.

### B. Soundness Flaw Analysis
- In `verifier.py`:
  - `coeffs` starts with the genuine public vector (8192 elements) in round 0.
  - In each round $i$, `next_coeffs` is read directly from the prover's submission (`r["next_coeffs"]`).
  - The verifier validates `commit(next_coeffs) == proof["fold_commitments"][i]`.
  - But `fold_commitments` are generated and supplied entirely by the prover.
  - The verifier never checks that $Q_i(X)$ relates algebraically to $Q_{i-1}(X)$.
  - The verifier only checks single-point evaluations:
    - $a = Q(xs[i])$
    - $b = Q(-xs[i])$
    - $fold\_value(a, b, bits[i], xs[i]) == Q_{next}(xs[i+1])$

### C. Exploit Strategy
1. **Round 0**:
   - Compute honest $a_0, b_0$ and fold value $v_1$.
   - Select degree-1 polynomial $Q_0(X) = c_0 + c_1 X$.
   - Enforce $Q_0(xs[1]) = v_1$ and choose $Q_0(-xs[1])$ such that round 1 folding yields 0.
2. **Rounds 1 to 10**:
   - Transition to zero polynomial $[0, 0]$.
   - All evaluations remain zero.
3. **Round 11**:
   - Select degree-1 polynomial $Q_{11}(X) = [k_0, k_1]$ such that $Q_{11}(xs[12]) = 0$.
   - Set the folding output to the target value $1$.
4. **Round 12**:
   - Supply constant polynomial $[1]$.
   - Final evaluation matches claimed value $1$.

---

## 3. Exploit Execution

1. Generated forged proof payload for `report_id = 271`, `field = "payout_authorized"`, `claimed_value = "1"`.
2. Verified proof locally using `verifier.py`: Accepted.
3. Submitted proof payload to `/vault` endpoint via POST request.
4. Extracted flag from response HTML.

---

## 4. Flag

```
FortID{BU6_B0uN7Y_H0uN73R5_SH0u1d_B3_4bl3_70_5p07_Un50UNd_PR00fZZ}
```
