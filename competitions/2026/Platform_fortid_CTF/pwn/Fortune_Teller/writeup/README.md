# Writeup: Fortune Teller

| Property | Value |
| :--- | :--- |
| **Category** | `pwn` |
| **Points** | `112` |
| **Author** | `ipaljak` |
| **Solves** | `212` |

---

## 📝 Challenge Overview

The oracle will answer any question 🔮, you might even get blessed with a flag...

---

## 🔍 Reconnaissance & Vulnerability Analysis

- Target Connection: `fortune-teller-73efca456617.inst15.ctf.fortid.com:1337`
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

- Status: `- [x] Solved`
- Flag: `FLAG{...}`
