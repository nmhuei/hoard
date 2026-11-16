# Writeup: SPI TPM

| Property | Value |
| :--- | :--- |
| **Category** | `pwn` |
| **Points** | `371` |
| **Author** | `giver` |
| **Solves** | `6` |

---

## 📝 Challenge Overview

Want a hardware cryptographic device to help you manage keys and perform data encryption/decryption securely?
Try our new TPM device over SPI. Fortunately, it has been integrated into Linux platforms!

ncat spi-tpm-pwn.chal.hitconctf.com 1337

[spi-tpm-pwn-db1d27f883a2e5e8.tar.gz](https://ctf2026attach.hitconctf.com/d72ad1da709d0aca3b881f11a651420a/spi-tpm-pwn-db1d27f883a2e5e8.tar.gz)

---

## 🔍 Reconnaissance & Vulnerability Analysis

- Target Connection: `ncat spi-tpm-pwn.chal.hitconctf.com 1337`
- Category: `pwn`
- Key observations & vulnerability hypothesis:
  *(Document reverse engineering, source code review, or protocol analysis here)*

---

## 💻 Exploitation Strategy & PoC

Exploit script is located at [`../solver/solve.py`](../solver/solve.py).

```bash
python3 ../solver/solve.py
```

---

## 🚩 Flag

- Status: `- [ ] Solved`
- Flag: `FLAG{...}`
