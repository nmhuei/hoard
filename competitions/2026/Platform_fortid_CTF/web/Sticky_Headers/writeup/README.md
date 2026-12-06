# Writeup: Sticky Headers

| Property | Value |
| :--- | :--- |
| **Category** | `web` |
| **Points** | `153` |
| **Author** | `dsantl` |
| **Solves** | `58` |

---

## 📝 Challenge Overview

The Sticky Sweets ordering service is protected by a delivery gateway. The
public shop is available to everyone, but the staff template preview is meant
to remain private. 🍬

The gateway supports an older courier protocol for compatibility. Somewhere in
the staff workflow, a secret recipe is waiting to be recovered.

Legend says that whoever steals the recipe will become famous, rich, and the
unofficial ruler of every candy shop in town. The current owner claims this is
“completely ridiculous” while nervously guarding the staff portal.

Can you find the recipe before the next delivery leaves?

The recipe is stored in a file named `recipe.txt` somewhere on the staff system.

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

- Status: `- [ ] Solved`
- Flag: `FLAG{...}`
