# Writeup: King Admin

| Property | Value |
| :--- | :--- |
| **Category** | `web` |
| **Points** | `155` |
| **Author** | `dsantl` |
| **Solves** | `56` |

---

## 📝 Challenge Overview

The Royal Chancery is preparing a new digital credential for the King. Leave
a welcome notice, then summon the royal attendant to open the credential
collection page.

The treasury accepts only credentials belonging to a royal administrator. The
credential is issued through FortID and can be collected with the FortID
wallet app for Android or iOS.

Can you obtain the administrator credential and enter the treasury?


---

## 🔍 Reconnaissance & Vulnerability Analysis

- Target Connection: `-`
- Category: `web`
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
