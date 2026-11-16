# Writeup: Pwn Challenge 11

| Property | Value |
| :--- | :--- |
| **Category** | `Pwn` |
| **Points** | `500` |
| **Author** | `-` |
| **Solves** | `2` |

---

## 📝 Challenge Overview

A Local LLM Cache We Were Assured Always Forgets a Cleared Session Before Handing Its Memory to the Next Prompt.

---

## 🔍 Reconnaissance & Vulnerability Analysis

- Target Connection: `nc 172.31.102.101 10029`
- Category: `Pwn`
- The binary is non-PIE and has no stack canary. `prompt` places decoded
  attacker-controlled bytes in a heap allocation and replaces the current
  cache pointer with that allocation.
- `continue` interprets that allocation as a cache object. It checks the
  64-bit checksum at offset `0x10` against 32 bytes at offset `0x20`, then
  calls the function pointer at offset `0x40`.
- The hidden non-PIE function at `0x401336` executes `/bin/dash`. A forged
  object with a valid checksum and that address as its callback yields a shell.

---

## 💻 Exploitation Strategy & PoC

Exploit script is located at [`../solver/solve.py`](../solver/solve.py).

```bash
python3 ../solver/solve.py
```

For the hosted service:

```bash
python3 ../solver/solve.py --remote 172.31.102.101:10029
```

---

## 🚩 Flag

- Status: `- [x] Solved`
- Flag: `flag{c06a46b4-04e6-4350-971a-4e75e8129844}`
