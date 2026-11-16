# Writeup: Reverse Challenge 9

| Property | Value |
| :--- | :--- |
| **Category** | `Reverse` |
| **Points** | `500` |
| **Author** | `-` |
| **Solves** | `1` |

---

## 📝 Challenge Overview

license_probe doesn't trust every machine. In the wrong environment, it exits silently before activation ever begins.

Figure out what the binary is looking for, make it believe your system is trustworthy, and complete the remote activation challenge to retrieve the flag.

---

## 🔍 Reconnaissance & Vulnerability Analysis

- Target Connection: `-`
- Category: `Reverse`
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

- Status: `- [x] Solved`
- Flag: `FLAG{...}`
