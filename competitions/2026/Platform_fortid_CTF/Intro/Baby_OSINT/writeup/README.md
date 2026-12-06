# Writeup: Baby OSINT

| Property | Value |
| :--- | :--- |
| **Category** | `Intro` |
| **Points** | `290` |
| **Author** | `laragrr, ipaljak` |
| **Solves** | `14` |

---

## 📝 Challenge Overview

Answer these questions to become an honorary Purger:

1. What is the exact official name of the event in the image?
2. Which food festival was taking place in Zagreb on the same date?
3. [This video](https://www.tiktok.com/@anci26.7_/video/7542843600665644290) shows our mayor attempting to ride one of the newly introduced public bikes. Which day of the week has the largest average number of rides?
4. What was the highest number of those bikes recorded at one location at the same time?

Flag format:

`FortID{q1:q2:q3:q4}`

For each answer:

- use lowercase English letters
- replace spaces with underscores
- omit punctuation and special characters

Example:

`FortID{barrakud_croatia:inmusic_festival:day:8856}`

---

## 🔍 Reconnaissance & Vulnerability Analysis

- Target Connection: `-`
- Category: `Intro`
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
