# Writeup: Excavation

| Property | Value |
| :--- | :--- |
| **Category** | `Reverse engineering` |
| **Points** | `122` |
| **Author** | `-` |
| **Solves** | `241` |

---

## 📝 Challenge Overview

I tell you, the game hacking category was a lot of fun to develop over summer. Unfortunately, not all ideas make the cut. Take this game, for example. Here are some remnants of the fictional dark-fantasy RPG "Sepulchure of the Undying". I had high hopes, but I suffered a hardware failure and *poof* it's all gone. All I could save were a few save files from testing. Oh, well. When life gives you lemons, reverse engineer the file format and find a flag.

Remember: The flag for this challenge is a little different. You're looking for a 16 character token.

---

## 🔍 Solution

The team save is repeating-XOR encoded. The decoded file contains the ordered
inventory and the journal clue “First things first”; the first characters of
the 16 inventory entries form the token. See
[`solution-notes.md`](solution-notes.md) for the reasoning and
[`../script/verification.md`](../script/verification.md) for local and official
verification.

## 🚩 Flag

- Status: Solved and officially verified.
- Token: `M2YBPSTDXDCSFF4I`
