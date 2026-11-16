# Writeup: Pwn Challenge 8

| Property | Value |
| :--- | :--- |
| **Category** | `Pwn` |
| **Points** | `300` |
| **Author** | `-` |
| **Solves** | `0` |

---

## 📝 Challenge Overview

Diagnostic Pipeline Whose 24-Byte Trailer Is Just Big Enough to Hand You the Crown, Provided You Also Uploaded the Palace.

---

## 🔍 Reconnaissance & Vulnerability Analysis

- Target Connection: `nc 172.31.102.101 10026`
- Banner leaks: `libc.system` address and `operator_blob @ 0x4040a0`.
- Commands available:
  - `config`: Uploads up to 512 bytes into `operator_blob`.
  - `ping`: Prompts for a diagnostic message line, then prompts for a 24-byte diagnostic trailer.
- Vulnerability:
  - The 24-byte trailer buffer on the stack provides an exact 24-byte write overflowing saved RBP and saved RIP.
  - Calling the crown ceremony function (`0x401243`) prints the flag.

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

