# Writeup: SPI TPM Free Trial

| Property | Value |
| :--- | :--- |
| **Category** | `reverse,crypto` |
| **Points** | `211` |
| **Author** | `giver` |
| **Solves** | `55` |

---

## 📝 Challenge Overview

Want a hardware cryptographic device to help you manage keys and perform data encryption/decryption securely?
Try our new TPM device over SPI. Start your free trial from our managed cloud-hosted service.

ncat spi-tpm-rev.chal.hitconctf.com 1337

[spi-tpm-rev-e15a21887cc92581.tar.gz](https://ctf2026attach.hitconctf.com/654627eea204ea708368d11d316e6555/spi-tpm-rev-e15a21887cc92581.tar.gz)

---

## 🔍 Reconnaissance & Vulnerability Analysis

- Target Connection: `ncat spi-tpm-rev.chal.hitconctf.com 1337`
- Category: `reverse,crypto`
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
