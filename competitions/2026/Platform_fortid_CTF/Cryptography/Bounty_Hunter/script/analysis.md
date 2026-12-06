# Cryptographic Analysis: Bounty Hunter

## 1. Challenge Architecture

| Parameter | Specification |
| :--- | :--- |
| Scheme | TwinFold-PCS-v2 (polynomial commitment folding) |
| Finite Field | Prime $P = 35182531786822156541290684230036086178800502148536840364113258180206318266211$ |
| Hypercube Dimensions | 13 variables ($2^{13} = 8192$ elements) |
| Report ID Bits | 11 bits ($0 \le \text{id} < 2048$) |
| Column Bits | 2 bits (4 fields: duplicate, accepted, critical, payout_authorized) |
| Target Objective | Prove `payout_authorized(id) == 1` for an assigned report |

---

## 2. Soundness Vulnerability

1. In standard folding schemes (e.g., FRI), each round halves the polynomial degree.
2. The `verifier.py` code checks evaluation commitments against prover-supplied `fold_commitments`.
3. The verifier does NOT enforce the true algebraic folding relationship:
   $$Q_i(X^2) = \frac{Q_{i-1}(X) \pm Q_{i-1}(-X)}{2 \text{ or } 2X}$$
4. The prover supplies arbitrary coefficient lists `next_coeffs` in each round.
5. The only constraints are:
   - $Q_{i-1}(xs[i]) == a_i$
   - $Q_{i-1}(-xs[i]) == b_i$
   - $fold\_value(a_i, b_i, bits[i], xs[i]) == Q_i(xs[i+1])$
6. By injecting degree-1 polynomials $Q(X) = c_0 + c_1 X$, the prover controls both $a$ and $b$ evaluations.

---

## 3. Exploit Construction

| Round | Input State | Action | Next State |
| :--- | :--- | :--- | :--- |
| 0 | Genuine vector evaluations $(a_0, b_0)$ | Compute $v_1$. Set $Q_0(X)$ to zero the fold output. | $v_2 = 0$ |
| 1 | $a_1 = v_1$, $b_1 = \mp v_1$ | Folding outputs 0. Supply $Q_1(X) = [0, 0]$. | $v_3 = 0$ |
| 2..10 | Zero polynomial $[0, 0]$ | Maintain $a=0, b=0, \text{fold}=0$. Supply $[0, 0]$. | $v_{i+1} = 0$ |
| 11 | Zero evaluations $(0, 0)$ | Construct $Q_{11}(X) = [k_0, k_1]$ to reach target claimed value. | $v_{12} = 0$ |
| 12 | Linear evaluation $(0, 2 \cdot claimed)$ | Fold evaluates directly to target value $1$. | Target value $1$ |
| Final | Constant polynomial $[claimed]$ | Verifier evaluates $Q(xs[-1]) == claimed$. | Accepted |

---

## 4. Verification Result

- Local verification: Passed.
- Remote API verification (`/api/proof/verify`): Passed.
- Live vault payout submission (`/vault`): Returned flag `FortID{BU6_B0uN7Y_H0uN73R5_SH0u1d_B3_4bl3_70_5p07_Un50UNd_PR00fZZ}`.
