# Writeup: Salt Shed

| Property | Value |
| :--- | :--- |
| **Category** | `Pwn` |
| **Points** | 286 |
| **Author** | - |
| **Solves** | 70 |

## Overview

The city yard keeps its salt orders in a little program on the night shift's terminal. The foreman only opens the gate for the night supervisor, and you aren't him.



## Reconnaissance

- Connection: `nc chal.tuctf.com 30008`
- Category: `pwn`
- Triage: [triage.json](../challenge/triage.json)

## Exploitation

Exploit script: [../solver/solve.py](../solver/solve.py)

```bash
python3 ../solver/solve.py
```

## Flag

- Flag: `CTF{...}`