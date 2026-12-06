# Writeup: vulcreator

| Property | Value |
| :--- | :--- |
| **Category** | `👼` |
| **Points** | `500` |
| **Author** | `Angelboy & TwinkleStar03` |
| **Solves** | `1` |

---

## 📝 Challenge Overview

I think I've created a very secure driver! It shouldn't have any vulnerabilities.

This challenge is running on Windows 11 26H2 (10.0.26300.9711)
You will have 10 exploit attempt, please visit [VulCreator Portal](http://vulcreator.chal.hitconctf.com/) for more information!

[vulcreator-30d635992f10f47b.tar.gz](https://ctf2026attach.hitconctf.com/adc4c170031018c29706f548d9f6b524/vulcreator-30d635992f10f47b.tar.gz)

---

## 🔍 Reconnaissance & Vulnerability Analysis

- Target Connection: `http://vulcreator.chal.hitconctf.com/`
- Category: `👼`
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
