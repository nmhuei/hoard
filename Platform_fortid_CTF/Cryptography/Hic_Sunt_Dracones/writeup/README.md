# Writeup: Hic Sunt Dracones

| Property | Value |
| :--- | :--- |
| **Category** | `Cryptography` |
| **Points** | `111` |
| **Author** | `ipaljak` |
| **Solves** | `228` |

---

## 1. Challenge Overview

The challenge implements an encryption system based on dragon curve rendering (`Dragon-Crypto`) and Koblitz elliptic curve encoding.
The service generates 78 points on an elliptic curve over $GF(p)$ representing the flag characters.
It renders each point with a headless turtle across a dragon curve path.

---

## 2. Vulnerability Analysis

1. **State Preservation Bug**:
   - `HeadlessTurtle` sets position `(x, y)` at each point.
   - It fails to reset the turtle heading.
   - The dragon curve generator performs an exact turn cycle of $90^\circ$ per point.

2. **Orthogonal Displacement Symmetry**:
   - For even point indices ($i = 0, 2, 4, \dots$), net horizontal displacement $\Delta x = 0$.
   - The reported x-coordinate equals the raw plaintext x-coordinate:
     $$x_{\text{end}, i} = x_{\text{start}, i}$$
   - For odd point indices ($i = 1, 3, 5, \dots$), net vertical displacement $\Delta y = 0$.
   - The horizontal displacements alternate cleanly:
     $$\Delta x_{i} = +D \cdot \text{size} \quad (i \equiv 1 \pmod 4)$$
     $$\Delta x_{i} = -D \cdot \text{size} \quad (i \equiv 3 \pmod 4)$$

3. **Koblitz Parameter Extraction**:
   - Each character $m = \text{ord}(c)$ maps to $x = m \cdot 20 + j$ with $1 \le j < 20$.
   - The known flag prefix `FortID{` reveals the scale factor and shift constant.
   - Computing $x // 20$ immediately recovers every character.

---

## 3. Flag Recovery

The solver reconstructs the 78 characters in `output.txt` by removing the alternating displacement:

```bash
python3 solver/solve.py
```

```text
[+] Flag: FortID{1f_D0n_Knu7h_H4s_1t_0n_th3_W4ll_Th3n_17_Mu57_B3_G00d_F0r_Crypt0_r1ght?}
```
