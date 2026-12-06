# Writeup: Everything Left Open

| Property | Value |
| :--- | :--- |
| **Category** | `Forensics` |
| **Points** | `67` |
| **Author** | `-` |
| **Solves** | `401` |

---

## 📝 Challenge Overview

You've got no idea what you've gotten yourself into, Gumshoe. You think this is just a quick little peak at some secrets, collect a payday, and move on with your life, huh? Well, we'll just see about that. Could be this is just the first step. Better wise up, flatfoot.

A hotel security officer bagged a laptop a guest walked away from —
still unlocked, browser open, data entered mid-form. It was zipped up by an outside IT consulting firm the hotel retained, how it's in your hands. There a flag in that session, but you might want to pay attention to the details, just in case.

---

## 🔍 Reconnaissance & Vulnerability Analysis

- Target Connection: `/challenges/everything-left-open/`
- Category: `Forensics`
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

- Status: `- [x] Solved (official portal accepted)`
- Flag: `POCTF{109.930.UTUGJY6HIJEMNBWD.PP6ZAXWG2A37XCCZH7ZDPDDUDY}`
