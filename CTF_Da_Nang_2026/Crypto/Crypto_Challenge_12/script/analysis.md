# NacreDH Analysis (Crypto Challenge 12)

## 1. Challenge Overview
- **Name:** Crypto Challenge 12 (NacreDH)
- **ID:** 136 (500 pts)
- **Category:** Crypto
- **Description:** *"NacreDH Upgraded Every Lock To 2048 Bits And Let The Compatibility Desk Keep The Master Key."*

## 2. Mathematical Vulnerability Analysis
The target implements a Diffie-Hellman broker with two profiles:
1. `compatibility`: Uses a custom 2048-bit prime modulus $p_{comp}$.
2. `licence`: Uses standard RFC 3526 MODP 2048-bit Group 14 ($p_{lic}, g=2$).

### 2.1 Smooth Modulus Factorization
Analyzing $p_{comp} - 1$:
$$p_{comp} - 1 = 2^{1477} \times 3^6 \times 101^2 \times 103^2 \times \dots \times 283^2 \times 593149$$
The prime factors of $p_{comp} - 1$ are completely smooth, with the largest odd prime factor being merely 593,149.

### 2.2 Compatibility Profile Structure
Each compatibility record uses a base whose order is composed of small primes:
- **Profile 2 (Comp 0):** Order $= 2^8 \times 3^6 \times \prod_{q \in [229, 283]} q^2$ (210 bits).
- **Profile 1 (Comp 1):** Order $= 2^8 \times 3^6 \times \prod_{q \in [163, 227]} q^2$ (200 bits).
- **Profile 0 (Comp 2):** Order $= 2^8 \times 3^6 \times \prod_{q \in [101, 157]} q^2$ (185 bits).

The odd prime factors are pairwise disjoint across the three compatibility profiles.

### 2.3 Exponent Recovery via Pohlig-Hellman + CRT
Each record exposes:
$$y_i \equiv \text{base}_i^{\text{scale}_i \cdot k + \text{offset}_i} \pmod{p_{comp}}$$
Using Pohlig-Hellman on each prime power $q^e$:
1. Project $\text{base}_i$ and $y_i$ by raising to $N_i / q^e$.
2. Compute discrete log $E \pmod{q^e}$.
3. Solve $\text{scale}_i \cdot k \equiv E - \text{offset}_i \pmod{q^e}$.
4. Combine congruences via Chinese Remainder Theorem (CRT).

Total CRT modulus capacity: $M > 2^{557}$.
Since $k$ is a 512-bit word ($k < 2^{512}$), $k$ is uniquely and unconditionally recovered over the integers:
$$k = \text{0xae305acd0f20f1e4d70be3e043b611c056e7f15403a7d7ec93610ae213a63854f3a4845f935e8dffe998f5eebebac45b07bea8a9acefecdd73472640ee49027e}$$

### 2.4 Licence Decryption
Verification confirms $g_{lic}^k \equiv \text{srv\_pub} \pmod{p_{lic}}$.
Shared secret:
$$S \equiv (\text{cli\_pub})^k \pmod{p_{lic}}$$
Following RFC 5869:
- $\text{IKM} = S\text{.to\_bytes}(256, \text{"big"})$
- $\text{salt} = \text{exporter\_salt}$
- $\text{info} = \text{b"nacredh/v2/licence"} + \text{SHA256}(\text{session.bin})$
- $\text{key} = \text{HKDF-SHA256}(\text{IKM}, 32, \text{salt}, \text{info})$

Decrypting `flag.enc` using AES-256-GCM with associated data $\text{SHA256}(\text{session.bin})$ recovers the flag:
`flag{4ec2c1ea-651e-47a3-9913-1e2aaa81888c}`
