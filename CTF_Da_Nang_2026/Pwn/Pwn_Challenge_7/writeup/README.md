# Writeup: Pwn Challenge 7

| Property | Value |
| :--- | :--- |
| **Category** | `Pwn` |
| **Points** | `300` |
| **Author** | `-` |
| **Solves** | `0` |

---

## 📝 Challenge Overview

A 2018 Inference Server That Never Patched Anything, Offering Unbounded Allocation for Anyone Patient Enough to Ask.

---

## 🔍 Reconnaissance & Vulnerability Analysis

- Target Connection: `nc 172.31.102.101 10172`
- Category: `Pwn`
- `write` overflows an allocated chunk into the top chunk's size field.
- The announced glibc 2.23 allocator allows House of Force. The forged top
  chunk reaches `admin_hook` at `0x6020c0`, which is overwritten with `win`
  at `0x400964`.

---

## 💻 Exploitation Strategy & PoC

Exploit script is located at [`../solver/solve.py`](../solver/solve.py).

```bash
python3 ../solver/solve.py --remote 172.31.102.101:10172
```

---

## 🚩 Flag

- Status: `- [x] Solved`
- Flag: `flag{596ada48-6273-4230-a38d-717504949d7f}`
