# Writeup: DESBox

| Property | Value |
| :--- | :--- |
| **Category** | `Cryptography` |
| **Points** | `121` |
| **Author** | `ipaljak` |
| **Solves** | `130` |

---

## 📝 Challenge Overview

The challenge presents a simulated DOS shell `DESBox` running `KEYB.COM`. The system loads two 24-byte keys, encrypts `FLAG.BIN` under Key A, and allows debugging arbitrary ciphertext decryption under Key B.

---

## 🔍 Vulnerability Analysis

1. **Permutation Neutralization:**
   - The key loading routine randomly shuffles input key bytes before XORing with a secret resident table:
     ```python
     def load_key(user_key):
         key = xor(permute(user_key), MASK)
         return DES3.adjust_key_parity(key)
     ```
   - When `user_key` consists of 24 identical bytes `c * 24`, any permutation produces the exact same byte string: `permute(c * 24) == c * 24`.
   - The permutation randomness is neutralized with 100% certainty: `load_key(c * 24) == adjust_parity(MASK ^ (c * 24))`.

2. **Cross-Invocation Key Reuse Attack:**
   - In Round 1, invoke `KEYB`:
     - Provide `Key A1 = 0x00 * 24`, `Key B1 = 0x02 * 24`.
     - Constraints pass (`key_a != key_b`, differing sorted effective byte multisets, not mutual complements).
     - Server outputs `C_flag = E_{Key A1}(FLAG)`.
   - In Round 2, invoke `KEYB` again in the same session:
     - Provide `Key A2 = 0x04 * 24`, `Key B2 = 0x00 * 24`.
     - Constraints pass (`Key A2 != Key B2`).
     - Crucially, `Key B2` in Round 2 is `adjust_parity(MASK ^ (0x00 * 24))`, which is **identical** to `Key A1` in Round 1!
     - Feed `ct = C_flag` into the `Debug ciphertext` prompt.
     - Server decrypts with `Key B2`:
       $$D_{Key B2}(C_{flag}) = D_{Key A1}(E_{Key A1}(FLAG)) = FLAG$$

---

## 💻 Exploitation

Exploit script: [`../solver/solve.py`](../solver/solve.py)

```bash
python3 solver/solve.py
```

Output:
```
[+] FLAG FOUND: FortID{C0MPl1m3N75_0N_3Xp1017iN6_C0mP13ment5!!1}
```

---

## 🚩 Flag

`FortID{C0MPl1m3N75_0N_3Xp1017iN6_C0mP13ment5!!1}`
