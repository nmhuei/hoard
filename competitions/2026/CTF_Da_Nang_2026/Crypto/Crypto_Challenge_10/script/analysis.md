# Analysis & Solution Writeup: Crypto Challenge 10 (FirmSign)

## 1. Challenge Overview
- **Name:** Crypto Challenge 10 (FirmSign)
- **Points:** 500
- **Category:** Crypto
- **Target Remote:** `https://b59af5a1-8023-45de-b739-25301dbe0206.172.31.102.101.nip.io/`
- **Description:** `FirmSign Bought A Secure Enclave. It Zeroes Five Extra Bits For Consistency.`

## 2. Vulnerability & Cryptanalysis
The web service implements a firmware signing oracle using ECDSA over `secp256k1`.
The enclave introduces a deliberate flaw in nonce generation: it forces the 5 Least Significant Bits (LSBs) of nonce $k$ to be zero ($k \equiv 0 \pmod{32}$).

In ECDSA:
$$s \equiv k^{-1}(z + r \cdot d) \pmod n$$
where $n$ is the secp256k1 group order:
$$n = \text{0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141}$$

Since $k = 32 \cdot k'$ for integer $k'$, where $0 < k' < n / 32 \approx 2^{251}$:
$$32 k' \equiv s^{-1} z + s^{-1} r d \pmod n$$

Multiplying both sides by $32^{-1} \pmod n$:
$$k' \equiv (32^{-1} s^{-1} z) + (32^{-1} s^{-1} r) d \pmod n$$
Let:
- $t'_i = (32^{-1} s_i^{-1} r_i) \pmod n$
- $u'_i = (32^{-1} s_i^{-1} z_i) \pmod n$

Then:
$$k'_i \equiv t'_i d + u'_i \pmod n$$
with $0 < k'_i < 2^{251}$.
This transforms an LSB bias into an equivalent Most Significant Bit (MSB) Hidden Number Problem (HNP).

## 3. Lattice Reduction (BKZ / CVP)
Using $m = 70$ signatures, we eliminate $d$ using equation 0:
$$d \equiv (t'_0)^{-1} (k'_0 - u'_0) \pmod n$$
Substituting into equation $i$ ($1 \le i \le m-1$):
$$k'_i - T_i k'_0 \equiv U_i \pmod n$$
Centering $k'_i$ around $\Delta = 2^{250}$:
Let $k'_i = \Delta + x_i$, $|x_i| \le \Delta$.
We construct an integer basis matrix $M$ of size $(m+1) \times (m+1)$:
$$\begin{pmatrix}
n & 0 & \dots & 0 & 0 \\
0 & n & \dots & 0 & 0 \\
\vdots & \vdots & \ddots & \vdots & \vdots \\
T_1 & T_2 & \dots & 1 & 0 \\
C_1 & C_2 & \dots & 0 & \Delta
\end{pmatrix}$$
Running BKZ with block size 20 over the integer lattice reduces in under 1 second (0.97s) and yields the exact private key:
$$d = \text{0x861703bb1a85403b21e1de7e663e5413037197b1af96fc2a6cffaa636fc4dcaf}$$

## 4. Exploitation
Using $d$, we forge an ECDSA signature $(r, s)$ for the restricted message string `release_flag_v1`:
POSTing $(r, s)$ to `/api/redeem` yields the flag.

## 5. Flag
```
flag{e4194937-e78f-4e90-b313-17b800d0aa7f}
```
