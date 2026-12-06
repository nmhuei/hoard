# Writeup: Pwn Challenge 1

| Property | Value |
| :--- | :--- |
| **Category** | `Pwn` |
| **Points** | `98` |
| **Author** | `-` |
| **Solves** | `5` |

---

## 📝 Challenge Overview

The Logging Daemon Faithfully Preserves Your Message Bytes, in the Places They Belong and a Few They Don't.

---

## 🔍 Reconnaissance & Vulnerability Analysis

- Target Connection: `nc 172.31.102.101 10157`
- Category: `Pwn`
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
